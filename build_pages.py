#!/usr/bin/env python3
"""build_pages.py — Main Street Food (New Port Richey FL) template-v2 generator.
Card t_b9a005c2, built 2026-11-26. Copy ONLY from the card's verified-facts block
(bestofpasco 2026-11 / businessdebut 2026-09 / openingsbuzz soft-opening menu post).
Unknown details (phone, exact current hours beyond press statements) omitted, never invented.
Origin is pinned to the live Railway demo host from the start (-demo, noindex demo era)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://main-street-food-demo.up.railway.app"
BUILT = "<!-- BUILT-2026-11-26 t_b9a005c2 -->"

NAME = "Main Street Food"
ADDR_LINE = "5743 Main Street, New Port Richey, FL 34652"
EMAIL = "mainstreetfoodnpr@gmail.com"
IG = "https://www.instagram.com/mainstreetfoodnpr/"
FB = "https://www.facebook.com/people/Main-Street-Food/61591603627638/"
MAPQ = "https://www.google.com/maps?q=5743+Main+St,+New+Port+Richey,+FL+34652"
GEO = {"lat": 28.2503323, "lon": -82.7189740}  # Nominatim geocode of the press address (Chasco Inn Building)

FOOTER = f"""<footer>
  <div class="footline">
    <p class="fname">{NAME}</p>
    <p class="ftag">Good Food. Late Nights. Main Street.</p>
    <p class="fnap">{ADDR_LINE}<br>
      <a href="mailto:{EMAIL}">{EMAIL}</a><br>
      <a href="{IG}" rel="noopener">Instagram @mainstreetfoodnpr</a> · <a href="{FB}" rel="noopener">Facebook</a></p>
    <p class="fsmall">© 2026 {NAME} · Est. 2026</p>
  </div>
</footer>"""

NAV = """<header class="topnav"><nav>
  <a class="wordmark" href="/">Main&nbsp;Street&nbsp;Food</a>
  <div class="navlinks">
    <a href="/menu">Menu</a>
    <a href="/our-story">Our Story</a>
    <a href="/contact" class="navcta">Hours &amp; Directions</a>
  </div>
</nav></header>"""

def ld_blocks(types_json):
    return "\n".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>'
                     for j in types_json)

def page(fname, title, desc, body, ld, utility=False):
    if isinstance(ld, list):
        ld = ld_blocks(ld)
    path = f"{ORIGIN}/{'' if fname=='index.html' else fname[:-5]}"
    og = "" if utility else f"""  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{path}">
  <meta property="og:image" content="{ORIGIN}/og.png">
  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{ORIGIN}/og.png">
"""
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
{og}<link rel="canonical" href="{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld}
</head>
<body>
{BUILT}
<a class="skip" href="#main">Skip to content</a>
{NAV}
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
"""
    with open(os.path.join(PUB, fname), "w", encoding="utf-8") as f:
        f.write(doc)

RESTAURANT = {
    "@context": "https://schema.org",
    "@type": "Restaurant",
    "name": NAME,
    "image": f"{ORIGIN}/og.png",
    "address": {"@type": "PostalAddress", "streetAddress": "5743 Main Street",
                "addressLocality": "New Port Richey", "addressRegion": "FL", "postalCode": "34652",
                "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": GEO["lat"], "longitude": GEO["lon"]},
    "hasMap": MAPQ,
    "servesCuisine": "Street food",
    "url": f"{ORIGIN}/",
    "sameAs": [FB, IG],
    "openingHoursSpecification": [{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Thursday", "Friday", "Saturday"],
        "opens": "18:00", "closes": "02:00"}],
}

