"""Generates index.html (illustrations are inline SVG, brand-book style). Run: python3 build.py"""
mark = '<svg viewBox="0 0 100 120" aria-hidden="true"><path fill="currentColor" d="M0 0h22v120H0zM78 0h22v120H78zM22 47h46v20H22z"/></svg>'
S = 'preserveAspectRatio="xMidYMax slice"'
FLOOR = '<rect y="400" width="400" height="100" fill="#C4B29B"/>'
BG = '<rect width="400" height="500" fill="#EDE8DC"/>'


def kitchen():
    return f'<svg viewBox="0 0 400 500" {S}>{BG}{FLOOR}<rect x="30" y="60" width="130" height="110" fill="#C9A97E"/><rect x="170" y="60" width="130" height="110" fill="#C9A97E"/><path d="M215 0h70l-10 60h-50z" fill="#292B28"/><rect x="30" y="190" width="270" height="12" fill="#DAD3C5"/><rect x="30" y="202" width="270" height="198" fill="#98765B"/><path d="M165 202v198M97 202v198M232 202v198M30 300h270" stroke="#6F543E" stroke-width="2"/><g fill="#E6C9A0"><rect x="55" y="250" width="40" height="4"/><rect x="125" y="250" width="40" height="4"/><rect x="195" y="250" width="40" height="4"/><rect x="262" y="250" width="30" height="4"/></g><rect x="310" y="100" width="70" height="300" fill="#292B28"/><path d="M345 100v300" stroke="#444"/><rect x="334" y="230" width="3" height="50" fill="#E6C9A0"/><rect x="352" y="230" width="3" height="50" fill="#E6C9A0"/></svg>'


def wardrobe():
    return f'<svg viewBox="0 0 400 500" {S}>{BG}{FLOOR}<rect x="50" y="50" width="170" height="350" fill="#C9A97E"/><path d="M135 50v350" stroke="#B08F63" stroke-width="2"/><rect x="123" y="200" width="3" height="60" fill="#292B28"/><rect x="144" y="200" width="3" height="60" fill="#292B28"/><rect x="220" y="50" width="130" height="350" fill="#E5C99D" stroke="#B08F63" stroke-width="6"/><rect x="236" y="76" width="38" height="24" fill="#9AA08F"/><rect x="290" y="76" width="40" height="24" fill="#fff"/><path d="M220 130h130M220 210h130M220 290h130" stroke="#B08F63" stroke-width="4"/><rect x="238" y="168" width="40" height="38" fill="#98765B"/><rect x="292" y="248" width="38" height="38" fill="#98765B"/><rect x="368" y="70" width="14" height="330" fill="#DDE1DB" stroke="#292B28" stroke-width="3"/></svg>'


def living():
    return f'<svg viewBox="0 0 400 500" {S}>{BG}<rect x="40" y="40" width="130" height="190" fill="#D8DFDA" stroke="#fff" stroke-width="5"/><path d="M105 40v190M40 135h130" stroke="#fff" stroke-width="4"/><rect x="210" y="90" width="150" height="110" fill="#DCD2C0"/><circle cx="260" cy="145" r="30" fill="#98765B"/><rect x="285" y="115" width="50" height="60" fill="#7A806F"/>{FLOOR}<rect x="60" y="300" width="270" height="85" rx="14" fill="#B8AB97"/><rect x="40" y="310" width="40" height="85" rx="14" fill="#A99C88"/><rect x="310" y="310" width="40" height="85" rx="14" fill="#A99C88"/><rect x="95" y="278" width="62" height="62" rx="8" fill="#98765B"/><rect x="170" y="284" width="62" height="56" rx="8" fill="#D8D0C3"/><rect x="245" y="278" width="62" height="62" rx="8" fill="#7A806F"/><rect x="110" y="415" width="170" height="10" fill="#98765B"/></svg>'


