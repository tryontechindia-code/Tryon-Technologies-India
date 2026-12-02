#!/usr/bin/env python3
"""Tryon Technologies, static site generator.
Usage:  python3 build.py [--site-url https://USER.github.io/REPO]
Reads content.json (products, services) and writes every .html page, sitemap.xml and the catalogue script into ./site
"""
import json, re, sys, os, html
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
SITE_URL = 'https://YOUR-USERNAME.github.io/YOUR-REPO'
if '--site-url' in sys.argv: SITE_URL = sys.argv[sys.argv.index('--site-url') + 1].rstrip('/')
D = json.load(open(os.path.join(HERE, 'content.json'), encoding='utf8'))
EMAIL = 'tryontechindia@gmail.com'
e = html.escape
IC = {
 'code': '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
 'cpu': '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3M15 1v3M9 20v3M15 20v3M20 9h3M20 14h3M1 9h3M1 14h3"/>',
 'net': '<rect x="9" y="2" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="16" y="16" width="6" height="6" rx="1"/><path d="M12 8v4M5 16v-4h14v4"/>',
 'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/>',
 'cam': '<path d="M23 7l-7 5 7 5V7z"/><rect x="1" y="5" width="15" height="14" rx="2"/>',
 'bell': '<path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/>',
 'cloud': '<path d="M18 10h-1.3A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"/>',
 'wifi': '<path d="M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19.5" r="1"/><path d="M1.5 9a15 15 0 0 1 21 0"/>',
 'compass': '<circle cx="12" cy="12" r="10"/><polygon points="16.2 7.8 14.1 14.1 7.8 16.2 9.9 9.9 16.2 7.8"/>',
 'life': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="4"/><path d="M4.9 4.9l4.3 4.3M14.8 14.8l4.3 4.3M14.8 9.2l4.3-4.3M4.9 19.1l4.3-4.3"/>',
 'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>',
 'user': '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 'pin': '<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
 'chat': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 'up': '<path d="M12 19V5M5 12l7-7 7 7"/>',
 'bag': '<path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
 'calc': '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 10h2M14 10h2M8 14h2M14 14h2M8 18h8"/>',
 'db': '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.7-4 3-9 3s-9-1.3-9-3M3 5v14c0 1.7 4 3 9 3s9-1.3 9-3V5"/>',
}
def ic(k, cls=''): return f'<svg viewBox="0 0 24 24" aria-hidden="true" {cls}>{IC[k]}</svg>'
SVC_ICON = {'software': 'code', 'ai': 'cpu', 'network': 'net', 'cyber': 'shield', 'cctv': 'cam', 'security': 'bell', 'cloud': 'cloud', 'iot': 'wifi', 'consulting': 'compass', 'support': 'life'}
SVC_NAME = {'software': 'Software Development', 'ai': 'AI & Intelligent Solutions', 'network': 'Network & IT Infrastructure', 'cyber': 'Cybersecurity', 'cctv': 'CCTV & Surveillance', 'security': 'IDS, Fire Alarm & Access Control', 'cloud': 'Cloud Services', 'iot': 'IoT & Automation', 'consulting': 'IT Consulting', 'support': 'IT Support & AMC'}
SVC_BLURB = {'ai': 'AI-enabled business workflows, automation, intelligent applications, data processing and decision-support concepts.', 'software': 'Websites, portals, dashboards, custom business applications, APIs and digital platforms.', 'network': 'LAN/WAN, Wi-Fi, servers, routing, switching, structured connectivity and infrastructure management.', 'cyber': 'Security assessments, hardening, endpoint and access controls, backups and security awareness guidance.', 'cctv': 'Camera planning, installation, NVR/DVR configuration, remote monitoring and maintenance.', 'cloud': 'Cloud setup, migration planning, backup, access management and operational support.', 'iot': 'Connected devices, monitoring concepts, smart automation and technology integration.', 'security': 'Intrusion detection, alarm panels, sensors, fire detection and managed entry systems planned around site requirements.', 'support': 'Preventive maintenance, troubleshooting, infrastructure support and recurring technical assistance.', 'consulting': 'Technology assessment, solution planning, digital transformation guidance and implementation roadmaps.'}
SVC_ORDER = ['ai', 'software', 'network', 'cyber', 'cctv', 'cloud', 'iot', 'security', 'support', 'consulting']
SV = {s['slug']: s for s in D['services']}
for s in D['services']: s['name'] = SVC_NAME[s['slug']]
PR = {p['slug']: p for p in D['products']}
PAGES = []  # (file, title, description, priority)

def head(file, title, desc, extra_ld=''):
    og_img = 'assets/img/hero-control-room.webp'
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Tryon Technologies Pvt. Ltd.", "email": EMAIL, "founder": {"@type": "Person", "name": "Rudransh Mishra"}, "logo": SITE_URL + "/assets/img/tryon-mark.svg", "url": SITE_URL + "/", "description": "Business technology services including software development, AI, IT infrastructure, cybersecurity, CCTV, intrusion detection, fire alarm, access control, cloud, IoT and IT support.", "areaServed": "India"}
    full_title = title if file == 'index.html' else title + ' | Tryon Technologies'
    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#071b3a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tryon Technologies Pvt. Ltd.">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE_URL}/{og_img}">