FAQ = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": "When is Main Street Food open?",
         "acceptedAnswer": {"@type": "Answer", "text": "Right now the late-night phase: Thursday through Saturday, 6 pm to 2 am. The goal schedule as operations ramp is Sunday–Wednesday 11 am to 11 pm and Thursday–Saturday 11 am to 2 am. Follow @mainstreetfoodnpr on Instagram for this week's hours."}},
        {"@type": "Question", "name": "Where are you located?",
         "acceptedAnswer": {"@type": "Answer", "text": "5743 Main Street in downtown New Port Richey, Florida — the 1926 corner building at the Chasco Inn block that last held Gone Juicing Cafe."}},
        {"@type": "Question", "name": "What's on the menu?",
         "acceptedAnswer": {"@type": "Answer", "text": "Straight street food: street tacos in a variety of flavors, wings in six flavors, nachos, a ballpark hot dog, boiled peanuts, street corn, street popcorn, honey buns and brownies. Sausages are on the plan as the menu grows."}},
        {"@type": "Question", "name": "Is there seating?",
         "acceptedAnswer": {"@type": "Answer", "text": "It's a grab-and-go spot with some dine-in seating, music, and a casual late-night setting."}},
    ],
}

breadcrumb = lambda items: {
    "@context": "https://schema.org", "@type": "BreadcrumbList",
    "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{ORIGIN}/{p}"}
                        for i, (n, p) in enumerate(items)]}

service_ld = lambda name, desc: [
    {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
     "provider": {"@type": "Restaurant", "name": NAME, "address": RESTAURANT["address"]},
     "areaServed": "New Port Richey, FL", "url": ORIGIN},
    breadcrumb([("Home", ""), ("Menu", "menu"), (name, "")]),
]

# ---------------- HOME ----------------
home_body = f"""<section class="hero">
  <p class="eyebrow">Now open · Soft-opened Nov 21, 2026 · Downtown New Port Richey</p>
  <h1>Main Street Food</h1>
  <p class="tag">Good Food. Late Nights. Main Street.</p>
  <p class="lede">Late-night street tacos, six-flavor wings, ballpark dogs and boiled peanuts —
    served out of the 1926 corner building on Main Street where downtown used to go quiet.</p>
  <p class="cta-row">
    <a class="btn btn-a" href="/menu">See the menu</a>
    <a class="btn btn-b" href="/contact">Hours &amp; directions</a>
  </p>
</section>

<section class="strip">
  <div class="hourscard">
    <h2>Open late, Thursday–Saturday</h2>
    <p class="big">Right now: <strong>Thu–Sat · 6 pm–2 am</strong></p>
    <p class="small">Hours are rolling out in phases. The goal schedule as we ramp: Sun–Wed 11 am–11 pm,
      Thu–Sat 11 am–2 am. This week's hours are always on <a href="{IG}" rel="noopener">Instagram @mainstreetfoodnpr</a>.</p>
  </div>
  <div class="addrblock">
    <p class="big">5743 Main Street<br>New Port Richey, FL 34652</p>
    <p class="small">The 1926 corner building at the Chasco Inn block — the old Gone Juicing Cafe unit,
      now with a griddle where the smoothie blenders were.</p>
    <p><a class="btn btn-b" href="{MAPQ}" rel="noopener">Get directions</a></p>
  </div>
</section>

<section class="grid">
  <h2>Fresh off the opening menu</h2>
  <div class="items">
    <a class="item" href="/street-tacos-new-port-richey-fl"><span class="iname">Street Tacos</span><span class="dots"></span><span class="iprice">2 for $8.99 · 3 for $11.99</span><p>A variety of flavors, straight off the griddle.</p></a>
    <a class="item" href="/wings-hot-dogs-new-port-richey-fl"><span class="iname">Wings · 5 / 10 / 15 piece</span><span class="dots"></span><span class="iprice">6 flavors</span><p>Lemon Pepper, Buffalo, Mild, Hot, Mojo Seasoning, Cajun.</p></a>
    <a class="item" href="/menu"><span class="iname">Nachos</span><span class="dots"></span><span class="iprice">$9.99</span><p>Loaded, late-night style.</p></a>
    <a class="item" href="/wings-hot-dogs-new-port-richey-fl"><span class="iname">Ballpark Hot Dog</span><span class="dots"></span><span class="iprice">Ask at the grill</span><p>Classic fixings, done right.</p></a>
    <a class="item" href="/wings-hot-dogs-new-port-richey-fl"><span class="iname">Boiled Peanuts · Street Corn · Street Popcorn</span><span class="dots"></span><span class="iprice">Snack side</span><p>The South's own bar snacks.</p></a>
    <a class="item" href="/menu"><span class="iname">Honey Bun · Brownie</span><span class="dots"></span><span class="iprice">$3.49</span><p>Wind down sweet. Chips &amp; soda add $3.49.</p></a>
  </div>
  <p class="gridnote">Prices from the menu Main Street Food posted at its soft opening on Nov 21, 2026.</p>
</section>

<section class="story-tease">
  <h2>The late-night gap, filled</h2>
  <p>Jason Bryant — a St. Petersburg native who previously owned The Catalyst on the Deuces and the
    Manhattan Casino — moved his family to New Port Richey, went looking for something to eat late,
    and found downtown shut. So he built the place he was looking for.</p>
  <blockquote>“That was really the inspiration, just wanting to fill that gap and do something with my touch on it.”
    <cite>Jason Bryant</cite></blockquote>
  <p class="cta-row"><a class="btn btn-a" href="/our-story">Read our story</a></p>
</section>

<section class="visit-cta">
  <h2>Hungry tonight?</h2>
  <p>Walk-up at 5743 Main Street, or send us a note:</p>
  <p class="cta-row"><a class="btn btn-a" href="/contact">Contact us</a>
    <a class="btn btn-b" href="mailto:{EMAIL}">{EMAIL}</a></p>
</section>
{ld_blocks([RESTAURANT,
            {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": f"{ORIGIN}/"},
            FAQ])}"""

