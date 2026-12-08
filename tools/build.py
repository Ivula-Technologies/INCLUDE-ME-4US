#!/usr/bin/env python3
"""Builds the INCLUDE ME 4US CBO static site (all pages share one header and footer).

Edit the CONFIG block, then run:  python3 tools/build.py
Pages are written to the repository root. Upload the root (or the zip) to public_html,
or let Vercel deploy it straight from GitHub (no build step).
"""
import html, json, os

# ----------------------------------------------------------------- CONFIG
# Leave a value empty ("") until it is confirmed. Empty values show as "To be added".
WHATSAPP = "254784438040"      # international format, digits only, e.g. "254712345678"
PHONE = "0784 438 040"      # as people should see it, e.g. "0712 345 678"
EMAIL = "includeme4us@gmail.com"      # e.g. "info@includeme4us.org"
LOCATION = ""        # e.g. "Kiambu County, Kenya"
MAP_LINK = ""        # Google Maps share link
REG_NO = ""          # CBO registration number once issued
MPESA_PAYBILL = ""   # donations: Paybill number
MPESA_ACCOUNT = ""   # donations: account name/number for the Paybill
MPESA_TILL = ""      # or a Till number
BANK = ""            # e.g. "Bank name, branch, account name, account number"
FACEBOOK = "https://www.facebook.com/share/p/1G92mX1dTW/"  # full URLs
INSTAGRAM = ""
TIKTOK = ""
X = "https://x.com/Includeme4usMe"
DOMAIN = ""          # e.g. "https://includeme4us.org" (used for share previews)
# Keep False until every guardian of the children in the photos and video has given
# written consent. While False, search engines are asked not to list the site.
PUBLIC = False
# ------------------------------------------------------------------------

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
NAME = "INCLUDE ME 4US"
FULL = "INCLUDE ME 4US CBO"
TAGLINE = "Empowering children to understand governance, exercise their rights and shape their future."
HELLO = "Hello INCLUDE ME 4US, "
YEAR = "2026"
e = html.escape

WA_SVG = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1s-.5-.1-.7.1-.8 1-.9 1.2-.3.2-.6.1a8.2 8.2 0 0 1-4.1-3.6c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1.1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.2 4.6c1.9.8 2.7.9 3.6.7a3.1 3.1 0 0 0 2-1.4 2.5 2.5 0 0 0 .2-1.4c-.1-.2-.3-.3-.6-.4zM12 21.8a9.8 9.8 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.8 17.8L.1 24l6.3-1.7a11.8 11.8 0 0 0 5.6 1.4 11.8 11.8 0 0 0 8.4-20.1z"/></svg>')

PAGES = [("index.html", "Home"), ("about.html", "About us"), ("what-we-do.html", "What we do"),
         ("get-involved.html", "Get involved"), ("contact.html", "Contact")]


def tba(v, label="To be added"):
    return e(v) if v else f'<span class="tba">{label}</span>'


def wa(label="Chat on WhatsApp", msg=HELLO, cls="btn btn-wa"):
    return f'<a class="{cls}" data-wa="{e(msg)}" href="contact.html">{WA_SVG}{e(label)}</a>'


def pic(name, alt, eager=False, sizes="(max-width: 860px) 100vw, 50vw"):
    lz = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture><source type="image/webp" srcset="assets/img/{name}-sm.webp 800w, assets/img/{name}.webp 1600w" sizes="{sizes}">'
            f'<img src="assets/img/{name}.jpg" srcset="assets/img/{name}-sm.jpg 800w, assets/img/{name}.jpg 1600w" sizes="{sizes}" '
            f'width="1600" height="1200" alt="{e(alt)}" {lz} decoding="async"></picture>')