<meta property="og:url" content="{SITE_URL}/{'' if file == 'index.html' else file}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE_URL}/{'' if file == 'index.html' else file}">
<link rel="icon" type="image/svg+xml" href="assets/img/tryon-mark.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap">
<script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('tryon-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="stylesheet" href="assets/css/site.css">
<script type="application/ld+json">{json.dumps(ld)}</script>{extra_ld}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<div class="scroll-progress" id="progress"></div>
'''

def header(active):
    def a(href, label, key=None):
        cur = ' aria-current="page"' if active == (key or href) else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    svc = ''.join(f'<a href="{s}.html">{SVC_NAME[s]}</a>' for s in SVC_ORDER)
    comp = ''.join([f'<a href="about.html">About Us</a>', '<a href="portfolio.html">Our Work</a>', '<a href="industries.html">Industries</a>', '<a href="careers.html">Careers</a>', '<a href="contact.html">Contact</a>'])
    return f'''<div class="topbar"><div class="container"><span>Professional IT &amp; Digital Solutions</span><span><a href="mailto:{EMAIL}">{EMAIL}</a> &nbsp;|&nbsp; India • Serving Businesses</span></div></div>
<header class="site-header"><div class="container">
<a class="brand" href="index.html" aria-label="Tryon Technologies home"><img src="assets/img/tryon-mark.svg" alt="Tryon Technologies logo" width="44" height="44"><span><b>TRYON</b><small>TECHNOLOGIES PVT. LTD.</small></span></a>
<nav class="nav" id="nav" aria-label="Main navigation">
{a('index.html', 'Home')}
<div class="dd"><button type="button" aria-expanded="false" aria-haspopup="true">Services <span aria-hidden="true">▾</span></button><div class="dd-panel">{svc}<a href="services.html"><b>All services →</b></a></div></div>
{a('solutions.html', 'Solutions')}{a('products.html', 'Products')}{a('tools.html', 'Tools')}{a('resources.html', 'Resources')}
<div class="dd"><button type="button" aria-expanded="false" aria-haspopup="true">Company <span aria-hidden="true">▾</span></button><div class="dd-panel">{comp}</div></div>
<a class="btn primary small" href="contact.html" style="margin-inline-start:8px">Get Started</a>
</nav>
<div class="tools">
<div class="lang"><button type="button" id="langBtn" aria-haspopup="true" aria-label="Choose website language">{ic('globe','width="18" height="18" style="stroke:currentColor;fill:none;stroke-width:1.8"')}<span id="langLabel" data-no-i18n>English</span></button><div class="lang-list" id="langList" role="menu" aria-label="Languages"></div></div>
<button class="icon-btn" id="themeBtn" type="button" aria-label="Switch colour theme" title="Switch colour theme">☾</button>
<button class="icon-btn" id="basketBtn" type="button" aria-label="Open enquiry basket" title="Enquiry basket">{ic('bag','width="20" height="20" style="stroke:currentColor;fill:none;stroke-width:1.8"')}<span class="badge" id="basketCount" data-n="0"></span></button>
<button class="icon-btn burger" id="burger" type="button" aria-label="Open navigation menu" aria-expanded="false" aria-controls="nav">☰</button>
</div></div></header>
<button class="icon-btn nav-close" id="navClose" type="button" aria-label="Close navigation menu" style="display:none">✕</button>
<div class="nav-scrim" id="navScrim"></div>
<div class="lang-note" id="langNote"><div class="container"><span>Some detailed technical text is shown in English.</span><button type="button" id="langGoogle">Translate the full page with Google</button></div></div>
<div id="google_translate_element" aria-hidden="true"></div>
<main id="main">
'''

def footer():
    return f'''</main>
<footer class="site-footer"><div class="container"><div class="foot-grid">
<div><h3 data-no-i18n>TRYON TECHNOLOGIES</h3><p>A founder-led technology company focused on software, AI, infrastructure, cybersecurity, CCTV, cloud, IoT and IT support.</p><p><strong style="color:#fff">Founder &amp; Director:</strong> Rudransh Mishra</p></div>
<div><h3>Services</h3><a href="software.html">Software Development</a><a href="ai.html">AI Solutions</a><a href="network.html">Network &amp; Infrastructure</a><a href="cyber.html">Cybersecurity</a><a href="cctv.html">CCTV &amp; Surveillance</a><a href="security.html">IDS, Fire &amp; Access Control</a></div>
<div><h3>Company</h3><a href="about.html">About Us</a><a href="industries.html">Industries</a><a href="portfolio.html">Our Work</a><a href="careers.html">Careers</a><a href="resources.html">Resources</a><a href="tools.html">Tools</a></div>
<div><h3>Contact</h3><a href="mailto:{EMAIL}" data-no-i18n>{EMAIL}</a><span>India • Business &amp; Technology Services</span><a href="contact.html">Contact form</a></div>
</div><div class="foot-bottom"><span>© <span id="year" data-no-i18n>2026</span> Tryon Technologies Pvt. Ltd. All rights reserved.</span><span>Illustrative visuals are not client project photographs.</span></div></div></footer>

<div class="fab"><a class="wa" id="waFab" href="#" target="_blank" rel="noopener" aria-label="Chat on WhatsApp" hidden>{ic('phone')}</a><button class="ai" id="aiBtn" type="button" aria-label="Open assistant">{ic('chat')}</button><button class="top" id="toTop" type="button" aria-label="Back to top">{ic('up')}</button></div>
<section class="assist" id="assist" aria-label="Tryon assistant"><div class="assist-head"><div><b>Tryon Assistant</b><small>Quick answers about our services</small></div><button type="button" id="aiClose" aria-label="Close assistant">✕</button></div><div class="assist-log" id="aiLog" aria-live="polite"></div><div class="quick" id="aiQuick"></div><form id="aiForm"><input id="aiIn" maxlength="600" placeholder="Type your question…" aria-label="Your question" autocomplete="off"><button type="submit">Send</button></form></section>
<div class="drawer-scrim" id="drawerScrim"></div>
<aside class="drawer" id="drawer" aria-hidden="true" aria-label="Enquiry basket"><header><h3>Enquiry basket</h3><button class="icon-btn" id="drawerClose" type="button" aria-label="Close basket">✕</button></header><div class="drawer-body" id="drawerBody"></div><footer><button class="btn primary" id="sendBasket" type="button">Send enquiry by email</button><button class="btn outline" id="waBasket" type="button" hidden>Send on WhatsApp</button><button class="btn outline small" id="clearBasket" type="button">Clear basket</button><p class="fine" style="margin:0">Quantities are for enquiry only. Specifications, availability and pricing are confirmed in the quotation.</p></footer></aside>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="assets/js/config.js"></script>
<script src="assets/js/catalog.js"></script>
<script src="assets/js/i18n.js"></script>
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''

def page_hero(title, lead, crumb, eyebrow):
    return f'''<section class="page-hero"><div class="container"><div class="crumb"><a href="index.html">Home</a>{crumb}</div><div class="eyebrow">{eyebrow}</div><h1>{title}</h1><p>{lead}</p></div></section>
'''
def cta(h, p, label, href='contact.html'):
    return f'<section class="section"><div class="container"><div class="cta-band reveal"><div><h2>{h}</h2><p>{p}</p></div><a class="btn" href="{href}">{label} →</a></div></div></section>\n'
def write(file, title, desc, active, body, prio='0.7', extra_ld=''):
    open(os.path.join(OUT, file), 'w', encoding='utf8').write(head(file, title, desc, extra_ld) + header(active) + body + footer())
    PAGES.append((file, prio))
def svc_card(s, delay=''):
    return f'<a class="card reveal {delay}" href="{s}.html" style="text-decoration:none;color:inherit"><div class="ico">{ic(SVC_ICON[s])}</div><h3>{SVC_NAME[s]}</h3><p>{SVC_BLURB[s]}</p><span class="more">Explore service</span></a>'
def prod_card(p):
    return f'<article class="p-card reveal"><a href="{p["slug"]}.html" aria-label="{e(p["name"])}"><img src="assets/img/{p["img"]}" alt="{e(p["alt"])}" loading="lazy" width="900" height="650"></a><div class="p-body"><span class="p-code" data-no-i18n>{e(p["code"])}</span><h3 data-no-i18n>{e(p["name"])}</h3><p>{e(p["desc"])}</p><div class="p-actions"><a class="btn outline small" href="{p["slug"]}.html">View details</a><button class="btn primary small" data-add="{p["slug"]}" type="button">Add to enquiry basket</button></div></div></article>'
FAQ = [
 ('Can Tryon handle both products and installation?', 'Yes. Requirements can include product selection, supply coordination, installation, configuration, testing and support. The exact scope is confirmed in the proposal.'),
 ('Can I request a site visit and bill of materials?', 'Send the site location, project type, approximate device count and preferred timeline through the enquiry form. A site assessment and BOQ can be discussed based on scope.'),
 ('Do catalogue product names represent fixed manufacturer models?', 'No. Catalogue names are presentation labels. Manufacturer, exact model, specifications, warranty, availability and pricing are confirmed in the quotation.'),
 ('Can Tryon support existing CCTV or network installations?', 'Support can be discussed for existing systems after reviewing equipment details, site conditions, access and the required service scope.'),
 ('Does the website enquiry form store my information?', 'By default the form opens your email application with the enquiry details and does not store anything on the website. If the company enables an online form service, your message is sent to that service instead.'),
]
def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details class="q reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'

# ============================ HOME ============================
def home():
    cards = ''.join(svc_card(s, f'd{i % 3 + 1}') for i, s in enumerate(['software', 'ai', 'network', 'cyber', 'cctv', 'security', 'cloud', 'support']))
    feat = ''.join(prod_card(PR[s]) for s in ['visiondome-360', 'recordvault-nvr', 'powerlink-poe-switch', 'accesskey-bio-terminal'])
    marq = ['Web Development', 'Custom Software', 'AI &amp; Automation', 'Networking', 'Cybersecurity', 'CCTV', 'Fire Alarm', 'Access Control', 'Cloud', 'IT Support', 'IoT']
    track = ''.join(f'<span>{m}</span><i>•</i>' for m in marq * 2)
    inds = ''.join(f'<div class="ind reveal"><span aria-hidden="true">{i}</span>{n}</div>' for i, n in [('🏢', 'Corporate &amp; Enterprise'), ('🏭', 'Manufacturing'), ('🛍️', 'Retail &amp; E-commerce'), ('🏥', 'Healthcare'), ('🎓', 'Education'), ('🏨', 'Hotels &amp; Hospitality')])
    body = f'''<section class="hero" style="--hero-img:url('assets/img/hero-control-room.webp')"><canvas id="net" aria-hidden="true"></canvas>
<div class="container hero-grid"><div class="reveal"><div class="eyebrow">Technology • Innovation • Business Growth</div><h1>Smart Security. <span class="gradient-text">Smarter Technology.</span> Better Business.</h1>
<p class="lead">Tryon Technologies Pvt. Ltd. helps businesses build, secure and scale with practical technology: from software and AI to networking, cybersecurity, CCTV, cloud, IoT and managed IT support.</p>
<div class="hero-cta"><a class="btn primary" href="services.html">Explore Our Services →</a><a class="btn ghost" href="contact.html">Let's Talk</a></div>
<div class="chips"><span class="chip"><i></i>Site-first requirement planning</span><span class="chip"><i></i>Products + installation + support</span><span class="chip"><i></i>Founder-led</span></div></div>
<div class="hero-visual reveal d2"><div class="hero-frame"><img src="assets/img/monitoring-control-room.webp" alt="Illustrative security monitoring control room" fetchpriority="high" width="900" height="650"></div><div class="float-card f1"><b>360°</b>Technology Services</div><div class="float-card f2"><b>Secure</b>Business Infrastructure</div><div class="float-card f3"><b>Smart</b>Digital Solutions</div></div></div></section>
<div class="marquee" aria-hidden="true"><div class="marquee-track">{track}</div></div>
<div class="container stats"><div class="stats-grid reveal"><div class="stat"><b data-count="10">10</b><span>Technology services</span></div><div class="stat"><b data-count="14">14</b><span>Catalogue products</span></div><div class="stat"><b data-count="11">11</b><span>Industries we can serve</span></div><div class="stat"><b data-count="6">6</b><span>Website languages</span></div></div></div>

<section class="section"><div class="container"><div class="section-head reveal"><div class="eyebrow">What We Do</div><h2>Everything your business needs to build a stronger digital presence.</h2><p>One professional technology partner for development, infrastructure, security and ongoing support.</p></div>
<div class="cards">{cards}</div><p style="text-align:center;margin-top:32px"><a class="btn outline" href="services.html">View all 10 services →</a></p></div></section>

<section class="section alt"><div class="container"><div class="section-head reveal"><div class="eyebrow">Solution Finder</div><h2>Not sure where to start? Tell us what you need.</h2><p>Pick your requirement and where it will be used. You get a suggested starting point and can send it to Tryon in one click.</p></div>
<div class="finder reveal" id="finder"><div class="finder-q"><div class="field"><span class="lbl">What do you need?</span><div class="opts" id="fNeeds"></div></div><div class="field"><span class="lbl">Where will it be used?</span><div class="opts" id="fPlaces"></div></div><p class="fine">This is a guide, not a quotation. Final scope is confirmed after a site assessment.</p></div><div class="finder-r" id="fOut" aria-live="polite"></div></div></div></section>

<section class="section"><div class="container"><div class="section-head reveal"><div class="eyebrow">Why Tryon</div><h2>Technology with a business-first mindset.</h2><p>We focus on outcomes: dependable systems, better productivity, stronger security and a professional digital presence.</p></div>
<div class="steps"><div class="step reveal d1"><b>01</b><h3>Understand</h3><p>We first understand your business, users, pain points and goals.</p></div><div class="step reveal d2"><b>02</b><h3>Plan</h3><p>We define the right technology approach, scope and implementation path.</p></div><div class="step reveal d3"><b>03</b><h3>Build</h3><p>Our solutions are designed for usability, scalability and maintainability.</p></div><div class="step reveal d1"><b>04</b><h3>Support</h3><p>We stay focused on continuity, improvements and long-term technology value.</p></div></div></div></section>

<section class="section alt"><div class="container"><div class="section-head reveal"><div class="eyebrow">Product Catalogue</div><h2>Surveillance, networking and security products.</h2><p>Exact brand, model, specifications and pricing are confirmed during enquiry.</p></div>
<div class="p-grid">{feat}</div><p style="text-align:center;margin-top:32px"><a class="btn primary" href="products.html">Browse all 14 products →</a></p></div></section>

<section class="section"><div class="container"><div class="section-head reveal"><div class="eyebrow">Free Tools</div><h2>Plan your project with built-in calculators.</h2><p>Estimate CCTV storage, PoE power budget and network bandwidth before you request a quotation.</p></div>
<div class="cards"><a class="card reveal d1" href="tools.html#storage" style="text-decoration:none;color:inherit"><div class="ico">{ic('db')}</div><h3>CCTV storage calculator</h3><p>Cameras, resolution, retention days and RAID in, drives out.</p><span class="more">Open tool</span></a><a class="card reveal d2" href="tools.html#poe" style="text-decoration:none;color:inherit"><div class="ico">{ic('bell')}</div><h3>PoE power budget</h3><p>Check whether your switch can power every camera and access point.</p><span class="more">Open tool</span></a><a class="card reveal d3" href="tools.html#bandwidth" style="text-decoration:none;color:inherit"><div class="ico">{ic('net')}</div><h3>Network bandwidth estimator</h3><p>Know the load on your uplink and the internet upload needed for remote viewing.</p><span class="more">Open tool</span></a></div></div></section>

<section class="section alt"><div class="container"><div class="section-head reveal"><div class="eyebrow">Industries</div><h2>Technology that adapts to your environment.</h2></div><div class="ind-grid">{inds}</div><p style="text-align:center;margin-top:28px"><a class="btn outline" href="industries.html">See all industries →</a></p></div></section>

<section class="section"><div class="container"><div class="section-head reveal"><div class="eyebrow">FAQ</div><h2>Before you start a project</h2></div>{faq_html(FAQ[:3])}</div></section>
{cta('Ready to move forward?', 'One message can be the first step toward a better technology setup.', 'Get Started')}'''
    faq_ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ[:3]]}) + '</script>'
    write('index.html', 'Tryon Technologies Pvt. Ltd. | Smart Security, IT & Digital Solutions', 'Smart security, software, networking, CCTV, fire alarm, access control and business technology solutions from Tryon Technologies Pvt. Ltd.', 'index.html', body, '1.0', '\n' + faq_ld)