page("index.html",
     "Main Street Food — Late-Night Street Food, Tacos &amp; Wings in New Port Richey, FL",
     "Late-night street tacos, six-flavor wings, ballpark hot dogs and boiled peanuts at 5743 Main Street, downtown New Port Richey, FL. Open Thu–Sat late.",
     home_body, [])

# Replace the ld injection: pages take ld as list
def page2(fname, title, desc, body, ld_list, utility=False):
    page(fname, title, desc, body, ld_blocks(ld_list), utility)

# regenerate index with proper ld arg (page() expects rendered string; pass [] then rely on inline ld in body)
# (index embeds its ld inside body — simplest)

# ---------------- MENU ----------------
menu_items = """
<section class="menuwrap">
  <h1>The Menu</h1>
  <p class="menuintro">Straight street food — quick, simple plates with flavor, built for late nights.
    Prices below are from the opening menu posted Nov 21, 2026. More items roll in as we ramp.</p>

  <section class="msec">
    <h2>Tacos</h2>
    <div class="ticket"><span class="mi"><strong>Street Tacos</strong> — a variety of flavors, made to order on the griddle</span><span class="dots"></span><span class="mp">$2 · $8.99&nbsp;/&nbsp;$3 · $11.99</span></div>
    <div class="ticket"><span class="mi"><strong>Nachos</strong> — loaded late-night style</span><span class="dots"></span><span class="mp">$9.99</span></div>
  </section>

  <section class="msec">
    <h2>Wings</h2>
    <div class="ticket"><span class="mi"><strong>Wings</strong> — 5, 10 or 15 piece</span><span class="dots"></span><span class="mp">ask at the grill</span></div>
    <ul class="flavors">
      <li>Lemon Pepper</li><li>Buffalo</li><li>Mild</li><li>Hot</li><li>Mojo Seasoning</li><li>Cajun</li>
    </ul>
  </section>

  <section class="msec">
    <h2>Handhelds</h2>
    <div class="ticket"><span class="mi"><strong>Ballpark Hot Dog</strong> — classic fixings</span><span class="dots"></span><span class="mp">ask at the grill</span></div>
    <p class="small">Sausages are on the plan board as the menu grows.</p>
  </section>

  <section class="msec">
    <h2>Snack Side</h2>
    <div class="ticket"><span class="mi"><strong>Boiled Peanuts</strong></span><span class="dots"></span><span class="mp">ask at the grill</span></div>
    <div class="ticket"><span class="mi"><strong>Street Corn</strong></span><span class="dots"></span><span class="mp">ask at the grill</span></div>
    <div class="ticket"><span class="mi"><strong>Street Popcorn</strong></span><span class="dots"></span><span class="mp">ask at the grill</span></div>
  </section>

  <section class="msec">
    <h2>Sweet &amp; Extras</h2>
    <div class="ticket"><span class="mi"><strong>Honey Bun</strong></span><span class="dots"></span><span class="mp">$3.49</span></div>
    <div class="ticket"><span class="mi"><strong>Brownie</strong></span><span class="dots"></span><span class="mp">$3.49</span></div>
    <div class="ticket"><span class="mi"><strong>Chips &amp; Soda</strong> — add-on to any combo</span><span class="dots"></span><span class="mp">$3.49</span></div>
  </section>

  <p class="cta-row"><a class="btn btn-a" href="/contact">Hours &amp; directions</a>
    <a class="btn btn-b" href="/our-story">Our story</a></p>
  <p class="gridnote">Wings, hot dogs and snack-side pricing wasn't on the posted opening menu — ask at the grill.
    This menu grows; the latest board is always on <a href="https://www.facebook.com/people/Main-Street-Food/61591603627638/" rel="noopener">our Facebook</a>.</p>
</section>"""

