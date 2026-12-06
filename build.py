"""Static site generator for HAVEN. Run: python3 build.py  -> writes *.html at repo root.
Photos and videos are served from the Pexels CDN (free licence; replace with the client's own photography later)."""

MARK = '<svg viewBox="0 0 100 120" aria-hidden="true"><path fill="currentColor" d="M0 0h22v120H0zM78 0h22v120H78zM22 47h46v20H22z"/></svg>'
WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5 2.5 1 3 .8 3.6.8.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg>'


def img(pid, w=1600):
    return f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w={w}"


def vid(vid_id, fps):
    return f"https://videos.pexels.com/video-files/{vid_id}/{vid_id}-hd_1920_1080_{fps}fps.mp4"


def video(vid_id, fps, poster=None):
    p = f' poster="{img(poster, 1600)}"' if poster else ''
    return f'<video autoplay muted loop playsinline preload="metadata"{p}><source src="{vid(vid_id, fps)}" type="video/mp4"></video>'


def pic(pid, alt, w=1600, cls="rimg", extra="", cursor="View"):
    return f'<div class="{cls}" data-cursor="{cursor}" {extra}><img src="{img(pid, w)}" alt="{alt}" loading="lazy" data-parallax></div>'


# media library (Pexels photo ids)
K = dict(wood=6489113, dark=7019014, island=4030908, light=1643384)
W = dict(walk=6585750, shelves=6585617, dark=6580395, gallery=7031843)
B = dict(walnut=6284232, suite=6585757, bright=7214332)
L = dict(living=1571460, sofa=1457842)
O = dict(office=8606292, open=36631699)
D = dict(dining=8113036)
V = dict(home=(7578547, 30), home2=(7578552, 30), lounge=(7578554, 30), kitchen=(15887128, 30), cnc=(13691885, 25),
         workshop=(3147268, 30), lathe=(6789911, 25), luxe=(5744424, 30))

NAV = [("index.html", "Home"), ("collections.html", "Collections"), ("manufacturing.html", "Manufacturing"),
       ("projects.html", "Projects"), ("about.html", "About"), ("estimate.html", "Estimate"), ("contact.html", "Contact")]


def layout(page, title, desc, body, light_top=False):
    nav = ''.join(f'<a href="{h}" class="{"cur" if h == page else ""}">{t}</a>' for h, t in NAV)
    mnav = ''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{img(K['wood'], 1200)}">
<meta name="theme-color" content="#292B28"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.pexels.com"><link rel="preconnect" href="https://videos.pexels.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400;14..32,500;14..32,600;14..32,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css"></head>
<body class="loading{' light-top' if light_top else ''}" data-page="{page}">
<div class="loader" aria-hidden="true"><div class="mk">{MARK}</div><span class="tag">Designed for better living</span><span class="count">0</span></div>
<div class="pt" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
<div class="cursor" aria-hidden="true"><div class="dot"></div></div><div class="cursor-ring" aria-hidden="true">View</div>
<header class="hdr"><div class="wrap bar">
<a href="index.html" class="logo" aria-label="HAVEN home">{MARK}<span class="wm">HAVEN</span></a>
<nav class="nav">{nav}</nav>
<a class="btn solid magnetic" href="contact.html">Book a visit <i class="arr"></i></a>
<button class="burger" aria-label="Open menu"><i></i><i></i></button></div></header>
<div class="mnav"><nav>{mnav}</nav><small>Furniture · Interiors · Living</small></div>
<main>
{body}
</main>
<footer class="ftr"><div class="wrap">
<div class="top"><div><span class="label"><i class="shelf"></i>Start a project</span><p class="md" style="color:var(--iv);margin:22px 0 34px;max-width:620px">Let’s make your space feel like home.</p><a href="contact.html" class="btn solid magnetic">Book a design visit <i class="arr"></i></a></div>
<div><h4>Explore</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
<div><h4>Collections</h4><ul><li><a href="collections.html#kitchens">Modular Kitchens</a></li><li><a href="collections.html#wardrobes">Wardrobes</a></li><li><a href="collections.html#living">Living &amp; Bedroom</a></li><li><a href="collections.html#interiors">Interiors</a></li><li><a href="collections.html#custom">Custom Furniture</a></li></ul></div>
<div><h4>Connect</h4><ul><li><a href="https://www.instagram.com/the_spacepreneur/" target="_blank" rel="noopener">Instagram</a></li><li><a href="contact.html" data-wa>WhatsApp</a></li><li><a href="contact.html">Showroom visit</a></li></ul></div></div>
<div class="big">HAVEN</div>
<div class="bot"><span>© 2026 HAVEN · All rights reserved</span><span>Designed &amp; developed by <b class="orbit">Orbit Core</b></span></div>
<p class="credit">Imagery and film: Pexels (placeholder until project photography is shot).</p></div></footer>
<a class="wa" href="contact.html" data-wa aria-label="Chat on WhatsApp">{WA_ICON}</a>
<nav class="mbar" aria-label="Quick contact"><a href="#" data-tel>Call</a><a href="contact.html" data-wa>WhatsApp</a><a href="contact.html" class="go">Free visit</a></nav>
<div class="lb" aria-hidden="true"><button class="x">Close</button><figure><img alt=""><p></p></figure></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="js/main.js"></script></body></html>'''


def page_hero(crumb, title, lead, right=""):
    return f'''<section class="phero wrap"><div class="crumb label"><a href="index.html">Home</a><span>/</span><span>{crumb}</span></div>