# ============================ LISTING PAGES ============================
def about():
    body = page_hero('A technology company built to solve real business problems.', 'Professional technology services with a practical approach to delivery, security and long-term support.', '<span>About Us</span>', 'About Tryon Technologies') + f'''
<section class="section"><div class="container two"><div class="reveal"><div class="eyebrow">Tryon Technologies Pvt. Ltd.</div><h2>We turn technology requirements into usable business solutions.</h2>
<p>Tryon Technologies Pvt. Ltd. is positioned as a professional technology partner for organizations that need dependable digital systems, secure infrastructure and responsive technical support. Our work can span from a new website or custom software platform to complete IT infrastructure, CCTV, cybersecurity, cloud, automation and ongoing maintenance.</p>
<p>We believe technology should be clear, useful and aligned with business objectives. That means understanding the requirement first, selecting the right technology, implementing it carefully and keeping the system supportable after launch.</p>
<ul class="checks"><li>Business-first planning</li><li>Scalable technology</li><li>Security-focused delivery</li><li>Responsive support</li></ul></div>
<div class="reveal d2"><img src="assets/img/structured-network.webp" alt="Illustrative structured network infrastructure" style="border-radius:22px;box-shadow:var(--shadow2)" loading="lazy" width="900" height="650"></div></div></section>
<section class="section alt"><div class="container"><div class="cards"><div class="card reveal d1"><span class="tag">Our Mission</span><h3>Make technology simpler, safer and more useful for business.</h3><p>We want organizations to spend less time struggling with disconnected technology and more time using reliable systems to serve customers, manage operations and grow.</p></div><div class="card reveal d2"><span class="tag">Our Vision</span><h3>Become a trusted technology partner for ambitious businesses.</h3><p>Our long-term vision is to build a professional technology company known for practical solutions, responsive support, transparent communication and the ability to handle both digital and physical IT requirements under one roof.</p></div></div></div></section>
<section class="section"><div class="container"><div class="section-head reveal"><div class="eyebrow">Leadership at Tryon</div><h2>Technology is built by people who take ownership.</h2><p>A founder-led approach keeps our thinking close to the customer: understand the real requirement, recommend what makes sense and stand behind the work.</p></div>
<div class="founder reveal"><img src="assets/img/rudransh-mishra-founder.webp" alt="Rudransh Mishra, Founder and Director of Tryon Technologies" loading="lazy" width="900" height="1100"><div><span class="tag">Founder &amp; Director</span><h3 style="font-size:1.6rem">Rudransh Mishra</h3><p class="fine">Founder &amp; Director, Tryon Technologies Pvt. Ltd.</p><h4 style="margin-top:22px">A Message from the Owner</h4><blockquote>“Build trust first. Technology follows.”</blockquote>
<p>At Tryon Technologies, my aim is to build a company that businesses can rely on when technology becomes important to their growth, security and day-to-day operations.</p>
<p>We do not want to be just another vendor who delivers a product and disappears. We want to understand how a business actually works, identify the technology that can make a meaningful difference, and deliver it with clarity, responsibility and long-term support.</p>
<p>Whether the requirement is a website, custom software, AI automation, network infrastructure, cybersecurity, CCTV, cloud or managed IT support, our approach remains the same: listen carefully, plan professionally, execute properly and keep improving.</p>
<p>Every client interaction is an opportunity to earn trust. Every project is a reflection of our standards. And every member of the Tryon team has a role in building a company known for honest communication, dependable service and practical technology.</p></div></div></div></section>
<section class="section alt"><div class="container"><div class="section-head reveal"><div class="eyebrow">Our Values</div><h2>Trust. Quality. Responsibility. Innovation. Long-term Support.</h2></div>
<div class="values"><div class="card reveal d1"><h3>Client First</h3><p>Start with the business problem, not with a technology buzzword.</p></div><div class="card reveal d2"><h3>Professional Delivery</h3><p>Clear scope, clean execution and communication throughout the engagement.</p></div><div class="card reveal d3"><h3>Secure by Design</h3><p>Security and continuity should be considered from the beginning.</p></div><div class="card reveal d1"><h3>Long-Term Thinking</h3><p>Build systems that can be maintained, improved and supported over time.</p></div></div>
<p style="text-align:center;margin-top:34px;font:700 1.15rem var(--head)" class="reveal">Leadership principle: Do the right technical work, and make it understandable to the client.</p></div></section>
{cta('Have a technology requirement?', 'Tell us what you are trying to build, improve or secure.', 'Start a Conversation')}'''
    write('about.html', 'About Us', 'Tryon Technologies Pvt. Ltd. is a founder-led technology company for software, infrastructure, security and support. Meet our founder and our values.', 'about.html', body, '0.8')