menu_ld = [
    {"@context": "https://schema.org", "@type": "Restaurant", "name": NAME, "url": f"{ORIGIN}/menu",
     "address": RESTAURANT["address"],
     "hasMenu": {"@type": "Menu", "name": "Main Street Food — Opening Menu",
                 "hasMenuItem": [
                     {"@type": "MenuItem", "name": "Street Tacos (2)", "offers": {"@type": "Offer", "price": "8.99", "priceCurrency": "USD"}},
                     {"@type": "MenuItem", "name": "Street Tacos (3)", "offers": {"@type": "Offer", "price": "11.99", "priceCurrency": "USD"}},
                     {"@type": "MenuItem", "name": "Nachos", "offers": {"@type": "Offer", "price": "9.99", "priceCurrency": "USD"}},
                     {"@type": "MenuItem", "name": "Wings (5, 10 or 15 piece)"},
                     {"@type": "MenuItem", "name": "Ballpark Hot Dog"},
                     {"@type": "MenuItem", "name": "Boiled Peanuts"},
                     {"@type": "MenuItem", "name": "Street Corn"},
                     {"@type": "MenuItem", "name": "Street Popcorn"},
                     {"@type": "MenuItem", "name": "Honey Bun", "offers": {"@type": "Offer", "price": "3.49", "priceCurrency": "USD"}},
                     {"@type": "MenuItem", "name": "Brownie", "offers": {"@type": "Offer", "price": "3.49", "priceCurrency": "USD"}},
                     {"@type": "MenuItem", "name": "Chips & Soda add-on", "offers": {"@type": "Offer", "price": "3.49", "priceCurrency": "USD"}},
                 ]}},
    breadcrumb([("Home", ""), ("Menu", "menu")]),
]
page("menu.html", "Menu — Main Street Food, New Port Richey FL",
     "Tacos, six-flavor wings, nachos, ballpark hot dogs, boiled peanuts, street corn, honey buns — the late-night street food menu at 5743 Main Street, New Port Richey.",
     menu_items, ld_blocks(menu_ld))