def head(file, title, desc):
    full = f"{title} · {FULL}" if file != "index.html" else f"{FULL} · Children have a voice in Kenya"
    base = DOMAIN.rstrip("/") + "/" if DOMAIN else ""
    ld = {"@context": "https://schema.org", "@type": "NGO", "name": FULL, "slogan": TAGLINE,
          "description": "A Kenyan community-based organisation helping children understand governance, know their rights and take part in decisions that affect them.",
          "address": {"@type": "PostalAddress", "addressCountry": "KE"}, "logo": base + "assets/img/logo.jpg"}
    if DOMAIN: ld["url"] = DOMAIN
    if WHATSAPP: ld["telephone"] = "+" + WHATSAPP
    if EMAIL: ld["email"] = EMAIL
    if LOCATION: ld["address"]["addressLocality"] = LOCATION
    cfg = {"whatsapp": WHATSAPP, "hello": HELLO}
    nav = "".join(f'<a href="{f}"{" aria-current=page" if f == file else ""}>{e(t)}</a>' for f, t in PAGES)
    mnav = "".join(f'<a class="l" href="{f}">{e(t)}</a>' for f, t in PAGES)
    robots = "" if PUBLIC else '<meta name="robots" content="noindex, nofollow">\n'
    return f"""<!doctype html>
<html lang="en-KE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
{robots}<meta name="theme-color" content="#0d1a4a">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{base}assets/img/og.jpg">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/logo-64.png" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Poppins:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
<script type="application/ld+json">{json.dumps(ld)}</script>
<script>window.IM4US={json.dumps(cfg)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="index.html" aria-label="{FULL} home"><img src="assets/img/logo-192.png" alt="" width="46" height="46"><span><b>INCLUDE ME 4US</b><small>CBO · KENYA</small></span></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
  <a class="btn btn-gold" href="get-involved.html">Get involved</a>
  <button class="menu-btn" aria-expanded="false" aria-controls="mnav">Menu</button>
</div></header>
<nav class="mnav" id="mnav" aria-label="Mobile">{mnav}<a class="btn btn-gold" href="get-involved.html">Get involved</a></nav>
<main id="main">
"""


def foot():
    soc = [(u, n) for u, n in ((FACEBOOK, "Facebook"), (INSTAGRAM, "Instagram"), (TIKTOK, "TikTok"), (X, "X")) if u]
    soc_html = "".join(f'<li><a href="{e(u)}" rel="noopener" target="_blank">{n}</a></li>' for u, n in soc) or '<li><span class="tba">Social links to be added</span></li>'
    links = "".join(f'<li><a href="{f}">{e(t)}</a></li>' for f, t in PAGES)
    reg = f"Registered CBO No. {e(REG_NO)}" if REG_NO else "Community-based organisation, Kenya"
    contact = []
    if PHONE: contact.append(f'<li><a href="tel:+{e(WHATSAPP or PHONE)}">{e(PHONE)}</a></li>')
    if EMAIL: contact.append(f'<li><a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a></li>')
    if LOCATION: contact.append(f"<li>{e(LOCATION)}</li>")
    contact.append(f'<li><a data-wa="{e(HELLO)}" href="contact.html">WhatsApp us</a></li>')
    return f"""</main>
<footer><div class="wrap">
  <div class="fgrid">
    <div>
      <a class="brand" href="index.html"><img src="assets/img/logo-192.png" alt="" width="46" height="46" loading="lazy"><span><b>INCLUDE ME 4US</b><small>CBO · KENYA</small></span></a>
      <p style="margin-top:16px;max-width:42ch">{e(TAGLINE)}</p>
      <p style="font-size:.9rem">Child helpline in Kenya: call <a href="tel:116"><b>116</b></a> (free, any time).</p>
    </div>
    <div><h4>Pages</h4><ul>{links}<li><a href="about.html#safeguarding">Safeguarding</a></li></ul></div>
    <div><h4>Reach us</h4><ul>{''.join(contact)}</ul><h4 style="margin-top:20px">Follow</h4><ul>{soc_html}</ul></div>
  </div>
  <div class="legal"><span>© {YEAR} {FULL}. {reg}.</span><span>Powered by <a href="https://ivulatechnologies.com" rel="noopener" target="_blank">Ivula Technologies</a></span></div>
</div></footer>
<a class="wa-float" data-wa="{e(HELLO)}" href="contact.html" aria-label="Chat with us on WhatsApp">{WA_SVG}</a>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""


LAW = """<div class="law">
  <figure class="reveal"><blockquote>“All sovereign power belongs to the people of Kenya…”</blockquote><figcaption><b>Article 1(1)</b>, Constitution of Kenya, 2010</figcaption></figure>
  <figure class="reveal"><blockquote>“child” means an individual who has not attained the age of eighteen years</blockquote><figcaption><b>Article 260</b>, Constitution of Kenya, 2010</figcaption></figure>
  <figure class="reveal"><blockquote>“A child’s best interests are of paramount importance in every matter concerning the child.”</blockquote><figcaption><b>Article 53(2)</b>, Constitution of Kenya, 2010</figcaption></figure>