def services():
    body = page_hero('Complete technology services for modern businesses.', 'Choose one service or combine multiple capabilities into a single business technology program.', '<span>Services</span>', 'Our Services') + '<section class="section"><div class="container"><div class="cards">' + ''.join(svc_card(s, f'd{i % 3 + 1}') for i, s in enumerate(SVC_ORDER)) + '</div></div></section>' + cta('Not sure which service you need?', 'Use the solution finder or send us your requirement.', 'Contact Tryon')
    write('services.html', 'Services', 'Software, AI, networking, cybersecurity, CCTV, cloud, IoT, fire alarm, access control, consulting and IT support from Tryon Technologies.', 'services.html', body, '0.9')

def solutions():
    items = [('DIGITAL PRESENCE', 'Corporate Website', 'Professional web presence, lead capture, content structure and mobile-first experience.', 'software', 'code'), ('BUSINESS SYSTEMS', 'Custom Software', 'Workflow applications, portals, dashboards and integrations for operational teams.', 'software', 'cpu'), ('SMART SECURITY', 'CCTV & Monitoring', 'Connected surveillance and monitoring infrastructure for business environments.', 'cctv', 'cam'), ('IT INFRASTRUCTURE', 'Office Technology Setup', 'Network, Wi-Fi, servers, endpoints, security and structured support.', 'network', 'net'), ('AUTOMATION', 'IoT & Smart Operations', 'Connected technology concepts that improve visibility and repetitive workflows.', 'iot', 'wifi'), ('CONTINUITY', 'Managed IT Support', 'Maintenance and technical assistance designed to reduce avoidable downtime.', 'support', 'life')]
    cards = ''.join(f'<a class="card reveal d{i % 3 + 1}" href="{l}.html" style="text-decoration:none;color:inherit"><div class="ico">{ic(k)}</div><span class="tag">{t}</span><h3>{h}</h3><p>{p}</p><span class="more">Learn more</span></a>' for i, (t, h, p, l, k) in enumerate(items))
    body = page_hero('Technology programs designed around your business.', 'Our capabilities can be combined to solve larger business requirements end-to-end.', '<span>Solutions</span>', 'Business Solutions') + f'<section class="section"><div class="container"><div class="cards">{cards}</div></div></section>' + cta('Need a combined solution?', 'Tell us about your site and goals, and we will map the services you need.', 'Discuss Your Requirement')
    write('solutions.html', 'Business Solutions', 'Corporate websites, custom software, CCTV, office technology setups, IoT and managed IT support designed around your business.', 'solutions.html', body, '0.8')