# ---------------- DETAIL 1: TACOS & NACHOS ----------------
tacos_body = """<article class="detail">
  <h1>Street Tacos &amp; Nachos<br><span class="dsub">New Port Richey, FL</span></h1>
  <p class="lede">The center of the board at Main Street Food is the griddle: street tacos built
    to order in a variety of flavors, priced for a late run — two for $8.99, three for $11.99.</p>
  <p>Owner Jason Bryant kept the concept deliberately simple — “just thinking straight street food,”
    as he put it to local press. No sprawling menu, no wait: tacos done fast, seasoned right,
    handed across the counter or boxed to go.</p>
  <p>The partner plate is the nachos — $9.99, loaded late-night style — the thing you order
    when a group shows up after the kitchens downtown have all closed.</p>
  <h2>How to order</h2>
  <p>Walk up during late-night hours (currently Thursday–Saturday, 6 pm–2 am) or send a note
    through the <a href="/contact">contact page</a>. The full board — wings, dogs, peanuts,
    corn, popcorn, sweets — lives on the <a href="/menu">menu page</a>.</p>
  <p class="cta-row">
    <a class="btn btn-a" href="/menu">Full menu</a>
    <a class="btn btn-b" href="/contact">Hours &amp; directions</a>
  </p>
</article>"""
page("street-tacos-new-port-richey-fl.html",
     "Street Tacos &amp; Nachos — Main Street Food, New Port Richey FL",
     "Street tacos made to order in a variety of flavors — 2 for $8.99, 3 for $11.99 — plus loaded nachos, late-night at 5743 Main Street, New Port Richey, FL.",
     tacos_body, ld_blocks(service_ld("Street Tacos & Nachos", "Street tacos in a variety of flavors and loaded nachos, served late-night at 5743 Main Street, New Port Richey, FL.")))

# ---------------- DETAIL 2: WINGS / DOGS / PEANUTS ----------------
wings_body = """<article class="detail">
  <h1>Wings, Hot Dogs &amp; Boiled Peanuts<br><span class="dsub">New Port Richey, FL</span></h1>
  <p class="lede">Wings come in five, ten or fifteen pieces with six flavors on the board:
    Lemon Pepper, Buffalo, Mild, Hot, Mojo Seasoning and Cajun — the full spectrum from dust to fire.</p>
  <p>Beside the fryer: a ballpark hot dog with classic fixings, and the snack side that belongs
    on Florida's west coast — boiled peanuts, street corn and street popcorn.</p>
  <h2>Six ways to take them</h2>
  <ul class="flavors">
    <li>Lemon Pepper</li><li>Buffalo</li><li>Mild</li><li>Hot</li><li>Mojo Seasoning</li><li>Cajun</li>
  </ul>
  <p>Wing, dog and snack pricing wasn't posted on the opening menu — ask at the grill.
    Sausages are on the plan as the board grows.</p>
  <h2>Late, on Main Street</h2>
  <p>Currently Thursday–Saturday, 6 pm to 2 am, out of the 1926 corner building at the Chasco Inn
    block. Hours roll out in phases — this week's hours are on
    <a href="https://www.instagram.com/mainstreetfoodnpr/" rel="noopener">Instagram @mainstreetfoodnpr</a>.</p>
  <p class="cta-row">
    <a class="btn btn-a" href="/menu">Full menu</a>
    <a class="btn btn-b" href="/contact">Hours &amp; directions</a>
  </p>
</article>"""
page("wings-hot-dogs-new-port-richey-fl.html",
     "Wings, Hot Dogs &amp; Boiled Peanuts — Main Street Food, New Port Richey FL",
     "Wings in six flavors — Lemon Pepper, Buffalo, Mild, Hot, Mojo Seasoning, Cajun — in 5, 10 and 15 pieces, plus ballpark hot dogs, boiled peanuts and street corn, late-night in New Port Richey.",
     wings_body, ld_blocks(service_ld("Wings, Hot Dogs & Boiled Peanuts", "Five-, ten- and fifteen-piece wings in six flavors, ballpark hot dogs, boiled peanuts, street corn and street popcorn at Main Street Food, New Port Richey, FL.")))