<h1 class="xl split">{title}</h1>
<div class="meta"><p class="lead fade">{lead}</p>{right}</div></section>'''


def cta(v="home2"):
    i, f = V[v]
    return f'''<section class="cta"><div class="media" data-speed>{video(i, f)}</div><div class="in wrap">
<span class="label"><i class="shelf"></i>Complimentary design consultation</span>
<h2 class="lg split">Your space,<br>made to <em>measure.</em></h2>
<a href="contact.html" class="btn solid magnetic">Book a design visit <i class="arr"></i></a></div></section>'''



# ---------------- NEW COMPONENTS ----------------
BEFORE_IMG, AFTER_IMG = 8031901, B['bright']
BA_HOME = f"""<section class="pad wrap"><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap;margin-bottom:50px"><div><span class="label"><i class="shelf"></i>Before / after</span><h2 class="lg split" style="margin-top:24px">From empty shell<br>to <em>finished home.</em></h2></div><p class="lead fade">Drag the handle to see what a HAVEN fit-out does to a bare room.</p></div>
<div class="ba fade" data-cursor="Drag"><img src="{img(AFTER_IMG, 2000)}" alt="Finished bedroom by HAVEN" draggable="false"><div class="ba-before"><img src="{img(BEFORE_IMG, 2000)}" alt="Empty room before" draggable="false"></div><div class="ba-handle"><span></span></div><span class="ba-tag l">Before</span><span class="ba-tag r">After</span></div></section>"""
SAGE_TEASER = f"""<section class="sage pad"><div class="wrap feature rev"><div class="ftext"><span class="label"><i class="shelf"></i>Cost calculator</span><h2 class="lg split">What will your<br>space <em>cost?</em></h2><p class="lead fade">Choose a kitchen, wardrobe or full home, pick a size and finish, and see an instant estimate. Then get an exact quote on WhatsApp.</p><a href="estimate.html" class="btn solid magnetic">Calculate my estimate <i class="arr"></i></a></div>
{pic(K['island'], 'Modular kitchen', 1400)}</div></section>"""
ig = [K['wood'], W['gallery'], B['walnut'], O['office'], K['dark'], W['shelves']]
INSTA = f"""<section class="pad wrap" style="padding-top:0"><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap;margin-bottom:40px"><div><span class="label"><i class="shelf"></i>On Instagram</span><h2 class="md split" style="margin-top:20px">Follow the work.</h2></div><a href="https://www.instagram.com/the_spacepreneur/" target="_blank" rel="noopener" class="link">@the_spacepreneur</a></div>
<div class="igrid">{''.join(f'<a href="https://www.instagram.com/the_spacepreneur/" target="_blank" rel="noopener" class="rimg" data-cursor="Follow"><img src="{img(p, 600)}" alt="HAVEN project" loading="lazy"></a>' for p in ig)}</div></section>"""

# ---------------- HOME ----------------
collections = [
    ("01", "Modular Kitchens", "Kitchens that work as hard as you do — soft-close, made to measure.", K['wood'], "kitchens"),
    ("02", "Wardrobes & Storage", "Everything in its place. Hinged, sliding and walk-in systems.", W['walk'], "wardrobes"),
    ("03", "Living & Bedroom", "Panelling, beds, consoles and media walls in warm walnut.", B['walnut'], "living"),
    ("04", "Commercial Interiors", "Offices and retail fit-outs delivered on schedule.", O['office'], "interiors"),
    ("05", "Custom Furniture", "One-off pieces built from your drawings.", D['dining'], "custom"),
]
hcards = ''.join(f'''<a class="hcard" href="collections.html#{a}"><div class="rimg" data-cursor="Explore"><span class="tag">{t.split(' ')[0]}</span><img src="{img(p, 1200)}" alt="{t}" loading="lazy"></div>
<div class="cap"><h3 class="sm">{t}</h3><span class="num">{n}</span></div><p>{d}</p></a>''' for n, t, d, p, a in collections)

home = f'''
<section class="hero"><div class="media" data-hero-media>{video(*V['home'], poster=L['living'])}</div>
<div class="in wrap"><span class="label fade"><i class="shelf"></i>Furniture · Interiors · Living</span>
<h1 class="xl split">Designed for<br>better <span class="rot" data-words="living.|kitchens.|wardrobes.|homes."><span>living.</span></span></h1>
<div class="row"><p class="fade">Modular kitchens, wardrobes and complete interiors — designed with the discipline of an architectural studio and built in our own factory.</p>
<div style="display:flex;gap:28px;align-items:center;flex-wrap:wrap"><a href="collections.html" class="btn solid magnetic">Explore collections <i class="arr"></i></a><span class="scroll-cue"><i></i>Scroll</span></div></div></div></section>

