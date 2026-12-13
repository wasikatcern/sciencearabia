---
layout: doctype-wrapper
title: Science Arabia
permalink: /
---
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ page.title | escape }}</title>
<meta name="description" content="An English-language science initiative exploring discovery, people, culture and society across the Arab world, with a growing directory of real Saudi and regional science institutions and outlets.">
<style>
:root{--ink:#172b32;--accent:#006e69;--sand:#f5f0e6;--line:#d9dedb;--muted:#526168;--card:#fff;--bg:#fff}
@media (prefers-color-scheme: dark){:root{--ink:#e7eeec;--accent:#5fd1c4;--sand:#132424;--line:#2b3a3a;--muted:#9fb0ad;--card:#0f1f1f;--bg:#0a1414}}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);font:17px/1.65 system-ui,sans-serif;background:var(--bg)}
a{color:var(--accent)}
a:focus-visible{outline:3px solid #b77a20;outline-offset:4px}
.wrap{max-width:1160px;margin:auto;padding:0 28px}
.mast{border-top:8px solid var(--accent);padding:36px 0 22px}
.brand{font:bold clamp(38px,7vw,76px)/1 Georgia,serif;letter-spacing:-.05em;margin:0}
.tag{color:var(--muted);margin:8px 0 0}
.nav{border-block:1px solid var(--line);padding:12px 0;display:flex;flex-wrap:wrap;gap:12px 25px;position:sticky;top:0;background:inherit;z-index:5}
.nav a{text-decoration:none;color:var(--ink);font-size:14px;font-weight:650}
.nav a:hover{text-decoration:underline}
.hero{margin:28px 0 40px;background:var(--sand);display:grid;grid-template-columns:1.2fr 1fr;min-height:350px}
.hero-copy{padding:clamp(24px,5vw,58px);align-self:center}
.hero-art{background:#123c43;display:grid;place-items:center;min-height:250px;overflow:hidden}
.hero-art img{width:100%;height:100%;object-fit:cover;display:block;align-self:stretch;justify-self:stretch}
.eyebrow{color:var(--accent);font-size:12px;font-weight:750;letter-spacing:.12em;text-transform:uppercase}
.hero h2{font:700 clamp(32px,4.5vw,56px)/1.06 Georgia,serif;margin:14px 0}
.section-title{font:700 32px/1.2 Georgia,serif;border-top:2px solid var(--ink);padding-top:16px;margin:42px 0 20px}
.section-sub{color:var(--muted);margin:-10px 0 24px;max-width:70ch}
.group-title{font:700 21px/1.25 Georgia,serif;margin:34px 0 14px;color:var(--ink)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.story{border-top:1px solid var(--line);padding:18px 0}
.story h3{font:700 25px/1.22 Georgia,serif;margin:12px 0}
.story p{color:var(--muted);font-size:15px}
.story .src{display:block;margin-top:10px;font-size:12.5px;color:var(--muted)}
.story img{width:100%;height:auto;border-radius:6px;display:block;margin:4px 0}
.res-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.res-card{border:1px solid var(--line);border-radius:10px;padding:16px 18px;background:var(--card)}
.res-card h4{margin:0 0 6px;font:700 17px/1.3 Georgia,serif}
.res-card p{margin:0;color:var(--muted);font-size:13.5px}
.res-card a.visit{display:inline-block;margin-top:10px;font-size:12.5px;font-weight:700;text-decoration:none}
.res-card a.visit:hover{text-decoration:underline}
.note{background:var(--sand);padding:22px;margin:24px 0;border-radius:6px}
.note p{margin:0 0 10px}
.note p:last-child{margin-bottom:0}
.footer{margin-top:50px;border-top:1px solid var(--line);padding:28px 0 48px;font-size:14px;color:var(--muted)}
@media(max-width:720px){.hero,.grid{grid-template-columns:1fr}.res-grid{grid-template-columns:1fr 1fr}.wrap{padding:0 18px}.hero-art{order:-1;min-height:180px;max-height:230px}}
@media(max-width:480px){.res-grid{grid-template-columns:1fr}}
</style>
</head>
<body><main class="wrap">
<header class="mast"><div class="brand">{{ page.title | escape }}</div><p class="tag">Exploring science. Inspiring curiosity.</p></header>
<nav class="nav" aria-label="Site sections"><a href="#features">Features</a><a href="#topics">Science explained</a><a href="#people">People &amp; society</a><a href="#resources">Resources</a><a href="#jobs">Science jobs</a><a href="#teachers">For teachers</a><a href="#internships">Internships</a><a href="#news">Newsroom</a><a href="#about">About</a></nav>

<section class="hero" id="features">
<div class="hero-copy">
<span class="eyebrow">A new science initiative · In development</span>
<h2>Science without boundaries.</h2>
<p>Exploring scientific discoveries, the people behind them, and their connections to culture and everyday life — from Arabia to the world. Below is a growing, hand-checked directory of real institutions and outlets actually publishing Arab science right now, alongside original explainers in progress.</p>
<a href="#resources">Explore the directory</a>
</div>
<div class="hero-art"><img src="images/science-arabia-hero.jpg" alt="AI-generated illustration of a star-filled night sky, with the Milky Way, over Arabian desert dunes" loading="eager"></div>
</section>

<section id="topics">
<h2 class="section-title">Science explained</h2>
<p class="section-sub">Plain-language explainers on big questions in physics, AI and the environment — some proposed, one already grounded in a real, sourced research program.</p>
<div class="grid">
<article class="story"><span class="eyebrow">Physics &amp; universe</span><h3>What is dark matter?</h3><p>Exploring the evidence for the invisible matter shaping our universe.</p><small>Proposed feature</small><a class="src" href="https://en.wikipedia.org/wiki/Dark_matter" target="_blank" rel="noopener">Read now: Dark matter, Wikipedia ↗</a></article>
<article class="story"><span class="eyebrow">AI &amp; discovery</span><h3>Can AI discover new laws of physics?</h3><p>How machine learning may help scientists uncover unexpected patterns in particle and astrophysics data.</p><small>Proposed feature</small><a class="src" href="https://www.quantamagazine.org/machine-scientists-distill-the-laws-of-physics-from-raw-data-20220510/" target="_blank" rel="noopener">Read now: "Machine Scientists" Distill the Laws of Physics From Raw Data, Quanta Magazine ↗</a></article>
<article class="story"><span class="eyebrow">Environment</span><h3>Mapping the Red Sea</h3><p>In 2022 the National Center for Wildlife, KAUST's Red Sea Research Center and OceanX ran a 19-week "Decade Expedition" that mapped roughly 62,000&nbsp;km² of Saudi seabed, recovered more than 2,800 biological and genetic samples, logged 44 crewed deep-sea dives, documented new coral species and identified over 20 "blue holes" now protected as a marine reserve.</p><a class="src" href="https://www.arabnews.com/saudi-arabia/saudi-red-sea-mapping-and-biodiversity-studies-boost-marine-protection-efforts-3010409" target="_blank" rel="noopener">Source: Arab News, on the Decade Expedition findings ↗</a></article>
</div>
</section>

<section id="people">
<h2 class="section-title">People &amp; society</h2>
<p class="section-sub">Real scientists and institutions whose work already embodies this initiative's mission — accurate, sourced, and linked.</p>
<div class="grid">
<article class="story"><span class="eyebrow">Featured scientist</span><h3>Hayat Sindi</h3><p>Saudi biotechnologist and the first Gulf-born woman to earn a PhD in biotechnology from Cambridge. She holds patents in low-cost diagnostic devices, co-founded the nonprofit Diagnostics for All, and in 2011 launched the <em>i2 Institute</em> to mentor young Saudi innovators. She served on the Shura Council and is a UNESCO Goodwill Ambassador for science education.</p><a class="src" href="https://en.wikipedia.org/wiki/Hayat_Sindi" target="_blank" rel="noopener">Read more ↗</a></article>
<article class="story"><span class="eyebrow">Science without borders</span><h3>SESAME, Jordan</h3><p>A synchrotron light source in Allan, Jordan, built under UNESCO's auspices to do physics, biology and materials research. It opened to users in 2017 and remains one of the clearest working examples of science diplomacy in the region.</p><a class="src" href="https://www.sesame.org.jo/" target="_blank" rel="noopener">sesame.org.jo ↗</a></article>
<article class="story"><span class="eyebrow">Gallery</span><h3>Science in pictures</h3><img src="images/science-in-pictures-1.jpg" alt="The ATLAS particle detector under construction at CERN, showing its toroid magnet system"><p>The ATLAS detector during construction at CERN, Switzerland. KFUPM is now part of this ATLAS/CERN Experiment. </p></article>
</div>
</section>

<section id="resources">
<h2 class="section-title">Explore Arab science</h2>
<p class="section-sub">A hand-checked directory of institutions and outlets actually covering Saudi and regional science today — the raw material this initiative draws on, so you don't have to wait for us to catch up.</p>
<div class="res-grid">
<div class="res-card"><h4>KAUST</h4><p>Saudi research university; home of the Red Sea Research Center and wide-ranging basic-science programs.</p><a class="visit" href="https://www.kaust.edu.sa/en/news" target="_blank" rel="noopener">kaust.edu.sa ↗</a></div>
<div class="res-card"><h4>KFUPM Research Centers</h4><p>20+ interdisciplinary research centers spanning AI, advanced materials, hydrogen, nuclear energy and aviation &amp; space.</p><a class="visit" href="https://ri.kfupm.edu.sa/" target="_blank" rel="noopener">ri.kfupm.edu.sa ↗</a></div>
<div class="res-card"><h4>KACST</h4><p>King Abdulaziz City for Science and Technology — Saudi Arabia's national science and technology agency.</p><a class="visit" href="https://www.kacst.gov.sa" target="_blank" rel="noopener">kacst.gov.sa ↗</a></div>
<div class="res-card"><h4>SDAIA</h4><p>Saudi Data &amp; AI Authority — leads national data and artificial-intelligence research policy.</p><a class="visit" href="https://sdaia.gov.sa/en" target="_blank" rel="noopener">sdaia.gov.sa ↗</a></div>
<div class="res-card"><h4>Misk Foundation</h4><p>Non-profit backing Saudi youth in science, technology and entrepreneurship.</p><a class="visit" href="https://misk.org.sa/en/" target="_blank" rel="noopener">misk.org.sa ↗</a></div>
<div class="res-card"><h4>SESAME</h4><p>Regional synchrotron light-source facility in Jordan, run as a cross-border science collaboration.</p><a class="visit" href="https://www.sesame.org.jo/" target="_blank" rel="noopener">sesame.org.jo ↗</a></div>
<div class="res-card"><h4>Saudi Press Agency (English)</h4><p>Saudi Arabia's official state news agency, including science, technology and research announcements.</p><a class="visit" href="https://www.spa.gov.sa/en" target="_blank" rel="noopener">spa.gov.sa ↗</a></div>
<div class="res-card"><h4>Arab News — Science</h4><p>Daily Saudi and regional science and technology coverage.</p><a class="visit" href="https://www.arabnews.com/tag/science" target="_blank" rel="noopener">arabnews.com ↗</a></div>
</div>
</section>

<section id="jobs">
<h2 class="section-title">Science jobs</h2>
<p class="section-sub">Rather than list specific postings, which go stale within days, these links go straight to live, pre-filtered searches — click through and you'll always see whatever is currently open, not a snapshot from whenever this page was last edited.</p>
<div class="res-grid">
<div class="res-card"><h4>KAUST Careers</h4><p>Direct from the source: current open positions at Saudi Arabia's flagship research university.</p><a class="visit" href="https://careers.kaust.edu.sa/" target="_blank" rel="noopener">Browse openings ↗</a></div>
<div class="res-card"><h4>Nature Careers</h4><p>Global academic and industry science job board — filter by country, field and career stage.</p><a class="visit" href="https://www.nature.com/naturecareers/jobs" target="_blank" rel="noopener">Search jobs ↗</a></div>
<div class="res-card"><h4>LinkedIn Jobs</h4><p>Pre-filtered search: "research scientist" roles located in Saudi Arabia.</p><a class="visit" href="https://www.linkedin.com/jobs/search/?keywords=research%20scientist&amp;location=Saudi%20Arabia" target="_blank" rel="noopener">See current results ↗</a></div>
<div class="res-card"><h4>Bayt.com</h4><p>The Gulf region's largest job site — research scientist listings across Saudi Arabia.</p><a class="visit" href="https://www.bayt.com/en/saudi-arabia/jobs/research-scientist-jobs/" target="_blank" rel="noopener">See current results ↗</a></div>
<div class="res-card"><h4>GulfTalent</h4><p>Gulf-focused job board — pre-filtered search for research roles.</p><a class="visit" href="https://www.gulftalent.com/jobs?keywords=research" target="_blank" rel="noopener">See current results ↗</a></div>
<div class="res-card"><h4>Academic Positions</h4><p>International academic job board — filter by field, country and institution type.</p><a class="visit" href="https://academicpositions.com/" target="_blank" rel="noopener">Search jobs ↗</a></div>
</div>
</section>

<section id="teachers">
<h2 class="section-title">Opportunities for science teachers</h2>
<p class="section-sub">Funded programmes, workshops and professional networks for in-service science teachers — most cover travel and accommodation.</p>
<div class="res-grid">
<div class="res-card"><h4>CERN International Teacher Programmes</h4><p>Fully-funded 1–2 week physics programmes at CERN, Geneva, for in-service science teachers worldwide.</p><a class="visit" href="https://education-programmes.web.cern.ch/for-teachers/international-programmes/" target="_blank" rel="noopener">See current programmes ↗</a></div>
<div class="res-card"><h4>Fermilab QuarkNet</h4><p>Hands-on particle-physics research and workshops for high-school physics teachers, part of a global outreach network.</p><a class="visit" href="https://education.fnal.gov/teacher-workshops/" target="_blank" rel="noopener">See current workshops ↗</a></div>
<div class="res-card"><h4>Science on Stage Europe</h4><p>Network of STEM teachers across 30+ countries sharing classroom ideas; biennial festival and national chapters.</p><a class="visit" href="https://www.science-on-stage.eu/" target="_blank" rel="noopener">science-on-stage.eu ↗</a></div>
<div class="res-card"><h4>Mawhiba</h4><p>Saudi foundation for gifted education — runs teacher training and professional-development programmes nationwide.</p><a class="visit" href="https://www.mawhiba.sa/en" target="_blank" rel="noopener">mawhiba.sa ↗</a></div>
</div>
</section>

<section id="internships">
<h2 class="section-title">Internships for students</h2>
<p class="section-sub">Paid, structured research placements at major labs and universities — most open to undergraduates in their later years.</p>
<div class="res-grid">
<div class="res-card"><h4>CERN Summer Student Programme</h4><p>8–13 week paid placement in experimental or theoretical physics at CERN, Geneva.</p><a class="visit" href="https://careers.cern/programmes/summer-studentship/" target="_blank" rel="noopener">See current call ↗</a></div>
<div class="res-card"><h4>CERN openlab Summer Student Programme</h4><p>9-week programme for computer-science students working on real CERN computing projects.</p><a class="visit" href="https://openlab.cern/cern-openlab-summer-student-programme/" target="_blank" rel="noopener">See current call ↗</a></div>
<div class="res-card"><h4>DESY Summer Student Programme</h4><p>Paid summer research placement in particle, photon or astroparticle physics, Hamburg/Zeuthen, Germany.</p><a class="visit" href="https://summerstudents.desy.de/" target="_blank" rel="noopener">summerstudents.desy.de ↗</a></div>
<div class="res-card"><h4>KAUST Saudi Summer Internship</h4><p>Research internship with KAUST faculty mentorship, for Saudi university students.</p><a class="visit" href="https://cemse.kaust.edu.sa/internship-opportunities/saudi-summer-internship-ssi" target="_blank" rel="noopener">See programme details ↗</a></div>
<div class="res-card"><h4>Misk Hub</h4><p>Browse current internship and traineeship programmes for Saudi students across many fields.</p><a class="visit" href="https://hub.misk.org.sa/" target="_blank" rel="noopener">hub.misk.org.sa ↗</a></div>
</div>
</section>

<section id="news">
<h2 class="section-title">Newsroom</h2>
<p class="section-sub">Refreshed automatically several times a day. Every item links back to the original source.</p>

{% assign unis = site.data.science_news.university_items %}
{% assign window = site.data.science_news.university_window_days | default: 7 %}
<h3 class="group-title">Research from Saudi universities</h3>
<p class="section-sub">Pulled directly from each university's own research news page, from the last {{ window }} days. These are categorised as research by the universities themselves, so nothing here is guesswork on our part.</p>
{% if unis and unis.size > 0 %}
<div class="grid">
{% for n in unis %}
<article class="story"><span class="eyebrow">{{ n.source }}{% if n.pub_date %} · {{ n.pub_date }}{% endif %}</span><h3><a href="{{ n.link }}" target="_blank" rel="noopener">{{ n.title }}</a></h3><p>{{ n.summary }}</p></article>
{% endfor %}
</div>
{% else %}
<div class="note">
<p>No new research announcements from the universities we track in the last {{ window }} days. This section fills itself as they publish.</p>
</div>
{% endif %}

{% assign news = site.data.science_news.items %}
<h3 class="group-title">From regional media</h3>
<p class="section-sub">Science and technology stories from general news feeds, selected by keyword match rather than by an editor — so expect the occasional miss.</p>
{% if news and news.size > 0 %}
<div class="grid">
{% for n in news %}
<article class="story"><span class="eyebrow">{{ n.source }}{% if n.pub_date %} · {{ n.pub_date }}{% endif %}</span><h3><a href="{{ n.link }}" target="_blank" rel="noopener">{{ n.title }}</a></h3><p>{{ n.summary }}</p></article>
{% endfor %}
</div>
{% else %}
<div class="note">
<p>The automated feed hasn't run yet, or didn't find anything on its last pass — check back soon, or see the Resources directory above for Arab science news being published right now.</p>
</div>
{% endif %}

<p class="section-sub" style="margin-top:28px;font-size:13px">Last refreshed {{ site.data.science_news.generated_at }} (UTC).</p>
<div class="note">
<p><strong>Planned next — research digest:</strong> Summary of notable papers recently published by researchers at leading Saudi universities, in plain language for a general audience, always linking back to the original paper.</p>
</div>
</section>

<section id="about">
<h2 class="section-title">About this initiative</h2>
<p>An English-language online science initiative in development, exploring fundamental and emerging sciences and their connections to technology, history, culture, education and society. Our aim is to make scientific discoveries accessible to a global audience and highlight research across Saudi Arabia and the wider Arab world.</p>
<p>An initiative by Dr. Wasikul Islam, Assistant Professor of Physics at KFUPM.</p>
<p>Editorial principle: accuracy, original sources, independent coverage and transparent attribution. Every factual claim on this page links to its source.</p>
</section>

<footer class="footer">{{ page.title | escape }} · Prototype · An independent personal project, not an official initiative of any university, research institution or government body.</footer>
</main></body></html>