def industries():
    L = [('🏢', 'Corporate & Enterprise'), ('🏭', 'Manufacturing'), ('🛍️', 'Retail & E-commerce'), ('🏥', 'Healthcare'), ('🎓', 'Education'), ('🏗️', 'Real Estate & Construction'), ('🏨', 'Hotels & Hospitality'), ('🚚', 'Logistics & Operations'), ('💼', 'Professional Services'), ('🏦', 'Finance & Business Services'), ('🏠', 'Residential / Society'), ('⚙️', 'Other Business Needs')]
    body = page_hero('Technology that adapts to different business environments.', 'Our services can be tailored to the workflows, security needs and operational scale of different sectors.', '<span>Industries</span>', 'Industries We Can Serve') + '<section class="section"><div class="container"><div class="ind-grid">' + ''.join(f'<div class="ind reveal"><span aria-hidden="true">{i}</span>{n.replace("&", "&amp;")}</div>' for i, n in L) + '</div></div></section>' + cta('Your industry. Your challenge. Our technology.', 'Tell us what you need and we will help map the right solution.', 'Discuss Your Requirement')
    write('industries.html', 'Industries', 'Corporate, manufacturing, retail, healthcare, education, real estate, hospitality, logistics and more: technology tailored to your sector.', 'industries.html', body, '0.6')

def resources():
    kb = [('CCTV BASICS', 'IP camera or analog CCTV?', 'Choose based on the existing cabling, recording platform, image requirements, network readiness and future expansion plan.', 'cctv.html', 'Explore CCTV service'), ('NETWORKING', 'What should a network BOQ include?', 'Typically: site points, cable routes, rack and patching, active devices, PoE budget, uplinks, power, testing and documentation.', 'network.html', 'Explore networking'), ('SECURITY', 'What is an IDS zone?', 'A zone is a logical input or group of inputs monitored by an intrusion panel. The exact arrangement depends on panel design and site requirements.', 'security.html', 'Explore IDS & fire safety')]
    cards = ''.join(f'<article class="card reveal d{i + 1}"><span class="tag">{a}</span><h3>{b}</h3><p>{c}</p><a class="more" href="{d}">{f}</a></article>' for i, (a, b, c, d, f) in enumerate(kb))
    body = page_hero('Clear answers to common technology questions.', 'Practical guidance to help businesses understand the basics before planning a technology project.', '<span>Resources</span>', 'Knowledge Centre') + f'<section class="section"><div class="container"><div class="cards">{cards}</div></div></section><section class="section alt"><div class="container"><div class="section-head reveal"><div class="eyebrow">Frequently Asked Questions</div><h2>Before you start a project</h2></div>{faq_html(FAQ)}</div></section>' + f'<section class="section"><div class="container"><div class="cta-band reveal"><div><h2>Plan before you buy</h2><p>Try the free calculators for CCTV storage, PoE budget and bandwidth.</p></div><a class="btn" href="tools.html">Open Tools →</a></div></div></section>' + cta('Have a question not covered here?', 'Share your requirement and the team can guide you to the right service.', 'Ask Tryon')
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}) + '</script>'
    write('resources.html', 'Knowledge Centre', 'Answers to common CCTV, networking and security questions, plus FAQs about working with Tryon Technologies.', 'resources.html', body, '0.7', '\n' + ld)