def interiors():
    slats = ''.join(f'<path d="M{60 + i * 14} 30v250"/>' for i in range(1, 20))
    return f'<svg viewBox="0 0 400 500" {S}>{BG}<rect x="60" y="30" width="280" height="250" fill="#98765B"/><g stroke="#7d6048" stroke-width="3">{slats}</g>{FLOOR}<rect x="60" y="270" width="280" height="90" rx="6" fill="#B8AB97"/><rect x="80" y="240" width="75" height="40" rx="6" fill="#fff"/><rect x="165" y="240" width="75" height="40" rx="6" fill="#fff"/><rect x="250" y="240" width="75" height="40" rx="6" fill="#9AA08F"/><rect x="60" y="322" width="280" height="18" fill="#7A806F"/><rect x="20" y="290" width="36" height="70" fill="#C9A97E"/><rect x="344" y="290" width="36" height="70" fill="#C9A97E"/><path d="M110 0v120M290 0v90" stroke="#292B28" stroke-width="2"/><circle cx="110" cy="130" r="14" fill="#F2E3C4"/><circle cx="290" cy="100" r="14" fill="#F2E3C4"/></svg>'


def custom():
    slats = ''.join(f'<path d="M{20 + i * 12} 276v124"/>' for i in range(1, 30))
    return f'<svg viewBox="0 0 400 500" {S}>{BG}<path d="M120 200V110a80 80 0 0 1 160 0v90z" fill="#D8DFDA" stroke="#292B28" stroke-width="7"/>{FLOOR}<rect x="20" y="250" width="360" height="26" fill="#C9A97E"/><rect x="20" y="276" width="360" height="124" fill="#98765B"/><g stroke="#7d6048" stroke-width="3">{slats}</g><rect x="50" y="215" width="26" height="35" rx="10" fill="#D8D0C3"/><rect x="85" y="205" width="14" height="45" rx="7" fill="#292B28"/><rect x="305" y="220" width="60" height="30" fill="#9AA08F"/><path d="M20 440h360M20 432v16M380 432v16" stroke="#292B28" stroke-width="1.5" fill="none"/><text x="200" y="468" text-anchor="middle" font-size="12" letter-spacing="3" fill="#6F543E" font-family="Inter">YOUR WIDTH</text></svg>'


def hero():
    return '<svg viewBox="0 0 680 560"><rect x="40" y="30" width="170" height="230" fill="#D8DFDA"/><path d="M125 30v230M40 145h170" stroke="#F2EEE6" stroke-width="6"/><rect x="290" y="50" width="220" height="150" fill="#DCD2C0"/><circle cx="360" cy="115" r="46" fill="#98765B"/><rect x="398" y="72" width="70" height="86" fill="#7A806F"/><rect x="330" y="176" width="140" height="4" fill="#292B28"/><rect y="470" width="680" height="90" fill="#C4B29B"/><rect x="150" y="320" width="360" height="130" rx="22" fill="#B8AB97"/><rect x="118" y="340" width="60" height="120" rx="24" fill="#A99C88"/><rect x="482" y="340" width="60" height="120" rx="24" fill="#A99C88"/><rect x="190" y="290" width="100" height="100" rx="12" fill="#98765B"/><rect x="305" y="300" width="90" height="90" rx="12" fill="#D8D0C3"/><rect x="410" y="290" width="100" height="100" rx="12" fill="#7A806F"/><rect x="200" y="486" width="260" height="14" fill="#98765B"/><rect x="560" y="60" width="6" height="410" fill="#292B28"/><path d="M535 60h60l-10-50h-40z" fill="#F0E3C4"/><path d="M600 470q20-90-4-150M600 470q-30-70-50-120M600 470q40-80 40-130" stroke="#7A806F" stroke-width="14" stroke-linecap="round" fill="none"/></svg>'


def wr():
    return '<svg viewBox="0 0 400 400" style="width:78%"><ellipse cx="200" cy="370" rx="150" ry="10" fill="#292B28" opacity=".12"/><g id="wr" class="wr"><rect id="wr-top" x="100" y="40" width="200" height="40" fill="#C9A97E"/><rect id="wr-body" x="100" y="80" width="200" height="270" fill="#C9A97E"/><path d="M200 40v310" stroke="#292B28" stroke-opacity=".25" stroke-width="2"/><rect x="186" y="170" width="4" height="60" fill="#292B28"/><rect x="210" y="170" width="4" height="60" fill="#292B28"/><rect x="118" y="350" width="8" height="20" fill="#292B28"/><rect x="274" y="350" width="8" height="20" fill="#292B28"/></g></svg>'