</div>"""

VALUES = [("Quality Education", "Every child learns how their country works, in words they understand."),
          ("Protection &amp; Care", "Children are safe with us first. Their wellbeing comes before any activity."),
          ("Nothing Without Us", "Decisions about children should be made with children, not only for them."),
          ("Leadership &amp; Integrity", "We grow honest young leaders who serve others."),
          ("A Better Tomorrow", "Children who are heard today build a fairer Kenya tomorrow.")]


def values_band():
    cells = "".join(f"<div><b>{t}</b><span>{d}</span></div>" for t, d in VALUES)
    return f"""<section class="values"><div class="wrap">
  <span class="eyebrow gold">What we stand for</span>
  <h2>Five values, one promise</h2>
  <div class="vrow">{cells}</div>
</div></section>"""


def cta(title="Stand with Kenya’s children", text="Volunteer your time, give what you can, or bring us into your school or community. Every bit helps a child be heard."):
    return f"""<section><div class="wrap"><div class="cta reveal">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="btns" style="margin:0"><a class="btn btn-gold" href="get-involved.html">Get involved</a>{wa("WhatsApp us", HELLO + "I would like to support INCLUDE ME 4US.", "btn btn-line light")}</div>
</div></div></section>"""


# ------------------------------------------------------------------ pages
def page_home():
    f = "index.html"
    return head(f, "Home", "INCLUDE ME 4US CBO helps Kenyan children understand governance, know their rights and take part in the decisions that shape their future.") + f"""
<section class="hero" style="padding:0">
  {pic("children-circle", "Children sitting together on the floor at an INCLUDE ME 4US gathering", eager=True, sizes="100vw")}
  <div class="wrap">
    <p class="tag">Community-based organisation · Kenya</p>
    <h1>Children are people too. <em>Include them.</em></h1>
    <p>Kenya’s Constitution says power belongs to the people. Children are part of those people. INCLUDE ME 4US helps children understand how their country is governed, know their rights, and have a say in the decisions that shape their lives.</p>
    <div class="btns"><a class="btn btn-gold" href="get-involved.html">Get involved</a><a class="btn btn-line light" href="what-we-do.html">What we do</a></div>
  </div>
</section>
<div class="sunline"></div>

<section><div class="wrap">
  <span class="eyebrow">Why we exist</span>
  <h2>The Constitution already counts children</h2>
  <p class="lead">Adults make most of the decisions about schools, playgrounds, health and safety. The people those decisions touch the most are rarely asked. We think that should change, and Kenyan law is on our side.</p>
  {LAW}
  <p class="chain reveal">Power belongs to the people. Every person under 18 is a child of Kenya. So children are part of “the people”, and every decision about them must put their best interests first. The best way to know a child’s interests is to ask the child.</p>
</div></section>

<section class="alt"><div class="wrap voice">
  <div class="clip reveal"><video data-src="assets/media/child-speaks.mp4" poster="assets/media/child-speaks.jpg" muted loop playsinline preload="none" aria-label="A young girl standing up to speak in front of other children"></video></div>
  <div class="reveal">
    <span class="eyebrow">A voice of her own</span>
    <h2>When children speak, adults learn</h2>
    <p class="lead">Standing up in front of others takes courage. In our sessions every child gets a turn: to say what they think, ask questions and be listened to with respect.</p>
    <p>That is how leaders are made. Not someday, but now, one small voice at a time.</p>
    <div class="btns"><a class="btn btn-navy" href="what-we-do.html">See how we work</a></div>
  </div>
</div></section>