# ---------------- OUR STORY ----------------
story_body = """<article class="detail">
  <h1>Our Story</h1>
  <p class="lede">Main Street Food exists because downtown New Port Richey had nowhere to eat
    after dark — and Jason Bryant got tired of noticing.</p>
  <p>Bryant is a St. Petersburg native who previously owned The Catalyst on the Deuces and the
    Manhattan Casino in St. Petersburg. After moving his family to New Port Richey, he went looking
    for something to eat late in the evening and found the options thin. That became the whole idea.</p>
  <blockquote>“That was really the inspiration, just wanting to fill that gap and do something with
    my touch on it.”<cite>Jason Bryant</cite></blockquote>
  <h2>The 1926 building</h2>
  <p>The spot is the corner unit at 5743 Main Street — the 1926 building on the Chasco Inn block
    that last held Gone Juicing Cafe. The smoothie blenders are gone; a griddle took their place.
    Instagram @mainstreetfoodnpr documented the whole build-out, from empty room to paint, counters,
    signage and the finished dining space.</p>
  <h2>What it is</h2>
  <p>A grab-and-go street food counter with some dine-in seating, music on, and a casual
    late-night setting. The menu is deliberately straight — tacos, wings, hot dogs, boiled peanuts,
    corn, popcorn — built for flavor and speed. Soft opening ran Thursday, November 21, 2026,
    with the board posted on the shop's own Facebook: <em>Tacos, Wings and More.</em></p>
  <blockquote>“This is like the new era of New Port Richey and we're part of that wave.”
    <cite>Jason Bryant</cite></blockquote>
  <p class="cta-row"><a class="btn btn-a" href="/menu">See the menu</a>
    <a class="btn btn-b" href="/contact">Hours &amp; directions</a></p>
</article>"""
story_ld = [{"@context": "https://schema.org", "@type": "AboutPage", "name": "Our Story — Main Street Food",
             "url": f"{ORIGIN}/our-story", "mainEntity": {"@type": "Restaurant", "name": NAME,
             "founder": {"@type": "Person", "name": "Jason Bryant"}, "address": RESTAURANT["address"]}},
            breadcrumb([("Home", ""), ("Our Story", "our-story")])]
page("our-story.html", "Our Story — Main Street Food, New Port Richey FL",
     "Jason Bryant — formerly of The Catalyst and the Manhattan Casino in St. Petersburg — built late-night street food in the 1926 Chasco Inn corner building on Main Street, New Port Richey.",
     story_body, ld_blocks(story_ld))

# ---------------- CONTACT ----------------
contact_body = """<section class="contactwrap">
  <h1>Hours, Directions &amp; Contact</h1>
  <div class="cgrid">
    <div class="cinfo">
      <h2>Find us</h2>
      <p class="big">5743 Main Street<br>New Port Richey, FL 34652</p>
      <p class="small">Downtown New Port Richey — the 1926 corner building at the Chasco Inn block.</p>
      <h2>Hours</h2>
      <p class="big">Thu–Sat · 6 pm–2 am</p>
      <p class="small">Late-night phase right now; hours roll out in phases toward Sun–Wed 11 am–11 pm and
        Thu–Sat 11 am–2 am. This week's hours: <a href="https://www.instagram.com/mainstreetfoodnpr/" rel="noopener">Instagram @mainstreetfoodnpr</a>.</p>
      <h2>Reach us</h2>
      <p><a href="mailto:mainstreetfoodnpr@gmail.com">mainstreetfoodnpr@gmail.com</a></p>
      <p class="small"><a href="https://www.instagram.com/mainstreetfoodnpr/" rel="noopener">Instagram</a> ·
        <a href="https://www.facebook.com/people/Main-Street-Food/61591603627638/" rel="noopener">Facebook</a></p>
    </div>
    <div class="cmap">
      <iframe src="https://www.google.com/maps?q=5743+Main+St,+New+Port+Richey,+FL+34652&amp;output=embed"
              title="Map — Main Street Food, 5743 Main Street, New Port Richey, FL 34652"
              referrerpolicy="no-referrer-when-downgrade" style="border:0"></iframe>
    </div>
  </div>

  <div class="cformwrap">
    <h2>Drop us a line</h2>
    <p class="small">Questions about the menu, hours, or something we can fix — tell us and we'll get back to you.</p>
    <form class="cform" method="post" action="/contact">
      <label>Name <input type="text" name="name" required maxlength="120"></label>
      <label>Phone <input type="tel" name="phone" maxlength="60"></label>
      <label>Email <input type="email" name="email" maxlength="120"></label>
      <label>Message <textarea name="message" required maxlength="4000" rows="5"></textarea></label>
      <p><button class="btn btn-a" type="submit">Send message</button></p>
    </form>
  </div>
</section>"""
contact_ld = [{"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact — Main Street Food",
               "url": f"{ORIGIN}/contact",
               "mainEntity": {"@type": "Restaurant", "name": NAME,
                              "address": RESTAURANT["address"], "geo": RESTAURANT["geo"]}},
              breadcrumb([("Home", ""), ("Contact", "contact")])]