<section class="pad wrap"><span class="label"><i class="shelf"></i>The HAVEN idea</span>
<p class="statement words" style="margin-top:36px">A better-designed space creates a better everyday life. We design and manufacture furniture, storage and interiors around the way you live — <em>considered</em> for proportion, function and the feeling of arriving home.</p>
<div style="margin-top:50px"><a href="about.html" class="link">Our story</a></div></section>

<section class="hz dark pad" data-hz><div class="track">
<div class="intro"><div><span class="label"><i class="shelf"></i>Collections</span><h2 class="lg split" style="margin-top:24px">Five ways<br>to live <em>better.</em></h2></div>
<p class="lead">From a single wardrobe to a complete home — one brand, one standard, from drawing board to doorstep.</p></div>
{hcards}</div><div class="progress"><i></i></div></section>

<section class="pad wrap"><div class="feature">
<div style="position:relative"><div class="rimg" data-cursor="Play" style="aspect-ratio:4/5">{video(*V['cnc'])}</div>
<div class="floating rimg"><img src="{img(W['shelves'], 800)}" alt="Finished wardrobe interior" loading="lazy"></div></div>
<div class="ftext"><span class="label"><i class="shelf"></i>Our own factory</span><h2 class="lg split">Made by us.<br>Not <em>sourced.</em></h2>
<p class="lead fade">Every panel is cut, edged, drilled and assembled in our own manufacturing facility — so quality, timelines and price stay in our hands, not a supplier’s.</p>
<ul class="ticks fade"><li><span>CNC panel processing</span><span>Precision</span></li><li><span>Edge-banding &amp; finishing</span><span>Durability</span></li><li><span>Hardware &amp; assembly</span><span>Soft-close</span></li><li><span>Quality check before dispatch</span><span>Every unit</span></li></ul>
<a href="manufacturing.html" class="btn solid magnetic">Inside the factory <i class="arr"></i></a></div></div></section>

{BA_HOME}
{SAGE_TEASER}
<section class="wal pad"><div class="wrap"><span class="label"><i class="shelf"></i>In numbers</span>
<h2 class="md split" style="margin:24px 0 60px;max-width:900px">Years of experience, hundreds of homes, one factory floor.</h2>
<div class="stats"><div class="stat"><b data-count="150" data-suffix="+">0</b><span>Projects delivered</span></div><div class="stat"><b data-count="10" data-suffix="+">0</b><span>Years of experience</span></div><div class="stat"><b data-count="25" data-suffix="K">0</b><span>Sq ft factory</span></div><div class="stat"><b data-count="5" data-suffix=" yr">0</b><span>Structural warranty</span></div></div></div></section>