<section><div class="wrap">
  <span class="eyebrow">What we do</span>
  <h2>Learning, speaking up, and being safe</h2>
  <ol class="steps">
    <li class="reveal"><h3>Learn how Kenya is governed</h3><p>The Constitution, national and county government, and how laws are made, told in simple, child-friendly language.</p></li>
    <li class="reveal"><h3>Know your rights</h3><p>Children learn the rights the Constitution gives them, and where to go when those rights are not respected.</p></li>
    <li class="reveal"><h3>Speak up and be heard</h3><p>Safe forums where children share their views, which we carry to parents, schools and leaders.</p></li>
    <li class="reveal"><h3>Grow as leaders</h3><p>Mentorship in honesty, teamwork and service, so children lead well in class, at home and in their community.</p></li>
  </ol>
  <div class="btns"><a class="btn btn-line" href="what-we-do.html">More about our work</a></div>
</div></section>

<section class="alt"><div class="wrap split">
  <div class="photo reveal">{pic("children-cheer", "Smiling children waving and making peace signs at the camera")}</div>
  <div class="reveal">
    <span class="eyebrow">Our community</span>
    <h2>It starts in our own neighbourhood</h2>
    <p class="lead">INCLUDE ME 4US is a community-based organisation. We begin with the children around us, in homes, churches and schools, and grow from there.</p>
    <p>We are just getting started, and we would love you to be part of it: as a volunteer, a donor, a partner school, or a parent who wants their child to grow up confident and informed.</p>
    <div class="btns"><a class="btn btn-gold" href="get-involved.html">Join us</a><a class="btn btn-line" href="about.html">Our story</a></div>
  </div>
</div></section>
""" + values_band() + cta() + foot()


def page_about():
    f = "about.html"
    return head(f, "About us", "Who we are, why we started, our values and how we keep children safe.") + f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow gold">About us</span>
  <h1>Nothing about children, without children</h1>
  <p>{e(TAGLINE)}</p>
</div></section>

<section><div class="wrap split">
  <div class="reveal">
    <span class="eyebrow">Who we are</span>
    <h2>A community organisation for Kenya’s children</h2>
    <p class="lead">INCLUDE ME 4US CBO is a community-based organisation in Kenya. We believe children are not only the leaders of tomorrow. They are citizens today.</p>
    <p>Children make up a large share of Kenya’s people, yet decisions about their schools, safety and future are usually made without asking them. We want every child to understand how their country is run, to know their rights, and to have the confidence to speak up, so that the people in charge hear them.</p>
    <p>The name says it all. <b>INCLUDE ME</b>: every child deserves a seat at the table. <b>4US</b>: for all of us, because a country that listens to its children is better for everyone.</p>
  </div>
  <div class="reveal" style="text-align:center"><img src="assets/img/logo.webp" alt="INCLUDE ME 4US CBO logo: children with a book, the sun and a government building, with the words Empowering Children to Understand Governance, Exercise Their Rights and Shape Their Future" width="900" height="900" loading="lazy" style="max-width:440px;margin:0 auto;border-radius:50%;background:#fff;box-shadow:0 20px 50px -24px rgba(13,26,74,.45)"></div>
</div></section>

<section class="alt"><div class="wrap">
  <span class="eyebrow">Our mission</span>
  <h2>Empowering children to understand governance, exercise their rights and shape their future</h2>
  <div class="split" style="align-items:start;margin-top:26px">
    <div class="reveal"><h3>Our vision</h3><p>A Kenya where every child knows their rights, understands how they are governed, and is heard in the decisions that affect them.</p></div>
    <div class="reveal"><h3>Our mission</h3><p>To teach children about governance and their rights in a way they understand, to create safe spaces where they can speak, and to work with families, schools and leaders so children’s views count.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <span class="eyebrow">The law behind us</span>
  <h2>Grounded in the Constitution of Kenya</h2>
  <p class="lead">Our work rests on the Constitution of Kenya, 2010, and on the UN Convention on the Rights of the Child, which Kenya has ratified.</p>
  <ol class="steps">
    <li class="reveal"><h3>Article 1(1)</h3><p>“All sovereign power belongs to the people of Kenya and shall be exercised only in accordance with this Constitution.”</p></li>
    <li class="reveal"><h3>Article 10(2)(a)</h3><p>Lists “democracy and participation of the people” among the national values that bind everyone who makes or applies public policy.</p></li>
    <li class="reveal"><h3>Article 53(1)</h3><p>Every child has the right to a name and nationality, free and compulsory basic education, basic nutrition, shelter and health care, protection from abuse, neglect and all forms of violence, and parental care and protection.</p></li>
    <li class="reveal"><h3>Article 53(2)</h3><p>“A child’s best interests are of paramount importance in every matter concerning the child.” This is the article on our logo.</p></li>
    <li class="reveal"><h3>Article 260</h3><p>Defines a child as “an individual who has not attained the age of eighteen years”.</p></li>
    <li class="reveal"><h3>UN Convention on the Rights of the Child, Article 12</h3><p>A child who can form their own views has the right to express them freely in all matters affecting them, with their views given due weight according to age and maturity.</p></li>
  </ol>
</div></section>
""" + values_band() + f"""
<section id="safeguarding"><div class="wrap split" style="align-items:start">
  <div class="reveal">
    <span class="eyebrow">Safeguarding</span>
    <h2>Children are safe with us first</h2>
    <p class="lead">Protection &amp; Care is one of our values, and it comes before every activity.</p>
  </div>
  <div class="safe reveal">
    <h3>Our promise</h3>
    <ul>
      <li>We never publish a child’s name, school or home location.</li>
      <li>We only share photos and videos of children with their parent’s or guardian’s consent, and we remove any image on request.</li>
      <li>Children are never left alone with one adult; sessions happen in open, supervised spaces.</li>
      <li>Volunteers who work with children are vetted and agree to our code of conduct.</li>
      <li>Any concern is taken seriously and reported to the right authorities.</li>
    </ul>
    <p><b>Worried about a child?</b> Call Childline Kenya on <a href="tel:116"><b>116</b></a>, free, any time. In an emergency call <a href="tel:999">999</a> or <a href="tel:112">112</a>.</p>
  </div>
</div></section>
""" + cta() + foot()