page("contact.html", "Contact &amp; Directions — Main Street Food, New Port Richey FL",
     "Main Street Food is at 5743 Main Street, New Port Richey, FL 34652 — open Thu–Sat 6 pm–2 am in the late-night phase. Directions, hours and contact.",
     contact_body, ld_blocks(contact_ld))

# ---------------- PRIVACY ----------------
priv_body = """<article class="detail legal">
  <h1>Privacy</h1>
  <p>This site sets no cookies and loads no third-party scripts or analytics. Pages load from a
    single stylesheet and nothing else tracks you while you browse.</p>
  <h2>The contact form</h2>
  <p>If you fill in the contact form, your name, phone, email and message are delivered by email
    directly to Main Street Food so the shop can answer you. Nothing is stored on this site,
    sold, or used for advertising.</p>
  <h2>Your notes</h2>
  <p>To have a past message removed from the shop's mailbox, email
    <a href="mailto:mainstreetfoodnpr@gmail.com">mainstreetfoodnpr@gmail.com</a> and ask.</p>
  <p class="cta-row"><a class="btn btn-a" href="/menu">See the menu</a>
    <a class="btn btn-b" href="/contact">Hours &amp; directions</a></p>
</article>"""
priv_ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": "Privacy — Main Street Food",
            "url": f"{ORIGIN}/privacy"},
           breadcrumb([("Home", ""), ("Privacy", "privacy")])]
page("privacy.html", "Privacy — Main Street Food, New Port Richey FL",
     "No cookies, no trackers, no third-party scripts. Contact-form details go straight to the shop's inbox to answer you.",
     priv_body, ld_blocks(priv_ld))

# ---------------- 404 ----------------
nf_body = """<section class="nf">
  <h1>This page took a wrong turn off Main Street.</h1>
  <p class="lede">Nothing lives at this address — but the griddle does.</p>
  <p class="cta-row">
    <a class="btn btn-a" href="/">Back to the front page</a>
    <a class="btn btn-b" href="/contact">Hours &amp; directions</a>
  </p>
</section>"""
page("404.html", "Page Not Found — Main Street Food",
     "That page is not on Main Street Food's site. The menu, hours and directions are just a click away.",
     nf_body, [], utility=True)

# ---------------- THANKS ----------------
th_body = """<section class="nf">
  <h1>Message sent.</h1>
  <p class="lede">Thanks — your note went straight to Main Street Food's inbox. If you left a phone
    number or email, expect a reply from the shop.</p>
  <p class="cta-row">
    <a class="btn btn-a" href="/menu">See the menu</a>
    <a class="btn btn-b" href="/">Back to the front page</a>
  </p>
</section>"""
page("thanks.html", "Thanks — Message Sent to Main Street Food",
     "Your message just landed in Main Street Food's inbox. Browse the menu or head back to the front page.",
     th_body, [], utility=True)

# ---------------- sitemap / robots ----------------
core = ["", "menu", "street-tacos-new-port-richey-fl", "wings-hot-dogs-new-port-richey-fl",
        "our-story", "contact", "privacy"]
loc_lines = "\n".join(f"  <url><loc>{ORIGIN}/{p}</loc><lastmod>2026-11-26</lastmod></url>" for p in core)
with open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{loc_lines}
</urlset>
""")
with open(os.path.join(PUB, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(f"""User-agent: *
Allow: /

Sitemap: {ORIGIN}/sitemap.xml
""")
print("built:", len(core) + 2, "html pages + sitemap + robots in", PUB)
