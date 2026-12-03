(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const WA='91XXXXXXXXXX'; // TODO: client WhatsApp number (country code + number, no +)
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15});
$$('.rv,.step').forEach(el=>io.observe(el));
$('#burger').onclick=()=>$('#menu').classList.toggle('open');$$('#menu a').forEach(a=>a.onclick=()=>$('#menu').classList.remove('open'));
// counters
const co=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;co.unobserve(e.target);const el=e.target,n=+el.dataset.count,s=el.dataset.suffix||'',t0=performance.now();
(function f(t){const p=Math.min((t-t0)/1400,1),v=Math.round(n*(1-Math.pow(1-p,3)));el.textContent=v.toLocaleString('en-IN')+s;if(p<1)requestAnimationFrame(f)})(t0)}),{threshold:.6});
$$('[data-count]').forEach(el=>co.observe(el));
// configurator
$$('#chips .chip').forEach(b=>b.onclick=()=>{$$('#chips .chip').forEach(x=>x.setAttribute('aria-pressed',x===b));$('#wr-top').setAttribute('fill',b.dataset.c);$('#wr-body').setAttribute('fill',b.dataset.c);$('#fname').textContent=b.dataset.n});
$$('#sizes .size').forEach(b=>b.onclick=()=>{$$('#sizes .size').forEach(x=>x.setAttribute('aria-pressed',x===b));const s=+b.dataset.s;$('#wr').style.transformOrigin='200px 350px';$('#wr').style.transform=`scaleX(${s})`;$('#wdim').textContent=b.textContent.replace('W ','')});
// project filters
$$('#filters button').forEach(b=>b.onclick=()=>{$$('#filters button').forEach(x=>x.classList.toggle('on',x===b));$$('.proj').forEach(p=>p.classList.toggle('hide',b.dataset.f!=='all'&&p.dataset.t!==b.dataset.f))});
// enquiry -> WhatsApp
$('#enq').onsubmit=e=>{e.preventDefault();const f=new FormData(e.target);const m=`Hello HEAVEN, I'm ${f.get('name')} (${f.get('phone')}). Interested in: ${f.get('type')}.\n${f.get('msg')||''}`;window.open(`https://wa.me/${WA}?text=${encodeURIComponent(m)}`,'_blank','noopener')};
})();