def page_work():
    f = "what-we-do.html"
    items = [
        ("Children’s governance clubs", "Regular, fun sessions where children learn how Kenya is governed: the Constitution, the three arms of government, counties and how a law is made. We use stories, games, role play and mock elections.",
         ["Ages grouped so lessons fit each child", "In schools, churches and community halls", "Simple, child-friendly materials"]),
        ("Know your rights", "Children learn the rights in Article 53 and the rest of the Bill of Rights: what they mean in daily life, and who to talk to when something is wrong.",
         ["Right to education, health care and protection", "Where to get help, including the 116 helpline", "Respecting the rights of others too"]),
        ("Children’s voice forums", "Safe spaces where children share their views on issues that affect them, such as school, safety, play spaces and their environment. We write up what they say and share it with parents, schools and local leaders.",
         ["Every child gets a turn to speak", "Views shared in children’s own words, never their names", "Encouraging leaders to listen and respond"]),
        ("Leadership &amp; integrity mentoring", "We mentor children to lead with honesty and to serve others: speaking in public, working in teams and standing up for what is right.",
         ["Public speaking and confidence", "Teamwork and service projects", "Role models from the community"]),
        ("Working with parents and teachers", "Children are heard best when the adults around them know how to listen. We run sessions for parents, guardians and teachers on child participation and children’s rights.",
         ["Short sessions for parents and guardians", "Support for school clubs and teachers", "Partnerships with local organisations"]),
        ("Protection &amp; care", "We look out for children’s wellbeing and link families to the right help when a child is at risk.",
         ["Referrals to child protection services", "Safe, supervised activities", "Respect for every child’s dignity"]),
    ]
    body = "".join(f"""<div class="way reveal"><span class="k">0{i}</span><h3>{t}</h3><p>{d}</p><ul>{''.join(f'<li>{x}</li>' for x in li)}</ul></div>"""
                   for i, (t, d, li) in enumerate(items, 1))
    return head(f, "What we do", "Governance clubs, know-your-rights lessons, children’s voice forums, leadership mentoring and support for parents and teachers.") + f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow gold">What we do</span>
  <h1>Helping children learn, speak up and lead</h1>
  <p>Our programmes are built around one idea: when children understand how decisions are made, they can take part in them.</p>
</div></section>

<section><div class="wrap">
  <div class="ways">{body}</div>
</div></section>