<section class="pad wrap"><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap;margin-bottom:70px"><div><span class="label"><i class="shelf"></i>Selected work</span><h2 class="lg split" style="margin-top:24px">Spaces we’ve<br>completed.</h2></div><a href="projects.html" class="link">All projects</a></div>
<div class="pgrid">
<a href="projects.html" class="proj p-a">{pic(K['dark'], 'Modern kitchen project', 1600, cursor='Open')}<div class="cap"><h3>Residence, modular kitchen</h3><small>Kitchen · 2026</small></div></a>
<a href="projects.html" class="proj p-b">{pic(B['walnut'], 'Walnut bedroom suite', 1000, cursor='Open')}<div class="cap"><h3>Walnut master suite</h3><small>Bedroom</small></div></a>
<a href="projects.html" class="proj p-c">{pic(W['gallery'], 'Walk-in wardrobe', 1000, cursor='Open')}<div class="cap"><h3>Gallery walk-in</h3><small>Wardrobe</small></div></a>
<a href="projects.html" class="proj p-d">{pic(O['office'], 'Office interior', 1600, cursor='Open')}<div class="cap"><h3>Corporate studio fit-out</h3><small>Commercial</small></div></a></div></section>

{INSTA}
<div class="marquee"><div class="track"><span>Designed for better living <b></b> <span class="o">Furniture</span> <b></b> Interiors <b></b> <span class="o">Living</span> <b></b></span><span>Designed for better living <b></b> <span class="o">Furniture</span> <b></b> Interiors <b></b> <span class="o">Living</span> <b></b></span></div></div>
{cta()}'''

# ---------------- COLLECTIONS ----------------
HLIST = f"""<section class="wrap hl-wrap"><span class="label"><i class="shelf"></i>Browse by category</span><div class="hlist">{''.join(f'<a href="#{a}" data-img="{img(p, 900)}"><span class="i">{n}</span><span class="t">{t}</span><i class="arr"></i></a>' for n, t, d, p, a in collections)}</div></section><div class="hfloat" aria-hidden="true"><img alt=""></div>"""
fins = [("oak", "Natural Oak", "#C9A97E", W['shelves']), ("walnut", "Walnut &amp; Grey", "#98765B", W['walk']), ("charcoal", "Charcoal", "#292B28", W['dark']), ("white", "Ivory White", "#F2EEE6", 6782348)]
FINISH = f"""<section class="pad wrap"><div class="feature"><div class="fsw">{''.join(f'<img src="{img(p, 1400)}" alt="{n} wardrobe" data-f="{k}" class="{"on" if i == 0 else ""}" loading="lazy">' for i, (k, n, c, p) in enumerate(fins))}</div>
<div class="ftext"><span class="label"><i class="shelf"></i>Choose your finish</span><h2 class="lg split">See it in<br><em>your</em> finish.</h2><p class="lead fade">Tap a finish to preview a HAVEN wardrobe. Every finish is available across kitchens, wardrobes and panelling.</p>
<div class="fchips fade">{''.join(f'<button type="button" data-f="{k}" class="{"on" if i == 0 else ""}"><i style="background:{c}"></i>{n}</button>' for i, (k, n, c, p) in enumerate(fins))}</div><a href="contact.html" class="btn solid magnetic">Enquire about finishes <i class="arr"></i></a></div></div></section>"""

cat_rows = [
    ("kitchens", "01", "Modular Kitchens", "Kitchens that work as hard as you do. Made-to-measure carcasses, soft-close fittings and finishes chosen for warmth and wear.", ["L-shape", "U-shape", "Island", "Parallel", "Tall units"], K['wood']),
    ("wardrobes", "02", "Wardrobes & Storage", "Order is calm. Hinged, sliding and walk-in systems with internal drawers, lighting and adjustable shelving.", ["Sliding", "Hinged", "Walk-in", "Loft units", "Lighting"], W['walk']),
    ("living", "03", "Living & Bedroom", "Panelled headboards, media walls, beds and consoles in honest oak and walnut.", ["Beds", "Wall panelling", "TV units", "Side tables"], B['walnut']),
    ("interiors", "04", "Residential & Commercial Interiors", "Complete interiors, end to end — design, manufacture, site work and installation under one team.", ["Homes", "Offices", "Retail", "Turnkey"], O['office']),
    ("custom", "05", "Custom Furniture", "Made to your measure. Dining tables, study desks and one-off pieces built from your drawing.", ["Dining", "Study", "Pooja units", "One-off"], D['dining']),
]
rows = ''.join(f'''<div class="crow" id="{a}">{pic(p, t, 1400, cursor='View')}
<div><span class="idx">{n} / 05</span><h2 class="md split">{t}</h2><p class="lead fade">{d}</p>
<div class="chips fade">{''.join(f'<span>{c}</span>' for c in chips)}</div><a href="contact.html" class="btn solid magnetic">Enquire <i class="arr"></i></a></div></div>''' for a, n, t, d, chips, p in cat_rows)
mats = [("#C9A97E", "Natural Oak"), ("#98765B", "Muted Walnut"), ("#292B28", "Charcoal"), ("#7A806F", "Sage"),
        ("#DCD2C0", "Linen"), ("#B8AB97", "Stone"), ("#6F543E", "Dark Walnut"), ("#F2EEE6", "Ivory")]
mat_html = ''.join(f'<div class="mat{" plain" if c in ("#292B28", "#7A806F", "#F2EEE6") else ""}{" lt" if c in ("#C9A97E", "#DCD2C0", "#B8AB97", "#F2EEE6") else ""}" style="background:{c}{";outline:1px solid var(--line)" if c == "#F2EEE6" else ""}"><span>{n}</span></div>' for c, n in mats)
coll = page_hero("Collections", "Collections.", "Kitchens, wardrobes, living and complete interiors — each made to measure in our own factory.", '<a href="#kitchens" class="link">Start with kitchens</a>') + f'''
{HLIST}
<div class="wide-media" data-cursor="Play">{video(*V['kitchen'])}</div>
<section class="wrap" style="padding-top:clamp(40px,6vw,90px)">{rows}</section>
{FINISH}
<section class="pad dark"><div class="wrap"><div class="feature"><div class="ftext"><span class="label"><i class="shelf"></i>Material library</span><h2 class="lg split">Honest materials,<br>warm finishes.</h2><p class="lead fade">Oak, walnut, linen and stone. Visit the studio to see and touch every finish before you decide.</p><a href="contact.html" class="btn solid magnetic">Visit the studio <i class="arr"></i></a></div><div class="mats">{mat_html}</div></div></div></section>
{cta("lounge")}'''

# ---------------- MANUFACTURING ----------------
steps = [("01", "Design & measure", "Site measurement, layouts and 3D visuals before a single board is cut. You sign off every dimension.", K['island']),
         ("02", "CNC cutting", "Panels are cut, routed and drilled on CNC machines for repeatable precision on every module.", None),
         ("03", "Edge & finish", "Edge-banding, lamination and surface finishing in-house for clean, durable edges.", W['shelves']),
         ("04", "Quality check", "Every unit is inspected, hardware-tested and tagged before it leaves the line.", W['dark']),
         ("05", "Install", "Our own crews deliver and install on site, then walk you through care and use.", B['suite'])]
scards = ''.join(f'''<div class="scard"><span class="n">{n}</span><div><h3 class="md" style="font-size:clamp(28px,3vw,48px)">{t}</h3><p>{d}</p></div>
<div class="rimg">{video(*V['cnc']) if p is None else f'<img src="{img(p, 1000)}" alt="{t}" loading="lazy">'}</div></div>''' for n, t, d, p in steps)
manu = f'''
<section class="hero"><div class="media" data-hero-media>{video(*V['workshop'])}</div>
<div class="in wrap"><span class="label fade"><i class="shelf"></i>Manufacturing</span><h1 class="xl split">From drawing<br>board to doorstep.</h1>
<div class="row"><p class="fade">One factory, one standard. Modern machines for every stage of production — cutting, edging, drilling, finishing and assembly.</p><span class="scroll-cue"><i></i>Scroll</span></div></div></section>
<section class="pad wrap"><span class="label"><i class="shelf"></i>Why our own factory</span>
<p class="statement words" style="margin-top:36px">When the same team designs, manufactures and installs, nothing gets lost in between. That is how we keep <em>quality</em>, timelines and honest pricing under one roof.</p></section>
<section class="dark pad"><div class="wrap"><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap;margin-bottom:60px"><div><span class="label"><i class="shelf"></i>The process</span><h2 class="lg split" style="margin-top:24px">Five steps.<br>No <em>shortcuts.</em></h2></div><p class="lead fade">Every HAVEN piece follows the same path from first sketch to final fitting.</p></div>
<div class="stack">{scards}</div></div></section>
<section class="pad wrap"><span class="label"><i class="shelf"></i>Capabilities</span><h2 class="lg split" style="margin:24px 0 60px">Machines for<br>every stage.</h2>
<div class="caps">
<div class="cap fade"><div class="ic">01</div><h3>Panel processing</h3><p>CNC cutting, routing and drilling for accurate, repeatable modular parts.</p></div>
<div class="cap fade"><div class="ic">02</div><h3>Edge-banding</h3><p>Clean, sealed edges across laminates, veneers and acrylic finishes.</p></div>
<div class="cap fade"><div class="ic">03</div><h3>Hardware &amp; assembly</h3><p>Soft-close hinges, channels and lift-ups fitted and tested in-house.</p></div>
<div class="cap fade"><div class="ic">04</div><h3>Finishing</h3><p>Lamination, veneer, PU and lacquer finishes with consistent colour.</p></div>
<div class="cap fade"><div class="ic">05</div><h3>Quality control</h3><p>Dimension, finish and hardware checks on every unit before dispatch.</p></div>
<div class="cap fade"><div class="ic">06</div><h3>Installation</h3><p>Trained fitting crews and after-sales support after handover.</p></div></div></section>
<div class="wide-media" data-cursor="Play">{video(*V['lathe'])}</div>
{cta()}'''

# ---------------- PROJECTS ----------------
plist = [("res", "Residence kitchen", "Kitchen", K['dark']), ("res", "Walnut master suite", "Bedroom", B['walnut']),
         ("res", "Gallery walk-in", "Wardrobe", W['gallery']), ("com", "Corporate studio", "Office", O['office']),
         ("res", "Concrete & oak kitchen", "Kitchen", K['wood']), ("cus", "Family dining table", "Custom", D['dining']),
         ("res", "Open shelving closet", "Wardrobe", W['shelves']), ("com", "Open-plan workspace", "Office", O['open']),
         ("res", "Island kitchen", "Kitchen", K['island']), ("res", "Light living room", "Living", L['living']),
         ("res", "Hotel-style suite", "Bedroom", B['suite']), ("res", "Charcoal wardrobe", "Wardrobe", W['dark'])]
pm = ''.join(f'''<a class="proj" data-t="{t}" data-lb="{img(p, 2000)}" data-title="{n}" href="#">{pic(p, n, 900, cursor='Open')}<div class="cap"><h3>{n}</h3><small>{c}</small></div></a>''' for t, n, c, p in plist)
proj = page_hero("Projects", "Selected<br>work.", "Homes, offices and one-off pieces — designed, made and installed by HAVEN.",
                 '<div class="filters"><button class="on" data-f="all">All</button><button data-f="res">Residential</button><button data-f="com">Commercial</button><button data-f="cus">Custom</button></div>') + f'''