projs = [
    ('res', 'Residential', 'Home, thoughtfully completed.', 'Project 014', interiors()),
    ('com', 'Commercial', 'Fit-outs that keep working.', 'Project 021', kitchen()),
    ('res', 'Residential', 'Kitchens that work as hard as you do.', 'Project 027', kitchen()),
    ('com', 'Commercial', 'Order is calm.', 'Project 033', wardrobe()),
    ('res', 'Residential', 'Room to breathe.', 'Project 039', living()),
    ('cus', 'Custom', 'Made to your measure.', 'Project 044', custom()),
]
pj = ''.join(
    f'<article class="proj rv d{i % 3 + 1}" data-t="{t}"><div class="art">{a}</div><div class="tb"><div><small>{lab}</small><p>{ti}</p></div><div>{no}</div></div></article>'
    for i, (t, lab, ti, no, a) in enumerate(projs))
cats = [
    ('Modular Kitchens', '#98765B', 'Soft-close, made-to-measure carcasses in oak, walnut and laminate.', kitchen()),
    ('Wardrobes &amp; Storage', '#98765B', 'Everything in its place. Sliding, hinged and walk-in systems.', wardrobe()),
    ('Living &amp; Furniture', '#7A806F', 'Sofas, consoles and tables designed for proportion and comfort.', living()),
    ('Interiors', '#292B28', 'Residential and commercial interiors, delivered end to end.', interiors()),
]
cc = ''.join(
    f'<a href="#contact" class="cat rv d{i + 1}"><div class="art">{a}</div><div class="meta"><h3><span class="dot" style="background:{c}"></span>{n}</h3><p>{d}</p><span class="go">Explore →</span></div></a>'
    for i, (n, c, d, a) in enumerate(cats))
sw = [('#C9A97E', 'Natural Oak'), ('#98765B', 'Muted Walnut'), ('#292B28', 'Charcoal'), ('#7A806F', 'Sage'),
      ('#DCD2C0', 'Linen'), ('#B8AB97', 'Stone'), ('#6F543E', 'Dark Walnut'), ('#F2EEE6', 'Ivory')]
sws = ''.join(
    f'<div class="sw rv" style="background:{c};{"outline:1px solid var(--line)" if c == "#F2EEE6" else ""}"><span>{n}</span></div>'
    for c, n in sw)
steps = [('01', 'Design', 'Drawings, 3D renders and site measurement before a single board is cut.'),
         ('02', 'Cut', 'CNC panel processing for repeatable precision on every module.'),
         ('03', 'Finish', 'Edge-banding, lamination and hardware fitting in-house.'),
         ('04', 'Quality check', 'Every unit inspected and tagged before it leaves the line.'),
         ('05', 'Install', 'Our own fitting crews deliver and install on site.')]
st = ''.join(f'<div class="step rv d{i % 4 + 1}"><b>{n}</b><h3>{t}</h3><p>{d}</p></div>' for i, (n, t, d) in enumerate(steps))
caps = [('Panel processing', 'CNC cutting, routing and drilling for accurate modular parts.'),
        ('Edge-banding &amp; finishing', 'Clean, durable edges and surfaces across laminates and veneers.'),
        ('Hardware &amp; assembly', 'Soft-close fittings and tested assembly lines for kitchens and wardrobes.')]
cp = ''.join(f'<div class="cap rv"><h3>{t}</h3><p>{d}</p></div>' for t, d in caps)

