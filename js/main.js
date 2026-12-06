(() => {
  const WA = '91XXXXXXXXXX'; // TODO: client WhatsApp number (country code + number, digits only)
  const TEL = '+91XXXXXXXXXX'; // TODO: client phone number
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const body = document.body, loader = $('.loader');
  let lenis = null;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ss = { get: k => { try { return sessionStorage.getItem(k) } catch (e) { return null } }, set: (k, v) => { try { sessionStorage.setItem(k, v) } catch (e) {} } };

  // WhatsApp links (work even without GSAP)
  $$('[data-wa]').forEach(a => { a.href = `https://wa.me/${WA}`; a.target = '_blank'; a.rel = 'noopener'; });
  $$('[data-tel]').forEach(a => a.href = `tel:${TEL}`);
  const form = $('#enq');
  if (form) form.addEventListener('submit', e => {
    e.preventDefault(); const f = new FormData(form);
    const m = `Hello HAVEN, I'm ${f.get('name')} (${f.get('phone')}).\nInterested in: ${f.get('type')}\nCity: ${f.get('city') || '-'} · Budget: ${f.get('budget') || '-'}\n${f.get('msg') || ''}`;
    window.open(`https://wa.me/${WA}?text=${encodeURIComponent(m)}`, '_blank', 'noopener');
  });

  // menu
  $('.burger').addEventListener('click', () => body.classList.toggle('menu-open'));
  $$('.mnav a').forEach(a => a.addEventListener('click', () => body.classList.remove('menu-open')));

  // pause offscreen videos
  const vio = new IntersectionObserver(es => es.forEach(e => { const v = e.target; e.isIntersecting ? v.play().catch(() => {}) : v.pause(); }), { threshold: .05 });
  $$('video').forEach(v => vio.observe(v));

  if (!window.gsap || reduce) { loader.remove(); body.classList.remove('loading'); initPlain(); return; }
  gsap.registerPlugin(ScrollTrigger);

  // smooth scroll
  if (window.Lenis && !matchMedia('(hover: none)').matches) {
    lenis = new Lenis({ duration: 1.15, easing: t => 1 - Math.pow(1 - t, 4) });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0);
    lenis.stop();
  }

  // split helpers
  $$('.split').forEach(el => {
    el.innerHTML = el.innerHTML.split(/<br\s*\/?>/i).map(l => `<span class="line"><span>${l.trim()}</span></span>`).join('');
  });
  $$('.words').forEach(el => {
    const walk = n => [...n.childNodes].forEach(c => {
      if (c.nodeType === 3) { const f = document.createDocumentFragment(); c.textContent.split(/(\s+)/).forEach(w => { if (/^\s+$/.test(w) || !w) f.append(w); else { const s = document.createElement('span'); s.className = 'w'; s.textContent = w; f.append(s); } }); c.replaceWith(f); }
      else if (c.nodeType === 1) walk(c);
    });
    walk(el);
  });

  const hero = $('.hero'), heroMedia = $('[data-hero-media] video, [data-hero-media] img');
  const heroSplits = hero ? $$('.split .line>span', hero) : $$('.phero .split .line>span');
  const heroFades = hero ? $$('.fade', hero) : $$('.phero .fade, .phero .crumb, .phero .meta > *:not(.lead)');
  gsap.set(heroSplits, { yPercent: 110 });
  gsap.set(heroFades, { opacity: 0, y: 24 });

  function intro() {
    const tl = gsap.timeline({ onComplete: () => lenis && lenis.start() });
    if (heroMedia) tl.fromTo(heroMedia, { scale: 1.3 }, { scale: 1.12, duration: 2.2, ease: 'expo.out' }, 0);
    tl.to(heroSplits, { yPercent: 0, duration: 1.3, ease: 'expo.out', stagger: .1 }, .1)
      .to(heroFades, { opacity: 1, y: 0, duration: 1, ease: 'power3.out', stagger: .08 }, .5)
      .from('.hdr', { yPercent: -100, duration: 1, ease: 'expo.out' }, .3);
    if (!lenis) tl.call(() => {}, null, 0);
  }

  // preloader / page transition in
  const bars = $$('.pt i');
  const fromNav = ss.get('haven-nav') === '1'; ss.set('haven-nav', '0');
  if (fromNav) {
    loader.remove(); body.classList.remove('loading');
    gsap.set(bars, { scaleY: 1, transformOrigin: 'top' });
    gsap.to(bars, { scaleY: 0, duration: .8, ease: 'expo.inOut', stagger: .06, onComplete: intro });
  } else {
    const first = ss.get('haven-seen') !== '1'; ss.set('haven-seen', '1');
    const n = { v: 0 }, cnt = $('.count', loader);
    const tl = gsap.timeline();
    tl.from($('.mk svg', loader), { yPercent: 110, duration: .9, ease: 'expo.out' })
      .from($('.tag', loader), { opacity: 0, y: 10, duration: .6 }, .2)
      .to(n, { v: 100, duration: first ? 1.8 : .7, ease: 'power2.inOut', onUpdate: () => cnt.textContent = Math.round(n.v) }, .1)
      .to($('.mk svg', loader), { yPercent: -110, duration: .7, ease: 'expo.in' })
      .to(loader, { yPercent: -100, duration: 1.1, ease: 'expo.inOut', onStart: () => body.classList.remove('loading') }, '-=.25')
      .call(intro, null, '-=.7').set(loader, { display: 'none' });
  }

  // page transition out
  $$('a[href]').forEach(a => {
    const h = a.getAttribute('href');
    if (!h || h.startsWith('#') || h.startsWith('http') || h.startsWith('mailto') || h.startsWith('tel') || a.target === '_blank' || a.hasAttribute('data-wa')) return;
    a.addEventListener('click', e => {
      const url = new URL(h, location.href);
      if (url.pathname === location.pathname) { if (url.hash && lenis) { e.preventDefault(); lenis.scrollTo(url.hash, { offset: -90 }); } return; }
      e.preventDefault(); ss.set('haven-nav', '1');
      gsap.set(bars, { transformOrigin: 'bottom' });
      gsap.to(bars, { scaleY: 1, duration: .7, ease: 'expo.inOut', stagger: .06, onComplete: () => location.href = url.href });
    });
  });
  addEventListener('pageshow', e => { if (e.persisted) gsap.set(bars, { scaleY: 0 }); });
  if (location.hash) setTimeout(() => { const t = $(location.hash); t && (lenis ? lenis.scrollTo(t, { offset: -90, immediate: true }) : t.scrollIntoView()); }, 600);

  // header
  const hdr = $('.hdr'); let last = 0;
  ScrollTrigger.create({ start: 0, end: 'max', onUpdate: s => {
    const y = s.scroll(); hdr.classList.toggle('solid', y > 80);
    hdr.classList.toggle('hide', y > 400 && y > last && !body.classList.contains('menu-open')); last = y;
  } });

  // reveals (non-hero)
  $$('.split').forEach(el => {
    if (el.closest('.hero') || el.closest('.phero')) return;
    gsap.from($$('.line>span', el), { yPercent: 110, duration: 1.2, ease: 'expo.out', stagger: .1, scrollTrigger: { trigger: el, start: 'top 88%' } });
  });
  $$('.fade').forEach(el => {
    if (el.closest('.hero') || el.closest('.phero')) return;
    gsap.from(el, { opacity: 0, y: 40, duration: 1.1, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 90%' } });
  });
  $$('.words').forEach(el => gsap.to($$('.w', el), { opacity: 1, stagger: .05, ease: 'none', scrollTrigger: { trigger: el, start: 'top 80%', end: 'bottom 55%', scrub: true } }));

  // image reveal + parallax
  $$('.rimg').forEach(el => {
    if (el.closest('.hcard') && innerWidth > 860) return;
    const media = $('img,video', el);
    gsap.fromTo(el, { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.4, ease: 'expo.inOut', scrollTrigger: { trigger: el, start: 'top 88%' } });
    if (media) gsap.fromTo(media, { scale: 1.35 }, { scale: 1.08, duration: 1.8, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 88%' } });
    if (media && media.hasAttribute('data-parallax')) gsap.fromTo(media, { yPercent: -5 }, { yPercent: 5, ease: 'none', scrollTrigger: { trigger: el, scrub: true } });
  });
  $$('.wide-media').forEach(el => gsap.fromTo($('img,video', el), { yPercent: -8 }, { yPercent: 8, ease: 'none', scrollTrigger: { trigger: el, scrub: true } }));
  if (hero && heroMedia) gsap.to(heroMedia, { yPercent: 18, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
  if (hero) gsap.to($('.hero .in'), { yPercent: -30, opacity: 0, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true } });
  $$('.cta .media').forEach(m => gsap.fromTo(m, { scale: 1.2 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: m.parentElement, scrub: true } }));
  $$('.ftr .big').forEach(b => gsap.from(b, { yPercent: 60, opacity: 0, duration: 1.4, ease: 'expo.out', scrollTrigger: { trigger: b, start: 'top 95%' } }));

  // horizontal collections
  const hz = $('[data-hz]');
  if (hz) ScrollTrigger.matchMedia({ '(min-width: 861px)': () => {
    const track = $('.track', hz), dist = () => track.scrollWidth - innerWidth;
    const tw = gsap.to(track, { x: () => -dist(), ease: 'none', scrollTrigger: { trigger: hz, start: 'top top', end: () => '+=' + dist(), pin: true, scrub: 1, invalidateOnRefresh: true,
      onUpdate: s => gsap.set($('.progress i', hz), { scaleX: s.progress }) } });
    $$('.hcard img', hz).forEach(im => gsap.fromTo(im, { scale: 1.25, xPercent: -6 }, { scale: 1.1, xPercent: 6, ease: 'none', scrollTrigger: { trigger: im.parentElement, containerAnimation: tw, start: 'left right', end: 'right left', scrub: true } }));
  } });

  // process stack scale-down
  $$('.scard').forEach((c, i, all) => { if (i < all.length - 1 && innerWidth > 1100) gsap.to(c, { scale: .94, filter: 'brightness(.55)', ease: 'none', scrollTrigger: { trigger: all[i + 1], start: 'top bottom', end: 'top 200px', scrub: true } }); });

  // counters
  $$('[data-count]').forEach(el => { const n = { v: 0 }; gsap.to(n, { v: +el.dataset.count, duration: 2.2, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 90%' }, onUpdate: () => el.textContent = Math.round(n.v) + (el.dataset.suffix || '') }); });

  // cursor
  if (matchMedia('(hover: hover)').matches) {
    const cur = $('.cursor'), ring = $('.cursor-ring');
    const xs = gsap.quickTo(cur, 'x', { duration: .15 }), ys = gsap.quickTo(cur, 'y', { duration: .15 });
    const xr = gsap.quickTo(ring, 'x', { duration: .5, ease: 'power3' }), yr = gsap.quickTo(ring, 'y', { duration: .5, ease: 'power3' });
    addEventListener('mousemove', e => { xs(e.clientX); ys(e.clientY); xr(e.clientX); yr(e.clientY); });
    $$('[data-cursor]').forEach(el => {
      el.addEventListener('mouseenter', () => { ring.textContent = el.dataset.cursor; ring.classList.add('show'); });
      el.addEventListener('mouseleave', () => ring.classList.remove('show'));
    });
    $$('.magnetic').forEach(b => {
      b.addEventListener('mousemove', e => { const r = b.getBoundingClientRect(); gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * .3, y: (e.clientY - r.top - r.height / 2) * .4, duration: .6, ease: 'power3' }); });
      b.addEventListener('mouseleave', () => gsap.to(b, { x: 0, y: 0, duration: .9, ease: 'elastic.out(1,.4)' }));
    });
  }

  initShared();
  addEventListener('load', () => ScrollTrigger.refresh());

  function initPlain() { initShared(); }
  function initShared() {
    // rotating hero word
    $$('.rot').forEach(r => {
      const words = r.dataset.words.split('|'); let i = 0; const s = $('span', r);
      setInterval(() => {
        i = (i + 1) % words.length;
        if (window.gsap && !reduce) gsap.to(s, { yPercent: -100, opacity: 0, duration: .45, ease: 'power3.in', onComplete: () => { s.textContent = words[i]; gsap.fromTo(s, { yPercent: 100, opacity: 0 }, { yPercent: 0, opacity: 1, duration: .6, ease: 'power3.out' }); } });
        else s.textContent = words[i];
      }, 2600);
    });
    // before / after slider
    $$('.ba').forEach(ba => {
      let drag = false;
      const set = x => { const r = ba.getBoundingClientRect(); ba.style.setProperty('--p', Math.max(2, Math.min(98, (x - r.left) / r.width * 100)) + '%'); };
      ba.addEventListener('pointerdown', e => { drag = true; set(e.clientX); });
      addEventListener('pointermove', e => drag && set(e.clientX));
      addEventListener('pointerup', () => drag = false);
      ba.addEventListener('mousemove', e => { if (matchMedia('(hover:hover)').matches) set(e.clientX); });
    });
    // finish switcher
    $$('.fchips button').forEach(b => b.addEventListener('click', () => {
      $$('.fchips button').forEach(x => x.classList.toggle('on', x === b));
      $$('.fsw img').forEach(im => im.classList.toggle('on', im.dataset.f === b.dataset.f));
    }));
    // hover image list
    const hf = $('.hfloat');
    if (hf && matchMedia('(hover:hover)').matches) {
      const hi = $('img', hf);
      $$('.hlist a').forEach(a => {
        a.addEventListener('mouseenter', () => { hi.src = a.dataset.img; hf.classList.add('on'); });
        a.addEventListener('mouseleave', () => hf.classList.remove('on'));
      });
      addEventListener('mousemove', e => { hf.style.left = e.clientX + 'px'; hf.style.top = e.clientY + 'px'; });
    }
    // cost calculator — TODO: replace RATES with the client's real price list (₹)
    const calc = $('#calc');
    if (calc) {
      const RATES = { // per unit, [essential, premium, luxe]
        kitchen: { unit: 'running ft', min: 6, max: 30, def: 12, r: [14000, 21000, 32000], label: 'Modular kitchen' },
        wardrobe: { unit: 'sq ft', min: 20, max: 160, def: 50, r: [1200, 1800, 2800], label: 'Wardrobe' },
        home: { unit: 'BHK', min: 1, max: 5, def: 2, r: [350000, 550000, 850000], label: 'Full home interior' }
      };
      const rg = $('#c-range'), out = $('#c-out'), tiers = ['Essential', 'Premium', 'Luxe'];
      const fmt = n => n >= 1e5 ? '₹ ' + (n / 1e5).toFixed(1).replace(/\.0$/, '') + ' L' : '₹ ' + Math.round(n / 1000) + 'K';
      const cur = () => calc.querySelector('[name=ctype]:checked').value;
      let est = '';
      const upd = (reset) => {
        const t = RATES[cur()], tier = +calc.querySelector('[name=ctier]:checked').value;
        if (reset) { rg.min = t.min; rg.max = t.max; rg.value = t.def; $('#c-img').src = window.CALC_IMG[cur()]; }
        const v = +rg.value, base = v * t.r[tier];
        $('#c-size').textContent = v; $('#c-unit').textContent = t.unit;
        est = `${fmt(base * .9)} – ${fmt(base * 1.15)}`; out.textContent = est;
        $('#c-desc').textContent = `${t.label} · ${v} ${t.unit} · ${tiers[tier]} finish`;
      };
      calc.addEventListener('change', e => upd(e.target.name === 'ctype'));
      rg.addEventListener('input', () => upd(false));
      $('#c-send').addEventListener('click', () => window.open(`https://wa.me/${WA}?text=${encodeURIComponent(`Hello HAVEN, I used the cost estimator.\n${$('#c-desc').textContent}\nEstimate shown: ${est}\nPlease share an exact quote.`)}`, '_blank', 'noopener'));
      upd(true);
    }

    // project filters
    $$('.filters button').forEach(b => b.addEventListener('click', () => {
      $$('.filters button').forEach(x => x.classList.toggle('on', x === b));
      $$('.pmas .proj').forEach(p => p.classList.toggle('hide', b.dataset.f !== 'all' && p.dataset.t !== b.dataset.f));
      window.ScrollTrigger && ScrollTrigger.refresh();
    }));
    // lightbox
    const lb = $('.lb');
    $$('[data-lb]').forEach(a => a.addEventListener('click', e => {
      e.preventDefault(); $('img', lb).src = a.dataset.lb; $('p', lb).textContent = a.dataset.title; lb.classList.add('open'); lenis && lenis.stop();
    }));
    const close = () => { lb.classList.remove('open'); lenis && lenis.start(); };
    lb.addEventListener('click', e => { if (e.target === lb || e.target.classList.contains('x')) close(); });
    addEventListener('keydown', e => e.key === 'Escape' && close());
  }
})();