<section class="alt"><div class="wrap voice">
  <div class="reveal">
    <span class="eyebrow">How a session feels</span>
    <h2>Sitting together, learning together</h2>
    <p class="lead">Our sessions are relaxed and friendly. Children sit together, ask questions, play learning games and take turns to speak.</p>
    <p>No question is too small. Every answer is respected.</p>
    <div class="btns">{wa("Invite us to your school or church", HELLO + "I would like to invite INCLUDE ME 4US to run a session at our school/church.", "btn btn-wa")}</div>
  </div>
  <div class="clip reveal" style="aspect-ratio:auto;border-radius:var(--r)">{pic("children-circle", "Children sitting together on the floor during a session")}</div>
</div></section>
""" + cta() + foot()


def page_involved():
    f = "get-involved.html"
    give = f"""<div class="give"><dl>
      <dt>M-Pesa Paybill</dt><dd>{tba(MPESA_PAYBILL)}{f" · Account: {e(MPESA_ACCOUNT)}" if MPESA_ACCOUNT else ""}</dd>
      <dt>M-Pesa Till</dt><dd>{tba(MPESA_TILL)}</dd>
      <dt>Bank</dt><dd>{tba(BANK)}</dd>
    </dl></div>"""
    return head(f, "Get involved", "Volunteer, donate, partner or enrol your child with INCLUDE ME 4US CBO.") + f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow gold">Get involved</span>
  <h1>Help a child be heard</h1>
  <p>We are a young community organisation and every helping hand counts. Pick the way that suits you and send us a message on WhatsApp.</p>
</div></section>

<section><div class="wrap">
  <div class="ways">
    <div class="way reveal" id="volunteer"><span class="k">Give your time</span><h3>Volunteer</h3>
      <p>Teachers, lawyers, students, youth leaders, artists and parents: if you can share what you know with children, we would love to hear from you.</p>
      <ul><li>Help run governance clubs and forums</li><li>Mentor young leaders</li><li>Help with photos, design or social media</li><li>All volunteers working with children are vetted</li></ul>
      {wa("Volunteer with us", HELLO + "I would like to volunteer. My skills are: ")}</div>
    <div class="way reveal" id="donate"><span class="k">Give what you can</span><h3>Donate</h3>
      <p>Your gift pays for learning materials, snacks for sessions, transport and venues. You can also give items.</p>
      {give}
      <ul><li>Books, stationery and children’s Constitution copies</li><li>Snacks and drinks for sessions</li><li>Chairs, mats or a projector</li></ul>
      {wa("Talk to us about giving", HELLO + "I would like to donate to INCLUDE ME 4US. ")}</div>
    <div class="way reveal" id="partner"><span class="k">Work with us</span><h3>Partner</h3>
      <p>Schools, churches, community groups, county offices and organisations that care about children: let’s reach more children together.</p>
      <ul><li>Host a governance club or forum</li><li>Invite children’s views into public participation</li><li>Support a programme or event</li></ul>
      {wa("Partner with us", HELLO + "I represent an organisation and would like to partner with INCLUDE ME 4US. ")}</div>
    <div class="way reveal" id="parents"><span class="k">For families</span><h3>Bring your child</h3>
      <p>Parents and guardians: if you want your child to grow up confident, informed and kind, bring them along. Sessions are free.</p>
      <ul><li>Fun, safe and supervised</li><li>We ask your consent before any photo</li><li>You are welcome to sit in</li></ul>
      {wa("Ask about sessions", HELLO + "I am a parent/guardian and would like my child to join your sessions. ")}</div>
  </div>
  <p class="note">INCLUDE ME 4US is a community-based organisation in Kenya. We will publish how donations are used once our first programmes run.</p>
</div></section>

<section class="alt"><div class="wrap split rev">
  <div class="photo reveal">{pic("children-cheer", "Happy children waving at the camera")}</div>
  <div class="reveal">
    <span class="eyebrow">Spread the word</span>
    <h2>No money? Share this page.</h2>
    <p class="lead">Tell a teacher, a pastor, a parent or a leader about INCLUDE ME 4US. One conversation can open the door for many children.</p>
    <div class="btns"><a class="btn btn-wa" href="#" data-share>{WA_SVG}Share on WhatsApp</a></div>
  </div>
</div></section>
<script>document.querySelectorAll("[data-share]").forEach(function(a){{a.href="https://wa.me/?text="+encodeURIComponent("INCLUDE ME 4US helps Kenyan children understand governance, know their rights and be heard. Have a look: "+location.origin+location.pathname.replace(/[^/]*$/,""));a.target="_blank";a.rel="noopener";}});</script>
""" + foot()