def portfolio():
    W = [('01 · CONFIRMED CLIENT NAME', 'Mahadev Plywood — Website', 'Website project for Mahadev Plywood. The image is an illustrative visual, not a screenshot of the delivered website.', 'business-website.webp'), ('02 · PROJECT CATEGORY', 'CCTV Surveillance Deployment', 'Camera placement, recorder integration and monitoring planning for commercial environments.', 'retail-cctv.webp'), ('03 · PROJECT CATEGORY', 'Structured Network Cabling', 'Network rack organisation, patching, cable routing and connectivity planning.', 'structured-network.webp'), ('04 · PROJECT CATEGORY', 'Monitoring & Control Room', 'Centralised viewing environment and monitoring-workstation planning.', 'monitoring-control-room.webp'), ('05 · PROJECT CATEGORY', 'Access Control System', 'Entry-point access-control equipment and door integration planning.', 'access-control.webp'), ('06 · PROJECT CATEGORY', 'Fire Detection & Alarm', 'Fire detection and alarm-system planning for suitable premises.', 'fire-safety.webp'), ('07 · PROJECT CATEGORY', 'Network Installation & Support', 'Device connectivity, rack-side work and troubleshooting support.', 'network-maintenance.webp'), ('08 · PROJECT CATEGORY', 'Wireless Connectivity', 'Wi-Fi coverage and access-point placement planning for business spaces.', 'wireless-access-point.webp'), ('09 · PROJECT CATEGORY', 'IT Rack & Infrastructure', 'Equipment layout, rack readiness and structured infrastructure work.', 'network-rack.webp'), ('10 · PROJECT CATEGORY', 'Biometric & Entry Management', 'Biometric terminal and access workflow solution planning.', 'biometric-terminal.webp')]
    cards = ''.join(f'<article class="work reveal d{i % 3 + 1}"><div class="card-photo" style="background-image:url(\'assets/img/{im}\')" role="img" aria-label="Illustrative visual"></div><div class="p-body"><span class="p-code">{a}</span><h3>{b}</h3><p>{c}</p></div></article>' for i, (a, b, c, im) in enumerate(W))
    body = page_hero('10 project areas. One commitment to quality.', 'Tryon has worked across 10 projects, as shared by the company. The gallery below uses illustrative visuals to represent work categories; only the Mahadev Plywood website engagement is named as a client project here. Additional client names and real site photographs can be added after approval.', '<span>Our Work</span>', 'Selected Work &amp; Experience') + f'''<section class="section"><div class="container"><div class="p-grid">{cards}</div><p class="note reveal" style="margin-top:28px">Portfolio note: project-category cards 02–10 are representative presentation entries based on the service areas discussed, not independently verified client case studies. Replace each illustrative image with the actual project photograph and confirm the project description before publishing.</p></div></section>
<section class="section alt"><div class="container"><div class="section-head reveal"><div class="eyebrow">More projects</div><h2>Approved projects</h2></div><div class="cards" id="projectList"><div class="empty" style="grid-column:1/-1">Approved project write-ups will appear here once added.</div></div></div></section>
<section class="section"><div class="container"><div class="section-head reveal"><div class="eyebrow">Client feedback</div><h2>Trust is built through real experiences.</h2><p>Only approved customer feedback should be published here. No sample or fictional reviews are displayed.</p></div><div class="cards" id="testimonialList"><div class="empty" style="grid-column:1/-1">Client testimonials will appear here after they are reviewed and approved.</div></div></div></section>
{cta('Client logos & real projects', 'Send the genuine client names, logos and project photos and this section can be turned into a strong portfolio, without inventing any clients.', 'Send Portfolio Assets')}'''
    write('portfolio.html', 'Our Work', 'Selected work and project areas from Tryon Technologies: websites, CCTV, structured networking, access control, fire alarm and more.', 'portfolio.html', body, '0.7')

def careers():
    R = [('Software Developer', 'Build and maintain business applications, APIs and software solutions.'), ('Web Developer', 'Develop responsive, professional websites and digital experiences.'), ('Network Engineer', 'Work on networks, Wi-Fi, servers, routing, switching and support.'), ('CCTV / Security Technician', 'Support surveillance installation, configuration and field service.'), ('Cybersecurity Professional', 'Help improve security controls, hardening and technology risk management.'), ('UI/UX Designer', 'Design clear, modern and user-friendly digital experiences.'), ('IT Support Executive', 'Handle user support, troubleshooting, maintenance and service coordination.'), ('Sales & Business Development', 'Build client relationships and understand technology requirements.')]
    from urllib.parse import quote
    cards = ''.join(f'<article class="card reveal d{i % 3 + 1}"><div class="ico">{ic("user")}</div><h3>{h.replace("&", "&amp;")}</h3><p>{p}</p><a class="more" href="mailto:{EMAIL}?subject={quote("Application: " + h)}">Apply</a></article>' for i, (h, p) in enumerate(R))
    cards += f'<article class="card reveal"><div class="ico">{ic("mail")}</div><h3>General CV Submission</h3><p>Don\'t see your role? Send your profile for future opportunities.</p><a class="more" href="mailto:{EMAIL}?subject={quote("General CV Submission")}">Send CV</a></article>'
    body = page_hero('Build technology. Grow with us.', 'We can consider professionals, freshers and specialists across technology, support, security and business roles.', '<span>Careers</span>', 'Careers at Tryon') + f'<section class="section"><div class="container"><div class="cards">{cards}</div></div></section>'
    write('careers.html', 'Careers', 'Careers at Tryon Technologies: developers, network engineers, CCTV technicians, cybersecurity, UI/UX, IT support and sales roles.', 'careers.html', body, '0.5')

def contact():
    opts = ['Website / Software Development', 'AI & Automation', 'Network & IT Infrastructure', 'CCTV / Security Systems', 'Cybersecurity', 'Cloud / IT Support', 'Other']
    o = ''.join(f'<option value="{e(x)}">{e(x)}</option>' for x in opts)
    body = page_hero("Let's discuss what your business needs next.", 'Share your project, infrastructure, security or support requirement and start the conversation.', '<span>Contact</span>', 'Contact Tryon Technologies') + f'''<section class="section"><div class="container contact-grid"><div class="reveal"><h2 style="font-size:1.7rem">Business Enquiries</h2><p class="lead">Email us for software projects, IT infrastructure, CCTV, cybersecurity, cloud, automation, consulting and support requirements.</p>
<ul class="info-list"><li><span class="ico">{ic('mail')}</span><div><b>Email</b><small><a href="mailto:{EMAIL}" data-no-i18n>{EMAIL}</a></small></div></li><li><span class="ico">{ic('user')}</span><div><b>Leadership</b><small>Rudransh Mishra · Founder &amp; Director</small></div></li><li><span class="ico">{ic('pin')}</span><div><b>Coverage</b><small>India • Business &amp; Technology Services</small></div></li></ul>
<div class="note">Tip: include your business type, the problem you want to solve, the expected timeline and any existing system details. For product enquiries, add items to the enquiry basket first.</div>
<div class="actions"><button class="btn outline" type="button" onclick="document.getElementById('basketBtn').click()">Open enquiry basket</button><a class="btn outline" href="tools.html">Plan with free tools</a></div></div>
<div class="form-card reveal d2"><div class="eyebrow">Project enquiry</div><h2 style="font-size:1.5rem">Tell us about your requirement</h2><p class="fine">By default this form prepares an email in your mail application. It does not store your data on this website.</p>
<form id="contactForm" novalidate><input class="hp" type="text" name="company_site" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="form-row"><div class="field"><label for="f1">Your name</label><input id="f1" name="name" required maxlength="100" autocomplete="name"></div><div class="field"><label for="f2">Business email</label><input id="f2" name="email" type="email" required maxlength="120" autocomplete="email"></div></div>
<div class="form-row"><div class="field"><label for="f3">Phone (optional)</label><input id="f3" name="phone" type="tel" maxlength="30" autocomplete="tel"></div><div class="field"><label for="f4">What do you need?</label><select id="f4" name="service" required><option value="">Choose a service</option>{o}</select></div></div>
<div class="field"><label for="f5">Project details</label><textarea id="f5" name="message" rows="6" required maxlength="2000"></textarea></div>
<button class="btn primary" type="submit">Send enquiry →</button><div class="status" id="formStatus" role="status" aria-live="polite"></div></form></div></div></section>'''
    write('contact.html', 'Contact', 'Contact Tryon Technologies for software, networking, CCTV, cybersecurity, cloud and IT support requirements.', 'contact.html', body, '0.9')