<section class="wrap" style="padding-bottom:clamp(90px,10vw,160px)"><div class="pmas">{pm}</div></section>{cta("lounge")}'''

# ---------------- ABOUT ----------------
principles = [("01", "Structure first", "The frame leads."), ("02", "Warmth from materials", "Oak, walnut, linen, stone."),
              ("03", "Quiet confidence", "Space is part of the design."), ("04", "Function you can feel", "Beauty that works."),
              ("05", "Built to scale", "From a label to a showroom.")]
about = page_hero("About", "Premium,<br>never distant.", "HAVEN designs and makes furniture, storage and interiors around the way people live.") + f'''
<div class="wide-media" data-cursor="View"><img src="{img(L['living'], 2000)}" alt="Living room interior" data-parallax></div>
<section class="pad wrap"><span class="label"><i class="shelf"></i>The name · Haven</span>
<p class="statement words" style="margin-top:36px">A haven is a place of shelter, calm and belonging — the one place you can truly be at ease. That is what every home we design should feel like: <em>safe</em>, balanced, and quietly confident.</p></section>
<section class="pad wrap" style="padding-top:0"><div class="founder">
<div class="card fade"><span class="label" style="color:var(--wal-l)">Founder</span>{MARK}<div><p class="sm">Akash Singh Jadhaun</p><span class="label" style="color:var(--wal-l)">Founder &amp; Director</span></div></div>
<div><span class="label"><i class="shelf"></i>From the founder</span><p class="quote split-soft" style="margin:30px 0 40px">We started HAVEN to make well-designed homes feel within reach — designed with the discipline of an architect, built in our own factory, and priced to feel approachable.</p>
<ul class="ticks fade"><li><span>Modular furniture, wardrobes, kitchens and cabinetry</span><span>01</span></li><li><span>Custom and made-to-order furniture</span><span>02</span></li><li><span>Residential and commercial interiors</span><span>03</span></li><li><span>Online home-living store, growing into accessories</span><span>04</span></li></ul></div></div></section>
<section class="dark pad"><div class="wrap"><span class="label"><i class="shelf"></i>Design principles</span><h2 class="lg split" style="margin:24px 0 70px">How we<br>show up.</h2>
<div class="principles">{''.join(f'<div class="fade"><b>{n}</b><h3>{t}</h3><p>{d}</p></div>' for n, t, d in principles)}</div></div></section>
<section class="pad wrap"><div class="feature rev"><div class="ftext"><span class="label"><i class="shelf"></i>Who we design for</span><h2 class="lg split">Homes, studios<br>and businesses.</h2>
<ul class="ticks fade"><li><span>Homeowners building a first considered home</span><span>Residential</span></li><li><span>Developers &amp; commercial clients needing reliable fit-outs</span><span>Commercial</span></li><li><span>Architects &amp; designers specifying modular systems</span><span>Trade</span></li><li><span>Online shoppers furnishing with confidence</span><span>Retail</span></li></ul>
<a href="projects.html" class="btn solid magnetic">See our work <i class="arr"></i></a></div>
{pic(B['bright'], 'Bright bedroom interior', 1400)}</div></section>
{cta()}'''

# ---------------- CONTACT ----------------
opts = ["Modular Kitchen", "Wardrobes", "Living & Bedroom", "Full Home Interior", "Commercial", "Custom Furniture"]
contact = page_hero("Contact", "Let’s design<br>your space.", "Tell us about your project. Our design team will call you to schedule a complimentary consultation.") + f'''
<section class="wrap" style="padding-bottom:clamp(90px,10vw,160px)"><div class="cgrid">
<div>{pic(K['light'], 'Kitchen interior', 1200, extra='style="aspect-ratio:4/5"')}
<div class="cinfo"><div><b>Founder</b>Akash Singh Jadhaun</div><div><b>Showroom &amp; factory</b>[Address to be confirmed]</div><div><b>Phone / WhatsApp</b><a href="#" data-wa>+91 XXXXX XXXXX</a></div><div><b>Email</b>hello@haven.example</div><div><b>Instagram</b><a href="https://www.instagram.com/the_spacepreneur/" target="_blank" rel="noopener">@the_spacepreneur</a></div></div></div>
<div><form class="enq" id="enq"><span class="label"><i class="shelf"></i>Enquiry</span>
<p class="label" style="margin-top:34px;color:#7b7e77">I’m interested in</p><div class="opts">{''.join(f'<label><input type="radio" name="type" value="{o}" {"checked" if i == 0 else ""}><span>{o}</span></label>' for i, o in enumerate(opts))}</div>
<div class="two"><div class="fld"><input id="f-name" name="name" placeholder=" " required><label for="f-name">Your name</label></div><div class="fld"><input id="f-phone" name="phone" type="tel" placeholder=" " required><label for="f-phone">Phone number</label></div></div>
<div class="two"><div class="fld"><input id="f-city" name="city" placeholder=" "><label for="f-city">City</label></div><div class="fld"><input id="f-budget" name="budget" placeholder=" "><label for="f-budget">Approx. budget</label></div></div>
<div class="fld"><textarea id="f-msg" name="msg" rows="4" placeholder=" "></textarea><label for="f-msg">Tell us about your space</label></div>
<div style="margin-top:34px"><button class="btn solid magnetic" type="submit">Send on WhatsApp <i class="arr"></i></button></div></form>
<div class="faq" style="margin-top:90px"><span class="label"><i class="shelf"></i>Questions</span>
<details><summary>Is the design consultation really free?<i></i></summary><p>Yes. We visit or meet you at the studio, understand your space and share a layout and estimate before you commit.</p></details>
<details><summary>How long does a modular kitchen take?<i></i></summary><p>Timelines depend on size and finish. We share a production and installation schedule with every quote.</p></details>
<details><summary>Do you work with architects and builders?<i></i></summary><p>Yes — we work directly from your drawings and manufacture to specification for residential and commercial projects.</p></details>
<details><summary>What warranty do you offer?<i></i></summary><p>Every HAVEN piece carries a structural warranty and after-sales support. Details are shared with your quote.</p></details></div></div></div></section>'''


# ---------------- ESTIMATE ----------------
estimate = page_hero("Estimate", "What will it<br><em>cost?</em>", "An instant, indicative estimate for your kitchen, wardrobe or full home. Final price is confirmed after a free site measurement.") + f"""
<section class="wrap" style="padding-bottom:clamp(90px,10vw,160px)"><div class="calc" id="calc">
<div class="calc-in">
<p class="label">1 · What are you planning?</p><div class="opts" data-g="type"><label><input type="radio" name="ctype" value="kitchen" checked><span>Modular Kitchen</span></label><label><input type="radio" name="ctype" value="wardrobe"><span>Wardrobe</span></label><label><input type="radio" name="ctype" value="home"><span>Full Home Interior</span></label></div>
<p class="label" style="margin-top:44px">2 · Size · <b id="c-size">12</b> <span id="c-unit">running ft</span></p><input type="range" id="c-range" min="6" max="30" step="1" value="12" class="range">
<p class="label" style="margin-top:44px">3 · Finish level</p><div class="opts"><label><input type="radio" name="ctier" value="0"><span>Essential · laminate</span></label><label><input type="radio" name="ctier" value="1" checked><span>Premium · acrylic / veneer</span></label><label><input type="radio" name="ctier" value="2"><span>Luxe · PU / solid wood</span></label></div>
<p class="note" style="margin-top:40px;font-size:13px;color:#7b7e77">Indicative only — includes standard hardware and installation. Appliances, civil and electrical work are quoted separately.</p></div>
<div class="calc-out"><div class="calc-img"><img id="c-img" src="{img(K['island'], 1200)}" alt=""></div><div class="calc-res"><span class="label">Your estimate</span><p class="calc-num" id="c-out">₹ 0</p><p class="calc-sub" id="c-desc"></p><button class="btn solid magnetic" id="c-send" type="button">Get exact quote on WhatsApp <i class="arr"></i></button></div></div>
</div></section>
<script>window.CALC_IMG={{kitchen:"{img(K['island'], 1200)}",wardrobe:"{img(W['walk'], 1200)}",home:"{img(L['living'], 1200)}"}};</script>
{cta("lounge")}"""

PAGES = [
    ("index.html", "HAVEN — Designed for better living | Modular Kitchens, Wardrobes & Interiors", "HAVEN designs and manufactures modular kitchens, wardrobes, furniture and interiors in its own factory. Book a complimentary design consultation.", home, False),
    ("collections.html", "Collections — HAVEN", "Modular kitchens, wardrobes, living and bedroom furniture, interiors and custom furniture by HAVEN.", coll, True),
    ("manufacturing.html", "Manufacturing — HAVEN", "Inside the HAVEN factory: CNC processing, edge-banding, finishing, quality control and installation.", manu, False),
    ("projects.html", "Projects — HAVEN", "Selected residential, commercial and custom projects designed and built by HAVEN.", proj, True),
    ("about.html", "About — HAVEN", "HAVEN — premium without being distant. Founded by Akash Singh Jadhaun.", about, True),
    ("estimate.html", "Cost Estimate — HAVEN", "Instant indicative cost estimate for a modular kitchen, wardrobe or full home interior by HAVEN.", estimate, True),
    ("contact.html", "Contact — HAVEN", "Book a complimentary design consultation with HAVEN.", contact, True),
]
for fn, t, d, b, lt in PAGES:
    open(fn, "w").write(layout(fn, t, d, b, lt))
    print("wrote", fn)