html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>HEAVEN — Designed for better living | Modular Furniture &amp; Interiors</title>
<meta name="description" content="HEAVEN designs and manufactures modular kitchens, wardrobes, furniture and interiors. Book a complimentary design consultation.">
<meta name="theme-color" content="#292B28"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css"></head><body>
<div class="topbar">Complimentary design consultation · <a href="#contact" style="text-decoration:underline">Book a visit</a></div>
<header class="site"><div class="wrap nav">
<a href="#top" class="logo" aria-label="HEAVEN home">{mark}<span class="wm">HEAVEN</span></a>
<nav class="menu" id="menu"><a href="#about">About</a><a href="#collections">Collections</a><a href="#studio">Design Studio</a><a href="#factory">Manufacturing</a><a href="#projects">Projects</a><a href="#materials">Materials</a></nav>
<a class="btn solid" href="#contact">Book a visit</a><button class="burger" id="burger" aria-label="Menu"><i></i><i></i></button></div></header>
<main id="top">
<section class="hero"><div class="wrap"><div>
<span class="label rv">Furniture · Interiors · Living</span>
<h1 class="rv d1">Designed for<br>better living.</h1>
<p class="lead rv d2">Modular kitchens, wardrobes and interiors — designed with the discipline of an architectural studio and manufactured in our own factory.</p>
<div class="cta rv d3"><a class="btn solid" href="#collections">Explore collections</a><a class="btn ghost" href="#contact">Book a design visit</a></div></div>
<div class="hero-art rv d2">{hero()}</div></div><span class="scrollcue">Scroll ↓</span></section>
<section class="stats"><div class="wrap">
<div class="stat rv"><b data-count="150" data-suffix="+">150+</b><span>Projects delivered</span></div>
<div class="stat rv d1"><b data-count="10" data-suffix="+">10+</b><span>Years of experience</span></div>
<div class="stat rv d2"><b data-count="25000" data-suffix=" sq ft">25,000 sq ft</b><span>Factory floor</span></div>
<div class="stat rv d3"><b data-count="5" data-suffix=" yr">5 yr</b><span>Structural warranty</span></div></div></section>
<section id="about"><div class="wrap split"><div><i class="shelf rv"></i><span class="label rv">The HEAVEN idea</span>
<h2 class="rv d1" style="margin:16px 0 24px">A better-designed space creates a better everyday life.</h2>
<p class="lead rv d2">“Heaven” is read emotionally and architecturally, never literally. It is the feeling of entering a beautifully designed home: calm, balanced, and quietly confident.</p>
<p class="quote rv d3">Premium without being distant. Priced and presented to feel approachable.</p></div>
<ul class="principles rv d2"><li><b>01</b><span><strong>Structure first.</strong> The frame leads.</span></li><li><b>02</b><span><strong>Warmth from materials.</strong> Oak, walnut, linen, stone.</span></li><li><b>03</b><span><strong>Quiet confidence.</strong> Space is part of the design.</span></li><li><b>04</b><span><strong>Function you can feel.</strong> Beauty that works.</span></li><li><b>05</b><span><strong>Built to scale.</strong> From a label to a showroom.</span></li></ul></div></section>
<section id="collections" style="background:var(--paper)"><div class="wrap"><div class="head"><div><i class="shelf"></i><span class="label">Collections</span><h2 style="margin-top:14px">Four businesses,<br>one standard.</h2></div><p class="lead">Everything we make is considered for proportion, function and the feeling of arriving home.</p></div><div class="cats">{cc}</div></div></section>
<section id="studio" class="config"><div class="wrap split"><div class="stage rv"><i class="corner tl"></i><i class="corner tr"></i><i class="corner bl"></i><i class="corner br"></i>{wr()}</div>
<div><i class="shelf"></i><span class="label">Design studio · Made to measure</span><h2 style="margin:14px 0 18px">Linea Wardrobe, 2-Door</h2><p class="lead" style="margin-bottom:32px">Modular carcass with soft-close hinges and adjustable internal shelving. Choose a finish and width to preview.</p>
<span class="label">Finish · <span id="fname">Natural Oak</span></span>
<div class="chips" id="chips"><button class="chip" aria-pressed="true" aria-label="Natural Oak" data-c="#C9A97E" data-n="Natural Oak" style="background:#C9A97E"></button><button class="chip" aria-pressed="false" aria-label="Walnut" data-c="#98765B" data-n="Muted Walnut" style="background:#98765B"></button><button class="chip" aria-pressed="false" aria-label="Charcoal" data-c="#292B28" data-n="Charcoal" style="background:#292B28"></button><button class="chip" aria-pressed="false" aria-label="Sage" data-c="#7A806F" data-n="Sage" style="background:#7A806F"></button></div>
<span class="label">Width (mm)</span><div class="sizes" id="sizes"><button class="size" aria-pressed="false" data-s=".8">W 900</button><button class="size" aria-pressed="true" data-s="1">W 1200</button><button class="size" aria-pressed="false" data-s="1.18">W 1800</button></div>
<p class="specs">Made-to-measure carcass · Dimensions W <span id="wdim">1200</span> × D 580 × H 2100 mm</p><a class="btn solid" href="#contact">Request a quote</a></div></div></section>
<section id="factory" class="factory"><div class="wrap"><div class="head" style="margin-bottom:0"><div><i class="shelf"></i><span class="label">Manufacturing</span><h2 style="margin-top:14px;max-width:700px">From drawing board to doorstep.</h2></div><p class="lead">One brand, one factory, one standard — design, manufacture and installation under a single roof.</p></div>
<div class="steps">{st}</div><div class="caps">{cp}</div></div></section>
<section id="projects"><div class="wrap"><div class="head"><div><i class="shelf"></i><span class="label">Selected work</span><h2 style="margin-top:14px">Projects</h2></div><div class="filters" id="filters"><button class="on" data-f="all">All</button><button data-f="res">Residential</button><button data-f="com">Commercial</button><button data-f="cus">Custom</button></div></div><div class="projects">{pj}</div><p class="note">Illustrative artwork — to be replaced with real project photography.</p></div></section>
<section id="materials" class="materials"><div class="wrap"><div class="head"><div><i class="shelf"></i><span class="label">Material library</span><h2 style="margin-top:14px">Honest materials,<br>warm finishes.</h2></div><p class="lead">Visit the studio to touch every finish — oak, walnut, linen and stone.</p></div><div class="swatches">{sws}</div></div></section>
<section><div class="wrap why"><div class="rv"><h3>Made to measure</h3><p>Every piece fits your room, not the other way round.</p></div><div class="rv d1"><h3>Own factory</h3><p>Direct control of quality, timelines and cost.</p></div><div class="rv d2"><h3>Honest value</h3><p>Plain claims, real value, priced to feel approachable.</p></div><div class="rv d3"><h3>Design to install</h3><p>One team from first sketch to final fitting.</p></div></div></section>
<section id="contact" class="contact"><div class="wrap split"><div><i class="shelf"></i><span class="label">Book a design visit</span><h2 style="margin:14px 0 20px">Let’s design your space.</h2><p class="lead">Tell us about your project. Our design team will get in touch to schedule a complimentary consultation.</p>
<div class="info"><div><b>Owner</b>Akash Singh Jadhaun</div><div><b>Showroom &amp; Factory</b>[Address — to be confirmed]</div><div><b>Phone / WhatsApp</b>+91 XXXXX XXXXX</div><div><b>Email</b>hello@heaven.example</div></div></div>
<form id="enq"><div class="row"><input name="name" placeholder="Your name" required><input name="phone" type="tel" placeholder="Phone number" required></div><select name="type"><option>Modular Kitchen</option><option>Wardrobes &amp; Storage</option><option>Living &amp; Furniture</option><option>Residential Interiors</option><option>Commercial Interiors</option><option>Custom Furniture</option></select><textarea name="msg" rows="4" placeholder="Tell us about your project"></textarea><button class="btn light" type="submit">Send on WhatsApp</button></form></div></section>
</main>
<footer><div class="wrap"><div><div class="logo" style="color:var(--ivory)">{mark}<span class="wm">HEAVEN</span></div><p style="margin-top:16px;font-size:14px;max-width:280px">Designed for better living.<br>Furniture · Interiors · Living</p></div>
<div><h4>Collections</h4><ul><li><a href="#collections">Kitchens</a></li><li><a href="#collections">Wardrobes</a></li><li><a href="#collections">Living</a></li><li><a href="#collections">Interiors</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="#about">About</a></li><li><a href="#factory">Manufacturing</a></li><li><a href="#projects">Projects</a></li></ul></div>
<div><h4>Connect</h4><ul><li><a href="https://www.instagram.com/the_spacepreneur/" target="_blank" rel="noopener">Instagram</a></li><li><a href="#contact">WhatsApp</a></li><li><a href="#contact">Book a visit</a></li></ul></div>
<div class="fm"><span>© 2026 HEAVEN</span><span>Designed for better living.</span></div></div></footer>
<a class="wa" href="#contact">Book a visit</a>
<script src="js/main.js"></script></body></html>'''
open('index.html', 'w').write(html)
print('ok', len(html))