def tools():
    def num(i, l, v, extra='', mn=0, st=1): return f'<div class="field"><label for="{i}">{l}</label><input id="{i}" type="number" min="{mn}" step="{st}" value="{v}" {extra}></div>'
    body = page_hero('Plan your CCTV and network project before you buy.', 'Three free calculators for storage, PoE power and bandwidth. They give planning estimates; final design is confirmed against manufacturer datasheets and the site.', '<span>Tools</span>', 'Free Planning Tools') + f'''<section class="section"><div class="container">
<div class="tabs" role="tablist"><button class="tab" role="tab" data-tab="storage" aria-selected="true">CCTV storage</button><button class="tab" role="tab" data-tab="poe" aria-selected="false">PoE power budget</button><button class="tab" role="tab" data-tab="bandwidth" aria-selected="false">Network bandwidth</button></div>
<div class="tool on" id="storage"><div class="panel"><h3>CCTV storage calculator</h3>
{num('sCams', 'Number of cameras', 16)}
<div class="field"><label for="sRes">Camera resolution</label><select id="sRes"><option value="2">2 MP (1080p)</option><option value="4">4 MP</option><option value="5" selected>5 MP</option><option value="8">8 MP (4K)</option></select></div>
{num('sBr', 'Bitrate per camera (Mbps, editable)', 4, mn=0.1, st=0.1)}
<div class="field"><label for="sMode">Recording mode</label><select id="sMode"><option value="1">Continuous (24 hours)</option><option value="0.5">Mixed (about 50% active)</option><option value="0.3">Motion based (about 30% active)</option></select></div>
{num('sDays', 'Retention (days)', 30)}
<div class="form-row"><div class="field"><label for="sHdd">Drive size (TB)</label><select id="sHdd"><option>4</option><option>6</option><option>8</option><option selected>12</option><option>16</option><option>20</option></select></div><div class="field"><label for="sRaid">Drive protection</label><select id="sRaid"><option value="none">No RAID</option><option value="5">RAID 5</option><option value="6">RAID 6</option><option value="10">RAID 10</option></select></div></div></div>
<div class="panel"><h3>Result</h3><div id="sOut" aria-live="polite"></div><p class="fine">Formula: bitrate (Mbps) × 10.8 GB per day × recording factor × cameras × days, plus 20% headroom. Real bitrate depends on codec, scene activity, frame rate and camera settings.</p><button class="btn primary" id="sSend" type="button">Send this estimate with an enquiry →</button></div></div>
<div class="tool" id="poe"><div class="panel"><h3>PoE power budget</h3><p class="fine">Typical watts are starting values. Check each device datasheet.</p>
<div class="form-row">{num('pFixN', 'Fixed cameras (qty)', 12)}{num('pFixW', 'Watts each', 8, mn=0.5, st=0.5)}</div>
<div class="form-row">{num('pPtzN', 'PTZ cameras (qty)', 2)}{num('pPtzW', 'Watts each', 30, mn=0.5, st=0.5)}</div>
<div class="form-row">{num('pApN', 'Wi-Fi access points (qty)', 3)}{num('pApW', 'Watts each', 15, mn=0.5, st=0.5)}</div>
<div class="form-row">{num('pAccN', 'Access control / biometric (qty)', 2)}{num('pAccW', 'Watts each', 8, mn=0.5, st=0.5)}</div>
<div class="form-row">{num('pOtherN', 'Other PoE devices (qty)', 0)}{num('pOtherW', 'Watts each', 10, mn=0.5, st=0.5)}</div>
{num('pBudget', 'Switch total PoE budget (W)', 240)}</div>
<div class="panel"><h3>Result</h3><div id="pOut" aria-live="polite"></div><p class="fine">Device watts are the power the device draws. The switch must supply more at the port to cover cable loss, so a 20% margin is applied. The total budget of the switch matters as much as the per-port class.</p><button class="btn primary" id="pSend" type="button">Send this estimate with an enquiry →</button></div></div>
<div class="tool" id="bandwidth"><div class="panel"><h3>Network bandwidth estimator</h3>
{num('bCams', 'Number of cameras', 16)}{num('bBr', 'Bitrate per camera (Mbps)', 4, mn=0.1, st=0.1)}{num('bLive', 'Live viewers on the local network (full streams)', 2)}{num('bRem', 'Remote viewers over the internet (sub-streams)', 3)}{num('bSub', 'Sub-stream bitrate (Mbps)', 0.5, mn=0.1, st=0.1)}
<div class="field"><label for="bLink">Link / uplink capacity (Mbps)</label><select id="bLink"><option value="100">100 Mbps</option><option value="1000" selected>1 Gbps (1000)</option><option value="2500">2.5 Gbps (2500)</option><option value="10000">10 Gbps (10000)</option></select></div></div>
<div class="panel"><h3>Result</h3><div id="bOut" aria-live="polite"></div><p class="fine">Keep a link below about 70% sustained load. Remote viewing is limited by the site's internet upload speed, not the local switch.</p><button class="btn primary" id="bSend" type="button">Send this estimate with an enquiry →</button></div></div>
</div></section>''' + cta('Want these numbers checked by an engineer?', 'Send your estimate and site details, and Tryon can review them against real product datasheets.', 'Contact Tryon')
    write('tools.html', 'Free Planning Tools', 'Free CCTV storage calculator, PoE power budget calculator and network bandwidth estimator from Tryon Technologies.', 'tools.html', body, '0.8')

def products():
    cards = ''.join(prod_card(p) for p in D['products'])  # static fallback, JS re-renders with filters
    body = page_hero('Technology products, selected for real business needs.', 'Explore our curated product families for surveillance, networking, access control and fire safety. Product names below are Tryon catalogue names; exact brand, model, technical specifications, availability and pricing are confirmed during enquiry.', '<span>Products</span>', 'Tryon Product Catalogue') + f'''<section class="section"><div class="container"><div class="p-tools"><div class="search"><label class="sr-only" for="pSearch">Search products</label><input id="pSearch" type="search" placeholder="Search cameras, NVR, switches, IDS, fire alarm…" autocomplete="off"></div><div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center"><label class="sr-only" for="pSort">Sort products</label><select id="pSort" style="width:auto"><option value="cat">Sort: catalogue order</option><option value="az">Sort: A to Z</option></select></div></div>
<div class="filters" id="pFilters" role="group" aria-label="Product category" style="margin-bottom:18px"></div><p class="count" id="pCount" aria-live="polite"></p><div class="p-grid" id="pGrid">{cards}</div></div></section>''' + cta('Need help choosing the right model?', 'Share your site details, device count and existing system information.', 'Discuss Your Requirement')
    write('products.html', 'Products', 'Tryon product catalogue: CCTV cameras, NVR, PoE switches, Wi-Fi, racks, biometric access, IDS and fire alarm products. Specifications confirmed on enquiry.', 'products.html', body, '0.9')