def page_contact():
    f = "contact.html"
    return head(f, "Contact", "Talk to INCLUDE ME 4US CBO on WhatsApp, phone or email.") + f"""
<section class="page-hero"><div class="wrap">
  <span class="eyebrow gold">Contact</span>
  <h1>Talk to us</h1>
  <p>The quickest way to reach us is WhatsApp. Fill in the form and it opens WhatsApp with your message ready to send.</p>
</div></section>

<section><div class="wrap split" style="align-items:start">
  <form class="form reveal" id="wa-form">
    <label>I would like to…</label>
    <div class="chips">
      <button type="button" aria-pressed="false" data-topic="volunteer">Volunteer</button>
      <button type="button" aria-pressed="false" data-topic="donate">Donate</button>
      <button type="button" aria-pressed="false" data-topic="partner with you">Partner</button>
      <button type="button" aria-pressed="false" data-topic="bring my child to a session">Bring my child</button>
      <button type="button" aria-pressed="false" data-topic="invite you to our school or church">Invite you</button>
      <button type="button" aria-pressed="false" data-topic="ask a question">Ask a question</button>
    </div>
    <label for="name">Your name</label><input id="name" name="name" autocomplete="name">
    <label for="who">I am a…</label>
    <select id="who" name="who"><option value="">Choose one</option><option>Parent or guardian</option><option>Teacher or school</option><option>Church or community group</option><option>Organisation or company</option><option>Government or county office</option><option>Student or young person</option><option>Other</option></select>
    <label for="place">Where are you? (town or county)</label><input id="place" name="place">
    <label for="msg">Message</label><textarea id="msg" name="msg"></textarea>
    <div class="btns"><button class="btn btn-wa" type="submit">{WA_SVG}Send on WhatsApp</button></div>
    <p class="note">Please do not share a child’s full name or personal details here.</p>
  </form>
  <div class="reveal">
    <ul class="facts">
      <li><b>WhatsApp</b>{f'<a data-wa="{e(HELLO)}" href="#">+{e(WHATSAPP)}</a>' if WHATSAPP else tba("")}</li>
      <li><b>Phone</b>{f'<a href="tel:+{e(WHATSAPP or PHONE)}">{e(PHONE)}</a>' if PHONE else tba("")}</li>
      <li><b>Email</b>{f'<a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>' if EMAIL else tba("")}</li>
      <li><b>Where we are</b>{(f'<a href="{e(MAP_LINK)}" target="_blank" rel="noopener">{e(LOCATION)}</a>' if MAP_LINK else e(LOCATION)) if LOCATION else tba("Kenya (exact location to be added)")}</li>
    </ul>
    <div class="safe" style="margin-top:26px"><h3>Worried about a child?</h3><p>Call Childline Kenya on <a href="tel:116"><b>116</b></a>, free, any time. In an emergency call <a href="tel:999">999</a> or <a href="tel:112">112</a>.</p></div>
  </div>
</div></section>
""" + foot()


def page_404():
    return head("404.html", "Page not found", "This page does not exist.") + """
<section class="page-hero"><div class="wrap"><span class="eyebrow gold">404</span><h1>We could not find that page</h1><p>It may have moved. Let’s get you back on track.</p>
<div class="btns"><a class="btn btn-gold" href="index.html">Go home</a><a class="btn btn-line light" href="contact.html">Contact us</a></div></div></section>
""" + foot()


def main():
    pages = {"index.html": page_home, "about.html": page_about, "what-we-do.html": page_work,
             "get-involved.html": page_involved, "contact.html": page_contact, "404.html": page_404}
    for name, fn in pages.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as fh:
            fh.write(fn())
    with open(os.path.join(ROOT, "robots.txt"), "w") as fh:
        fh.write("User-agent: *\n" + ("Allow: /\n" if PUBLIC else "Disallow: /\n"))
    print("Built", ", ".join(pages), "| PUBLIC =", PUBLIC)


if __name__ == "__main__":
    main()