# ============================ DETAIL PAGES ============================
def service_page(s):
    sl = s['slug']; related = [x for x in SVC_ORDER if x != sl][:3]
    items = ''.join(f'<li>{i}</li>' for i in s['items']); meta = ''.join(f'<span>{m}</span>' for m in s['meta'])
    note = s['note']; lead_note = re.sub(r'^Our approach:\s*', '', note)
    rel = ''.join(svc_card(r, f'd{i + 1}') for i, r in enumerate(related))
    body = page_hero(s['title'], s['lead'], f'<a href="services.html">Services</a><span>{SVC_NAME[sl]}</span>', s['eyebrow']) + f'''<section class="section"><div class="container"><div class="detail-layout"><div class="d-photo reveal" style="background-image:url('assets/img/{s['img']}')" role="img" aria-label="{e(s['cap_b'])}"><div class="cap"><b>{s['cap_b']}</b><span>{s['cap_s']}</span></div></div>
<div class="d-box reveal d2"><span class="kicker">{s['kicker']}</span><h3>{s['h3']}</h3><p>{s['p']}</p><ul>{items}</ul><div class="meta">{meta}</div><div class="note"><strong>Our approach:</strong> {lead_note}</div><div class="actions"><a class="btn primary" href="contact.html?service={sl}">Discuss This Service →</a><a class="btn outline" href="mailto:{EMAIL}?subject={s['mail']}">Email Tryon</a></div></div></div></div></section>
<section class="section alt"><div class="container"><div class="section-head reveal"><div class="eyebrow">Related services</div><h2>Often combined with</h2></div><div class="cards">{rel}</div></div></section>''' + cta('Ready to discuss this service?', 'Share your requirement and we will suggest a practical way forward.', 'Contact Tryon')
    write(f'{sl}.html', SVC_NAME[sl], f"{s['lead']} {s['p']}"[:200], 'services.html', body, '0.7')

def product_page(p):
    d = p['detail']
    feats = ''.join(f'<li>{x}</li>' for x in d['features']); meta = ''.join(f'<span>{m}</span>' for m in d['meta'])
    infos = ''.join(f'<article class="card reveal d{i + 1}"><h3>{x["title"]}</h3><p>{x["intro"]}</p><ul>{"".join("<li>" + y + "</li>" for y in x["items"])}</ul></article>' for i, x in enumerate(d['infos']))
    note = d['note']; note_b, _, note_t = note.partition(':'); note_b = note_b + ':'
    rel = ''.join(prod_card(q) for q in D['products'] if q['category'] == p['category'] and q['slug'] != p['slug'])[:] or ''.join(prod_card(q) for q in D['products'][:3] if q['slug'] != p['slug'])
    cat_label = {'cctv': 'CCTV', 'network': 'Networking', 'access': 'Access control', 'ids': 'IDS', 'fire': 'Fire safety'}[p['category']]
    body = page_hero(p['name'], d['overview'], f'<a href="products.html">Products</a><span>{e(p["name"])}</span>', d['eyebrow']) + f'''<section class="section"><div class="container"><div class="detail-layout product-detail-layout"><div class="d-photo reveal"><img src="assets/img/{p['img']}" alt="{e(p['alt'])}" loading="eager" width="900" height="650"></div>
<div class="d-box reveal d2"><span class="kicker" data-no-i18n>{e(d['ref'])}</span><h3>Product overview</h3><p>{d['overview']}</p><h4>{d['features_title']}</h4><ul>{feats}</ul><div class="meta">{meta}</div><div class="note"><strong>{note_b}</strong>{note_t}</div>
<div class="actions"><button class="btn primary" data-add="{p['slug']}" type="button">Add to enquiry basket</button><a class="btn outline" href="contact.html">Request a Recommendation</a><a class="btn outline" href="mailto:{EMAIL}?subject=Product%20Enquiry%20-%20{p['name'].replace(' ', '%20')}">Email Product Enquiry</a></div></div></div>
<div class="info-grid">{infos}</div></div></section>
<section class="section alt"><div class="container"><div class="section-head reveal"><div class="eyebrow">Related products</div><h2>More in {cat_label}</h2></div><div class="p-grid">{rel}</div><p style="text-align:center;margin-top:28px"><a class="btn outline" href="products.html">Back to All Products</a></p></div></section>''' + cta(d['cta_h'], d['cta_p'], 'Discuss Your Requirement')
    write(f"{p['slug']}.html", p['name'], d['overview'][:200], 'products.html', body, '0.6')

# ============================ 404 + support files ============================
def not_found():
    page = head('404.html', 'Page not found', 'The page you are looking for could not be found.').replace('href="assets/', 'href="/assets/').replace('<link rel="canonical"', '<!-- <link rel="canonical"')
    body = '''<section class="section"><div class="container" style="text-align:center;max-width:640px"><div class="eyebrow" style="justify-content:center">Error 404</div><h1>Page not found</h1><p class="lead">The page you are looking for does not exist or has moved.</p><div class="hero-cta" style="justify-content:center"><a class="btn primary" href="./">Back to home</a><a class="btn outline" href="contact.html">Contact Tryon</a></div></div></section>'''
    open(os.path.join(OUT, '404.html'), 'w', encoding='utf8').write(head('404.html', 'Page not found', 'The page you are looking for could not be found.') + header('') + body + footer())

def support_files():
    cat = {'products': [{k: p[k] for k in ('slug', 'category', 'code', 'name', 'desc', 'bullets', 'img', 'alt')} for p in D['products']], 'services': [{'slug': s, 'title': SVC_NAME[s]} for s in SVC_ORDER]}
    open(os.path.join(OUT, 'assets/js/catalog.js'), 'w', encoding='utf8').write('/* generated by build.py */\nwindow.TRYON_CATALOG=' + json.dumps(cat, ensure_ascii=False) + ';\n')
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for f, pr in PAGES:
        sm.append(f'<url><loc>{SITE_URL}/{"" if f == "index.html" else f}</loc><lastmod>{date.today().isoformat()}</lastmod><priority>{pr}</priority></url>')
    sm.append('</urlset>')
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write('\n'.join(sm) + '\n')
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')

if __name__ == '__main__':
    for f in os.listdir(OUT):
        if f.endswith('.html'): os.remove(os.path.join(OUT, f))
    home(); about(); services(); solutions(); industries(); resources(); portfolio(); careers(); contact(); tools(); products()
    for s in D['services']: service_page(s)
    for p in D['products']: product_page(p)
    not_found(); support_files()
    print('pages:', len(PAGES) + 1)
