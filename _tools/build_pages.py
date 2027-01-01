#!/usr/bin/env python3
"""Builds VĀNA's treatment, area, offers and journal pages, plus sitemap.xml.

Run from the repo root:   python3 _tools/build_pages.py

Prices live in MENU below and are the single source for every generated page.
The homepage (index.html) is hand-written, so when a price changes here, change
it in index.html too (the menu section and the JSON-LD near the top).

The folder starts with "_" so GitHub Pages does not publish it.
"""
import html
import json
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://vanaspa.com"
TODAY = date.today().isoformat()

PHONE_DISPLAY = "+91 81296 62890"
PHONE_TEL = "+918129662890"
WA_NUMBER = "918129662890"
EMAIL = "hello@vanaspa.com"
EMAIL_2 = "vana.serene.llp@gmail.com"
ADDRESS_LINES = ["E Tower, 1st &amp; 2nd Floor, Kollamkudimugal Road", "Athani, Kakkanad, Kochi 682030"]
MAPS_URL = "https://share.google/J33BrEqedsUDC5wgM"
# Online booking (Dingg / Zodule): live availability, books into the same calendar the team uses
BOOK_URL = "https://vana-wellness-spa-kollamkudimugal-rd-athani-kakkanad.book.zodule.ai/"
INSTAGRAM = "https://www.instagram.com/vana_wellness_spa/"
REVIEW_URL = "https://g.page/r/CfdIXf59w68UEBM/review"
# Google rating shown on every page. Also shown in index.html (hero badge and #reviews): update both together.
RATING = "4.9"
REVIEW_COUNT = 42

# ── Menu: single source of prices (INR) ──────────────────────────────────────
# Mirrors the printed treatment booklet.
MENU = {
    "swedish":     {"name": "Swedish Restore",     "generic": "Swedish massage",     "prices": {60: 2500, 90: 3200}},
    "aroma":       {"name": "Aromatherapy Calm",   "generic": "Aromatherapy massage", "prices": {60: 2500, 90: 3200}},
    "balinese":    {"name": "Balinese Harmony",    "generic": "Balinese massage",    "prices": {60: 2700, 90: 3500}},
    "deep":        {"name": "Deep Tissue Release", "generic": "Deep tissue massage", "prices": {60: 2800, 90: 3500}, "steam": True},
    "sports":      {"name": "Sports Recovery",     "generic": "Sports massage",      "prices": {60: 3000, 90: 3500}, "steam": True},
    "fourhands":   {"name": "Four Hands",          "generic": "Four hands massage",  "prices": {60: 4800, 90: 5800}},
    "signature":   {"name": "Signature (alone)",    "generic": "Scrub, massage & private steam", "prices": {90: 3800}, "steam": True},
    "couples":     {"name": "Couples Signature",   "generic": "Couples massage",     "prices": {90: 6500}, "steam": True},
    "reflexology": {"name": "Reflexology & Foot Restore", "generic": "Foot reflexology", "prices": {40: 1400}},
    "head":        {"name": "Head & Scalp",        "generic": "Head massage",        "prices": {30: 1000}},
    "nbs":         {"name": "Neck, Back & Shoulders", "generic": "Back and shoulder massage", "prices": {30: 1500, 45: 1800}},
    "detan":       {"name": "De-Tan",              "generic": "De-tan body treatment", "prices": {30: 1200}},
    "steam":       {"name": "Steam & Shower",      "generic": "Private steam",       "prices": {15: 500}},
    "foot_head":   {"name": "Foot & Head",         "generic": "Express combination", "prices": {60: 2200}},
    "back_head":   {"name": "Back & Head",         "generic": "Express combination", "prices": {60: 2200}},
    "facial_deep": {"name": "Deep Cleanse Facial", "generic": "Facial",              "prices": {45: 2300}},
    "facial_hyd":  {"name": "Hydrating Facial",    "generic": "Facial",              "prices": {60: 2300}},
    "facial_sig":  {"name": "VĀNA Signature Facial", "generic": "Facial",            "prices": {60: 2500}},
    "pedi":        {"name": "Classic Pedicure",    "generic": "Pedicure",            "prices": {45: 1600}},
    "pedi_lux":    {"name": "Luxury Pedicure",     "generic": "Pedicure",            "prices": {60: 2300}},
    "mani":        {"name": "Classic Manicure",    "generic": "Manicure",            "prices": {45: 1400}},
    "mani_lux":    {"name": "Luxury Manicure",     "generic": "Manicure",            "prices": {60: 2000}},
    "mani_pedi":   {"name": "Manicure & Pedicure", "generic": "Manicure and pedicure", "prices": {90: 2800}},
    "scrub":       {"name": "Forest Scrub",        "generic": "Body scrub",          "prices": {45: 2200}},
    "wrap":        {"name": "Cocoon Wrap",         "generic": "Body wrap",           "prices": {45: 2200}},
    "scrub_wrap":  {"name": "Scrub & Cocoon",      "generic": "Body scrub and wrap", "prices": {60: 3300}},
}

COMBOS = {
    "combo_scrub": ("Massage + Scrub", "Swedish Restore + Forest Scrub", 4200, 105),
    "combo_facial": ("Massage + Facial", "Swedish Restore + Deep Cleanse Facial", 4300, 105),
    "combo_detan_facial": ("Massage + De-Tan + Facial", "Swedish Restore + De-Tan + Deep Cleanse Facial", 5400, 135),
    "combo_scrub_facial": ("Massage + Scrub + Facial", "Swedish Restore + Forest Scrub + Deep Cleanse Facial", 6300, 150),
}
COMBO_NOTE = "All combos include a 60-minute Swedish Restore massage by default. Upgrade to Deep Tissue for +₹400, or a 90-minute massage for +₹600. Upgrades can be combined (+₹1,000 total); durations shown are for the Swedish 60-minute base."

DESCRIPTIONS = {
    "swedish": "Long, warm strokes that settle the whole nervous system. The classic, for good reason.",
    "aroma": "Essential oils and slow, gentle strokes that quiet the nervous system. The softest landing on the menu.",
    "balinese": "Acupressure and rhythm in the island tradition — firm, flowing, deeply restful.",
    "deep": "Slow, deliberate work into chronic knots. Built for desk shoulders and stubborn backs.",
    "sports": "Targeted work for overused muscles — warm-up, release, recover. For runners, gym regulars and weekend athletes.",
    "fourhands": "Two therapists, one synchronised rhythm. Twice the hands, half the thinking — our most indulgent hour.",
    "signature": "Our finest ritual — scrub, massage and a private 15-minute steam &amp; shower, for one.",
    "couples": "The Signature ritual for two, side by side in the couples suite, which has its own steam and shower.",
    "reflexology": "Pressure-point work for tired feet and lower legs. A quiet reset on the menu.",
    "head": "A focused head, scalp and neck reset. The fastest way to put down a long day.",
    "nbs": "Straight to screen-and-commute tension — neck, upper back, shoulders. In and out, lighter.",
    "detan": "A brightening body treatment for sun-tired skin.",
    "steam": "A private steam-and-shower reset — a quiet 15 minutes to yourself, before or after your massage.",
    "facial_deep": "Cleanse, exfoliate, extract, calm.",
    "facial_hyd": "Deep moisture for dry, tired skin.",
    "facial_sig": "Our fullest facial — cleanse, massage, mask, glow.",
    "scrub": "Full-body exfoliation with natural grains and warm oil.",
    "wrap": "A nourishing full-body wrap — hydrate, detox, rest.",
    "scrub_wrap": "Both, back to back.",
}


def inr(n):
    return "₹{:,}".format(n)


def price_range(key):
    p = MENU[key]["prices"]
    lo, hi = min(p.values()), max(p.values())
    return inr(lo) if lo == hi else "{} – {:,}".format(inr(lo), hi)


def durations(key):
    return " / ".join(str(m) for m in sorted(MENU[key]["prices"])) + " min"


def per_duration(key):
    p = MENU[key]["prices"]
    return " · ".join("{} min {}".format(m, inr(v)) for m, v in sorted(p.items()))


def wa(msg):
    from urllib.parse import quote
    return "https://wa.me/{}?text={}".format(WA_NUMBER, quote(msg))


WA_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>')


def row(key, link=None, extra=""):
    m = MENU[key]
    name = html.escape(m["name"]).replace("&amp;amp;", "&amp;")
    if link:
        name = '<a href="{}">{}</a>'.format(link, name)
    desc = DESCRIPTIONS.get(key, "")
    if m.get("steam") and key in ("deep", "sports"):
        desc += " Includes a complimentary 10-minute steam &amp; shower."
    if extra:
        desc += " " + extra
    return ('<div class="price-row"><span class="nm">{}</span><span class="pr">{}</span>'
            '<span class="ds">{} <em>{}</em></span></div>').format(name, price_range(key), desc, durations(key))


def combo_row(key):
    n, d, p, minutes = COMBOS[key]
    return '<div class="price-row"><span class="nm">{}</span><span class="pr">{}</span><span class="ds">{}</span></div>'.format(n, inr(p), d + ' · {} min'.format(minutes))


def prices(*rows, note="Every price is the full price — what's written is what you pay."):
    return '<div class="prices">{}</div><p class="price-note">{}</p>'.format("".join(rows), note)


def faq_html(faqs):
    items = "".join('<details><summary>{}</summary><p>{}</p></details>'.format(q, a) for q, a in faqs)
    return '<div class="faq">{}</div>'.format(items)


def strip_tags(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s))


# ── Shared structured data ───────────────────────────────────────────────────
BUSINESS_REF = {
    "@type": "DaySpa",
    "@id": SITE + "/#business",
    "name": "VĀNA Wellness Spa",
    "url": SITE + "/",
    "telephone": PHONE_TEL,
    "image": SITE + "/assets/og-image.jpg",
    "priceRange": "₹₹",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "E Tower, 1st & 2nd Floor, Kollamkudimugal Road, Athani",
        "addressLocality": "Kakkanad, Kochi",
        "addressRegion": "Kerala",
        "postalCode": "682030",
        "addressCountry": "IN",
    },
}

# ── Page chrome ──────────────────────────────────────────────────────────────
FOOT_TREATMENTS = [
    ("/massage-kakkanad/", "Massage in Kakkanad"),
    ("/deep-tissue-massage-kakkanad/", "Deep tissue massage"),
    ("/swedish-massage-kakkanad/", "Swedish massage"),
    ("/balinese-massage-kakkanad/", "Balinese massage"),
    ("/sports-massage-kakkanad/", "Sports massage"),
    ("/couples-spa-kakkanad/", "Couples spa"),
    ("/facials-body-care/", "Facials, scrubs &amp; wraps"),
    ("/manicure-pedicure-kakkanad/", "Manicure &amp; pedicure"),
    ("/aromatherapy-massage-kakkanad/", "Aromatherapy massage"),
    ("/four-hands-massage-kakkanad/", "Four hands massage"),
    ("/foot-reflexology-kakkanad/", "Foot reflexology"),
    ("/head-neck-shoulder-massage-kakkanad/", "Head, neck &amp; shoulder massage"),
]
FOOT_MORE = [
    ("/spa-prices-kakkanad/", "Full price list"),
    ("/spa-near-infopark/", "Spa near Infopark"),
    ("/offers/", "Offers &amp; memberships"),
    ("/journal/", "Journal"),
    ("/#visit", "Hours &amp; directions"),
    (INSTAGRAM, "Instagram"),
    (REVIEW_URL, "Review us on Google"),
]


def header(book_msg):
    return """<header class="site-head">
  <a class="head-brand" href="/" aria-label="VĀNA Wellness Spa — home">
    <svg class="head-mark" viewBox="0 0 200 240" fill="none" aria-hidden="true"><g stroke="#B0832E" stroke-linecap="round"><path d="M 65 24 C 80 12 120 12 135 24" stroke-width="7"/><path d="M 74 17 C 86 9 114 9 126 17" stroke-width="5" opacity="0.6"/></g><g stroke="#23201A" stroke-linecap="round"><path d="M 100 34 L 34 214" stroke-width="8"/><path d="M 100 34 L 166 214" stroke-width="8"/><path d="M 60 158 Q 100 150 140 158" stroke-width="5" opacity="0.65"/></g></svg>
    <span class="head-word">VĀNA</span>
  </a>
  <nav class="head-nav" aria-label="Main">
    <a href="/massage-kakkanad/">Massage</a>
    <a href="/couples-spa-kakkanad/">Couples</a>
    <a href="/offers/">Offers</a>
    <a href="/#reviews">Reviews</a>
    <a href="/#visit">Visit</a>
    <a class="head-cta" href="{book}" target="_blank" rel="noopener">Book online</a>
  </nav>
  <details class="m-nav">
    <summary aria-label="Menu"><span></span><span></span><span></span></summary>
    <nav aria-label="Mobile">
      <a href="/">Home</a>
      <a href="/massage-kakkanad/">Massage</a>
      <a href="/couples-spa-kakkanad/">Couples spa</a>
      <a href="/facials-body-care/">Facials &amp; body</a>
      <a href="/manicure-pedicure-kakkanad/">Manicure &amp; pedicure</a>
      <a href="/spa-prices-kakkanad/">Prices</a>
      <a href="/offers/">Offers &amp; memberships</a>
      <a href="/#reviews">Reviews</a>
      <a href="/#visit">Hours &amp; directions</a>
    </nav>
  </details>
</header>""".format(book=BOOK_URL)


def footer():
    t = "".join('<li><a href="{}">{}</a></li>'.format(u, n) for u, n in FOOT_TREATMENTS)
    m = "".join('<li><a href="{}"{}>{}</a></li>'.format(u, ' target="_blank" rel="noopener"' if u.startswith("http") else "", n) for u, n in FOOT_MORE)
    return """<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <div class="foot-brand">VĀNA</div>
        <p>VĀNA Wellness Spa — a boutique wellness spa at E Tower, Kollamkudimugal Road, Athani, Kakkanad, Kochi 682030, a few minutes from Infopark and SmartCity.<br>
        <a href="tel:{tel}">{phone}</a><br><a href="mailto:{email}">{email}</a> · <a href="mailto:{email2}">{email2}</a><br>
        Mon–Thu 12 PM – 9 PM · Fri–Sun 11 AM – 9:30 PM</p>
      </div>
      <div><h4>Treatments</h4><ul>{t}</ul></div>
      <div><h4>More</h4><ul>{m}</ul></div>
    </div>
    <p class="foot-legal">VĀNA Wellness Spa is operated by Vana Serene LLP, Ernakulam, Kerala. Prices in INR.</p>
  </div>
</footer>""".format(t=t, m=m, tel=PHONE_TEL, phone=PHONE_DISPLAY, email=EMAIL, email2=EMAIL_2)


VISIT = """<section class="band band-sand" id="visit">
  <div class="wrap">
    <p class="eyebrow">Visit</p>
    <h2 style="margin-top:12px">Find VĀNA in Athani, Kakkanad</h2>
    <div class="visit">
      <div>
        <h3>Where</h3>
        <p class="big">{a0},<br>{a1}</p>
        <p>A few minutes from Infopark and SmartCity. Parking on site.</p>
        <p style="margin-top:14px"><a class="btn btn-dark" href="{maps}" target="_blank" rel="noopener">Open in Google Maps</a></p>
      </div>
      <div>
        <h3>Hours · Open every day</h3>
        <div class="hrs"><span>Monday – Thursday</span><span>12:00 PM – 9:00 PM</span></div>
        <div class="hrs"><span>Friday – Sunday</span><span>11:00 AM – 9:30 PM</span></div>
        <div class="hrs"><span>Last session</span><span>90 min before close</span></div>
        <p style="margin-top:14px">WhatsApp or call <a href="tel:{tel}">{phone}</a><br><a href="mailto:{e1}">{e1}</a> · <a href="mailto:{e2}">{e2}</a></p>
      </div>
    </div>
  </div>
</section>""".format(a0=ADDRESS_LINES[0], a1=ADDRESS_LINES[1], maps=MAPS_URL, tel=PHONE_TEL, phone=PHONE_DISPLAY, e1=EMAIL, e2=EMAIL_2)


def cta_band(title, text, book_msg):
    return """<section class="band band-forest cta-band" id="book">
  <div class="wrap">
    <p class="eyebrow">Book</p>
    <h2 style="margin-top:12px">{title}</h2>
    <p>{text}</p>
    <div class="p-ctas">
      <a class="btn btn-primary" href="{book}" target="_blank" rel="noopener">Book online</a>
      <a class="btn btn-light" href="{wa}" target="_blank" rel="noopener">{svg}WhatsApp us</a>
      <a class="btn btn-light" href="tel:{tel}">Call {phone}</a>
    </div>
    <p class="cta-note">Online booking shows which slots are free, so you can pick one that suits you.</p>
  </div>
</section>""".format(title=title, text=text, book=BOOK_URL, wa=wa(book_msg), svg=WA_SVG, tel=PHONE_TEL, phone=PHONE_DISPLAY)


def rating_html():
    return '<a class="p-rating" href="/#reviews"><span aria-hidden="true">★★★★★</span><u>{} on Google · {} reviews</u></a>'.format(RATING, REVIEW_COUNT)


def related_html(slugs):
    cards = []
    for s in slugs:
        p = PAGE_INDEX[s]
        cards.append('<a href="/{}/"><img src="{}-800.webp" width="800" height="450" loading="lazy" alt=""><b>{}</b><span>{}</span><em>{}</em></a>'.format(s, p["image"][:-4], p["card_title"], p["card_text"], p.get("card_price", "Read more")))
    return '<div class="related">{}</div>'.format("".join(cards))


def render(p):
    url = "{}/{}/".format(SITE, p["slug"])
    book_msg = p.get("book_msg", "Hi, I'd like to book a session at VĀNA Wellness Spa.")
    crumbs = [("Home", SITE + "/")] + p.get("crumbs", []) + [(p["crumb"], url)]
    crumb_html = '<nav class="crumbs" aria-label="Breadcrumb">' + '<span>/</span>'.join(
        '<a href="{}">{}</a>'.format(u.replace(SITE, ""), n) if i < len(crumbs) - 1 else n
        for i, (n, u) in enumerate(crumbs)) + "</nav>"

    graph = [
        BUSINESS_REF,
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": strip_tags(p["title"]),
         "description": p["description"], "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#business"},
         "primaryImageOfPage": SITE + p["image"]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": strip_tags(n), "item": u} for i, (n, u) in enumerate(crumbs)]},
    ]
    if p.get("service"):
        s = p["service"]
        offers = []
        for key in s["keys"]:
            for mins, price in sorted(MENU[key]["prices"].items()):
                offers.append({"@type": "Offer", "name": "{} — {} minutes".format(MENU[key]["name"], mins),
                               "price": str(price), "priceCurrency": "INR", "url": url})
        graph.append({"@type": "Service", "@id": url + "#service", "name": s["name"], "serviceType": s["type"],
                      "description": p["description"], "provider": {"@id": SITE + "/#business"},
                      "areaServed": ["Kakkanad", "Athani", "Infopark", "SmartCity Kochi", "Thrikkakara", "Kochi"],
                      "offers": offers})
    if p.get("article"):
        graph.append({"@type": "Article", "headline": strip_tags(p["h1"]), "description": p["description"],
                      "image": SITE + p["image"], "datePublished": p["article"], "dateModified": p["article"],
                      "author": {"@type": "Organization", "name": "VĀNA Wellness Spa", "url": SITE + "/"},
                      "publisher": {"@id": SITE + "/#business"}, "mainEntityOfPage": url})
    if p.get("faqs"):
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in p["faqs"]]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

    facts = ""
    if p.get("facts"):
        facts = '<div class="p-facts">' + "".join('<div><b>{}</b><small>{}</small></div>'.format(b, s) for b, s in p["facts"]) + "</div>"
    faqs = ""
    if p.get("faqs"):
        faqs = '<section class="band"><div class="wrap narrow"><p class="eyebrow">Questions</p><h2 style="margin-top:12px">{}</h2>{}</div></section>'.format(
            p.get("faq_title", "Questions, answered plainly"), faq_html(p["faqs"]))
    related = ""
    if p.get("related"):
        related = '<section class="band band-cream"><div class="wrap"><p class="eyebrow">You might also like</p><h2 style="margin-top:12px">More at VĀNA</h2>{}</div></section>'.format(related_html(p["related"]))

    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-7RVEWWMJKN"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-7RVEWWMJKN');
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href'),ev=/wa\.me\//.test(h)?'whatsapp_click':/^tel:/.test(h)?'phone_click':/^mailto:/.test(h)?'email_click':/share\.google|google\.[a-z.]+\/maps/.test(h)?'directions_click':/zodule\.ai/.test(h)?'book_online_click':null;if(!ev)return;var s=a.closest('section[id],header,footer,.float-actions,.fa-wa,nav');gtag('event',ev,{{link_location:s?(s.id||s.className.split(' ')[0]||s.tagName.toLowerCase()):'page',link_text:(a.textContent.trim()||a.getAttribute('aria-label')||'').slice(0,60)}});}});</script>
<title>{title_e}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#23311E">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="{ogtype}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="VĀNA Wellness Spa">
<meta property="og:title" content="{title_e}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{site}{image}">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/dm-sans-latin-wght-normal.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/cormorant-garamond-latin-wght-italic.woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/pages.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
{header}
<main>
<div class="wrap">
  {crumbs}
  <section class="p-hero">
    <div>
      <p class="eyebrow">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="p-lede">{lede}</p>
      {facts}
      {rating}
      <div class="p-ctas">
        <a class="btn btn-primary" href="{book}" target="_blank" rel="noopener">Book online</a>
        <a class="btn btn-dark" href="{cta2_url}">{cta2}</a>
      </div>
    </div>
    <figure class="p-figure">
      <img src="{webp}.webp" srcset="{webp}-800.webp 800w, {webp}.webp 1600w" sizes="(max-width:860px) 92vw, 500px" width="1600" height="900" fetchpriority="high" alt="{alt}">
      <figcaption>Design visualisation of the space at VĀNA</figcaption>
    </figure>
  </section>
</div>
{body}
{faqs}
{cta}
{related}
{visit}
</main>
{footer}
<a class="fa-wa" href="{wa}" target="_blank" rel="noopener" aria-label="Message VĀNA on WhatsApp">{svg}</a>
<div class="m-bar" aria-label="Quick contact">
  <a class="mb-book" href="{book}" target="_blank" rel="noopener">Book</a>
  <a class="mb-call" href="tel:{tel}">Call</a>
  <a class="mb-wa" href="{wa}" target="_blank" rel="noopener">WhatsApp</a>
</div>
</body>
</html>
""".format(
        title_e=html.escape(p["title"], quote=True), desc=html.escape(p["description"], quote=True), url=url, site=SITE, image=p["image"], webp=p["image"][:-4],
        ogtype="article" if p.get("article") else "website", ld=ld, header=header(book_msg), crumbs=crumb_html,
        eyebrow=p["eyebrow"], h1=p["h1"], lede=p["lede"], facts=facts, rating=rating_html(), tel=PHONE_TEL, wa=wa(book_msg), svg=WA_SVG, book=BOOK_URL,
        cta2_url=p.get("cta2_url", "#details"), cta2=p.get("cta2", "Prices &amp; details"),
        alt=html.escape(p["alt"], quote=True), body=p["body"], faqs=faqs,
        cta=cta_band(p.get("cta_title", "Book your session"), p.get("cta_text", "Book online and pick a free slot, or message us on WhatsApp with a day and time and we'll confirm it. Either way, we send three short questions the day before so your therapist is ready when you arrive."), book_msg),
        related=related, visit=VISIT, footer=footer())


def section(inner, cls="", sid="details"):
    return '<section class="band {}" id="{}"><div class="wrap narrow prose">{}</div></section>'.format(cls, sid, inner)


HOW_IT_WORKS = """<ol class="steps">
  <li><span class="n">01</span><div><b>You book online, on WhatsApp or by phone</b>Tell us the treatment, day and time. Ask for a female therapist if you'd prefer one.</div></li>
  <li><span class="n">02</span><div><b>We ask three questions the day before</b>What hurts, what you're hoping for, what to avoid — on WhatsApp, two minutes of your time.</div></li>
  <li><span class="n">03</span><div><b>Arrive ten minutes early</b>Let the day settle before the session does. Your therapist is already briefed — no clipboard at the door.</div></li>
  <li><span class="n">04</span><div><b>Your session, in a private room</b>Every treatment room at VĀNA has its own private bath. Pressure is a conversation — say if it's too much or too little.</div></li>
  <li><span class="n">05</span><div><b>A note from us that evening</b>What was worked, what to carry forward, and when it would help to come back.</div></li>
</ol>"""

# ── Pages ────────────────────────────────────────────────────────────────────
PAGES = []

PAGES.append(dict(
    slug="massage-kakkanad",
    title="Massage in Kakkanad | Full-Body Massage Prices — VĀNA Wellness Spa",
    description="Full-body massage in Kakkanad, Kochi: Swedish, Balinese, deep tissue, sports and more from ₹2,500. Private rooms near Infopark, open every day.",
    crumb="Massage in Kakkanad",
    card_title="Massage in Kakkanad", card_text="Every massage on the menu, with prices and a guide to choosing.", card_price="From ₹2,500",
    eyebrow="Massage · Athani, Kakkanad",
    h1="Massage in Kakkanad, done properly",
    lede="Five full-body massages, a four-hands session, a Signature ritual and short express resets — all in private rooms with their own bath, a few minutes from Infopark. Every price is the full price.",
    facts=[("From ₹2,500", "60-minute massage"), ("60 / 90 min", "Full-body sessions"), ("Every day", "Open until 9:30 PM Fri–Sun")],
    image="/assets/img/massage.jpg", alt="A massage in a warm, low-lit treatment room at VĀNA Wellness Spa, Kakkanad",
    service=dict(name="Massage at VĀNA Wellness Spa, Kakkanad", type="Massage therapy", keys=["swedish", "aroma", "balinese", "deep", "sports", "fourhands"]),
    body=section("""
<h2>The massage menu</h2>
<p>Every full-body massage comes in 60 or 90 minutes. The lower price in each range is the 60-minute session; the higher is 90 minutes.</p>
""" + prices(
        row("swedish", "/swedish-massage-kakkanad/"),
        row("aroma", "/aromatherapy-massage-kakkanad/"),
        row("balinese", "/balinese-massage-kakkanad/"),
        row("deep", "/deep-tissue-massage-kakkanad/"),
        row("sports", "/sports-massage-kakkanad/"),
        row("fourhands", "/four-hands-massage-kakkanad/"),
        row("signature", "/couples-spa-kakkanad/"),
    ) + """
<h2>Short on time? Express resets</h2>
<p>Thirty to sixty minutes, made for the evening after work. Pair two areas in one 60-minute session for a little less.</p>
""" + prices(row("nbs", "/head-neck-shoulder-massage-kakkanad/"), row("head", "/head-neck-shoulder-massage-kakkanad/"), row("reflexology", "/foot-reflexology-kakkanad/"), row("foot_head"), row("back_head"), row("steam")) + """
<h2>Which massage should I choose?</h2>
<ul>
  <li><strong>First massage, or you simply want to switch off:</strong> <a href="/swedish-massage-kakkanad/">Swedish Restore</a>. Pressure is adjustable from light to firm.</li>
  <li><strong>Want it softer and scented:</strong> <a href="/aromatherapy-massage-kakkanad/">Aromatherapy Calm</a> — slow, gentle strokes with essential oils.</li>
  <li><strong>The most indulgent hour:</strong> <a href="/four-hands-massage-kakkanad/">Four Hands</a> — two therapists in one synchronised rhythm.</li>
  <li><strong>Knots in the shoulders, a back that won't let go:</strong> <a href="/deep-tissue-massage-kakkanad/">Deep Tissue Release</a>.</li>
  <li><strong>You run, lift or play:</strong> <a href="/sports-massage-kakkanad/">Sports Recovery</a>.</li>
  <li><strong>You like firm, flowing pressure and acupressure:</strong> <a href="/balinese-massage-kakkanad/">Balinese Harmony</a>.</li>
  <li><strong>Two of you:</strong> the <a href="/couples-spa-kakkanad/">couples suite</a>.</li>
</ul>
<p>Want to compare everything at once? See the <a href="/spa-prices-kakkanad/">full VĀNA price list</a>. Still unsure? Our guide to <a href="/journal/swedish-vs-deep-tissue-massage/">Swedish vs deep tissue massage</a> covers the most common question we get — or just tell us on WhatsApp what's bothering you and we'll suggest one.</p>
<h2>How a massage at VĀNA works</h2>
""" + HOW_IT_WORKS + """
<h2>Good to know</h2>
<ul>
  <li><strong>Female therapist on request.</strong> Just say so when you book.</li>
  <li><strong>Tell us everything.</strong> Injuries, pregnancy, blood pressure, a bad night's sleep — it all changes how we work.</li>
  <li><strong>Phones rest too.</strong> Silent, please; the quiet is part of the treatment.</li>
  <li><strong>Safety, by design.</strong> Certified therapists, documented protocols, CCTV in common areas and never in treatment rooms.</li>
</ul>
"""),
    faqs=[
        ("How much does a massage cost at VĀNA in Kakkanad?", "A 60-minute full-body massage is ₹2,500–3,000 depending on the style, and 90 minutes is ₹3,200–3,500. Express sessions start at ₹1,000 for 30 minutes of Head & Scalp. Prices shown are the full price."),
        ("Which massage is best for neck and shoulder pain from desk work?", "Deep Tissue Release if the tension is long-standing, or a 30/45-minute Neck, Back &amp; Shoulders session if you want a quick reset after work. See our note on <a href=\"/journal/massage-for-neck-and-shoulder-tension-desk-work/\">massage for desk tension</a>."),
        ("Can I ask for a female therapist?", "Yes. Tell us on WhatsApp or by phone when you book and we'll arrange it."),
        ("How late can I book a massage?", "We're open until 9 PM Monday to Thursday and 9:30 PM Friday to Sunday. The last session begins 90 minutes before closing."),
        ("Is there parking?", "Yes, parking is on site at E Tower, Athani."),
    ],
    related=["deep-tissue-massage-kakkanad", "couples-spa-kakkanad", "spa-near-infopark"],
    book_msg="Hi, I'd like to book a massage at VĀNA.",
))

PAGES.append(dict(
    slug="deep-tissue-massage-kakkanad",
    title="Deep Tissue Massage in Kakkanad — VĀNA Wellness Spa, near Infopark",
    description="Deep tissue massage in Kakkanad for desk shoulders and stubborn backs. 60 min ₹2,800, 90 min ₹3,500, steam & shower included. Near Infopark, Kochi.",
    crumb="Deep tissue massage", crumbs=[("Massage", SITE + "/massage-kakkanad/")],
    card_title="Deep tissue massage", card_text="Slow, firm work into chronic knots. Steam &amp; shower included.", card_price=price_range("deep"),
    eyebrow="Deep Tissue Release · Deep tissue massage",
    h1="Deep tissue massage in Kakkanad",
    lede="Deep Tissue Release is our slowest, most deliberate massage — firm, focused work into the chronic knots that a lighter massage slides over. Built for desk shoulders, laptop necks and backs that never quite let go.",
    facts=[(inr(2800), "60 minutes"), (inr(3500), "90 minutes"), ("Included", "10-min steam &amp; shower")],
    image="/assets/img/treatment-room.jpg", alt="A private treatment room at VĀNA Wellness Spa, Kakkanad, prepared for a deep tissue massage",
    service=dict(name="Deep Tissue Release — deep tissue massage", type="Deep tissue massage", keys=["deep"]),
    body=section("""
<h2>What deep tissue massage is</h2>
<p>Deep tissue massage uses slow strokes and sustained pressure to reach the deeper layers of muscle and the connective tissue around them. The therapist works with forearms, knuckles and thumbs as well as open hands, and spends longer on fewer areas — usually the neck, shoulders, upper and lower back.</p>
<p>It isn't simply a Swedish massage done harder. The pace is slower and the pressure builds gradually, so the muscle has time to soften rather than brace against it.</p>
<h2>Price and duration</h2>
""" + prices(row("deep"), note="60 minutes ₹2,800 · 90 minutes ₹3,500 · a complimentary 10-minute steam &amp; shower is included with both.") + """
<p><strong>60 or 90 minutes?</strong> Sixty minutes is enough for one or two problem areas — say, neck and shoulders. Choose 90 if you want the whole back and legs worked properly, or if it's your first deep tissue session and you'd like time to warm up into the pressure.</p>
<h2>Who it's for</h2>
""" + """<div class="cols" style="margin-top:22px">
<div class="fit"><h3>A good choice if…</h3><ul>
<li>You sit at a desk or laptop most of the day</li>
<li>You have knots you can press on and feel</li>
<li>A lighter massage feels pleasant but doesn't last</li>
<li>You train and carry general tightness (or see <a href="/sports-massage-kakkanad/">Sports Recovery</a>)</li>
</ul></div>
<div class="fit"><h3>Tell us first, or choose something else, if…</h3><ul>
<li>You're pregnant, have high blood pressure or take blood thinners</li>
<li>You have a recent injury, strain or surgery</li>
<li>You bruise easily or have a skin condition in the area</li>
<li>You want pure relaxation — try <a href="/swedish-massage-kakkanad/">Swedish Restore</a></li>
</ul></div></div>
<p class="note">Massage is not a substitute for medical care. Numbness, tingling, pain that spreads down an arm or leg, or pain after an accident should be seen by a doctor or physiotherapist first.</p>
<h2>What happens in your session</h2>
""" + HOW_IT_WORKS + """
<h2>Does deep tissue massage hurt?</h2>
<p>It should feel intense in places, never sharp. A useful rule is that you should be able to breathe slowly through it; if you're holding your breath or tensing up, the pressure is too much and the muscle will fight back. Pressure is a conversation — tell your therapist, and they'll adjust. The right pressure is the one you'd ask for again.</p>
<h2>Afterwards</h2>
<ul>
<li>Take the complimentary steam and shower — warmth helps the work settle.</li>
<li>Drink water and keep the evening easy.</li>
<li>Some tenderness for a day or two is normal, a bit like after a workout. Gentle movement helps.</li>
<li>Your follow-up note that evening will suggest a stretch or two and when it would help to come back.</li>
</ul>
"""),
    faqs=[
        ("How much is a deep tissue massage at VĀNA?", "₹2,800 for 60 minutes and ₹3,500 for 90 minutes, including a complimentary 10-minute steam and shower."),
        ("How often should I get a deep tissue massage?", "For long-standing desk tension, many people find every two to four weeks keeps it from building back up. Our Monthly Deep membership (₹2,500 a month) covers one Deep Tissue or Sports session a month. See <a href=\"/offers/\">offers and memberships</a>."),
        ("What's the difference between deep tissue and Swedish massage?", "Swedish uses long, flowing strokes over the whole body to relax you; deep tissue is slower and firmer, and focuses on fewer areas. We've written a <a href=\"/journal/swedish-vs-deep-tissue-massage/\">full comparison</a>."),
        ("What's the difference between deep tissue and sports massage?", "Deep tissue targets chronic tension wherever it sits. Sports Recovery is organised around training — warming up, releasing and recovering the muscles you use most."),
        ("Can I book a deep tissue massage in the evening?", "Yes. We're open until 9 PM Monday to Thursday and 9:30 PM Friday to Sunday; the last 90-minute session starts 90 minutes before closing."),
    ],
    related=["sports-massage-kakkanad", "swedish-massage-kakkanad", "spa-near-infopark"],
    book_msg="Hi, I'd like to book a Deep Tissue massage at VĀNA.",
))

PAGES.append(dict(
    slug="swedish-massage-kakkanad",
    title="Swedish Massage in Kakkanad — VĀNA Wellness Spa, Athani",
    description="Swedish massage in Kakkanad, Kochi: long, warm strokes for full-body relaxation. 60 min ₹2,500, 90 min ₹3,200. Private rooms near Infopark.",
    crumb="Swedish massage", crumbs=[("Massage", SITE + "/massage-kakkanad/")],
    card_title="Swedish massage", card_text="Long, warm strokes. The classic first massage.", card_price=price_range("swedish"),
    eyebrow="Swedish Restore · Swedish massage",
    h1="Swedish massage in Kakkanad",
    lede="Swedish Restore is the classic full-body massage — long, warm, flowing strokes that settle the whole nervous system. If you've never had a massage, or you simply want an hour to switch off, start here.",
    facts=[(inr(2500), "60 minutes"), (inr(3200), "90 minutes"), ("Light → firm", "Pressure, your choice")],
    image="/assets/img/details-oils.jpg", alt="Warm massage oils and linen at VĀNA Wellness Spa, prepared for a Swedish massage",
    service=dict(name="Swedish Restore — Swedish massage", type="Swedish massage", keys=["swedish", "aroma"]),
    body=section("""
<h2>What Swedish massage is</h2>
<p>Swedish massage is built on a handful of classic techniques: long gliding strokes, kneading, gentle friction and rhythmic movement, worked over the whole body in a steady, unhurried sequence. The aim is circulation, softness and rest — the feeling of a long day being put down.</p>
<p>Pressure is adjustable. Many guests ask for medium-firm; if you want it softer, say so, and if you want real knot work, <a href="/deep-tissue-massage-kakkanad/">deep tissue</a> is the better choice.</p>
<h2>Prices</h2>
""" + prices(row("swedish"), row("aroma")) + """
<h3>Swedish or Aromatherapy?</h3>
<p>Aromatherapy Calm follows a similar flow but slower and gentler, with essential oils chosen for calm. It's the softest landing on our menu — good for poor sleep and busy minds. Swedish Restore is a little more active and a little firmer.</p>
<h2>Who it's for</h2>
<ul>
<li>Your first professional massage</li>
<li>Stress, tiredness, a week that won't end</li>
<li>General stiffness rather than one specific knot</li>
<li>A gift for someone who hasn't been to a spa before — see <a href="/offers/">gift cards</a></li>
</ul>
<h2>What happens in your session</h2>
""" + HOW_IT_WORKS + """
<h2>60 or 90 minutes?</h2>
<p>Sixty minutes covers back, legs, arms and shoulders at a comfortable pace. Ninety gives time for the neck, scalp and feet as well, and for the slowness that makes Swedish massage work. For ₹700 more, most people who try 90 don't go back.</p>
"""),
    faqs=[
        ("How much does a Swedish massage cost at VĀNA?", "₹2,500 for 60 minutes and ₹3,200 for 90 minutes. Aromatherapy Calm is the same price."),
        ("Is Swedish massage good for a first-timer?", "Yes — it's the one we suggest most often for a first visit. Your therapist will check pressure early on and adjust as you go."),
        ("Can I add a steam?", "Yes, a private 15-minute Steam &amp; Shower is ₹500 and can be added before or after any massage."),
        ("Will I be comfortable?", "Every treatment room is private with its own bath, and you can ask for a female therapist when you book. Tell us anything that matters — injuries, pregnancy, what to avoid."),
    ],
    related=["deep-tissue-massage-kakkanad", "balinese-massage-kakkanad", "couples-spa-kakkanad"],
    book_msg="Hi, I'd like to book a Swedish massage at VĀNA.",
))

PAGES.append(dict(
    slug="balinese-massage-kakkanad",
    title="Balinese Massage in Kakkanad — VĀNA Wellness Spa, near Infopark",
    description="Balinese massage in Kakkanad, Kochi: acupressure with firm, flowing rhythm. 60 min ₹2,700, 90 min ₹3,500. Private rooms near Infopark.",
    crumb="Balinese massage", crumbs=[("Massage", SITE + "/massage-kakkanad/")],
    card_title="Balinese massage", card_text="Acupressure and firm, flowing rhythm.", card_price=price_range("balinese"),
    eyebrow="Balinese Harmony · Balinese massage",
    h1="Balinese massage in Kakkanad",
    lede="Balinese Harmony works in the island tradition: acupressure along the body, then long, firm, rhythmic strokes that join it all together. Firmer than Swedish, gentler than deep tissue — and deeply restful.",
    facts=[(inr(2700), "60 minutes"), (inr(3500), "90 minutes"), ("Firm", "Flowing pressure")],
    image="/assets/img/corridor.jpg", alt="The warm-lit arrival corridor at VĀNA Wellness Spa, Athani, Kakkanad",
    service=dict(name="Balinese Harmony — Balinese massage", type="Balinese massage", keys=["balinese"]),
    body=section("""
<h2>What Balinese massage is</h2>
<p>Traditional Balinese massage blends several techniques: thumb and palm acupressure along the muscles, gentle stretching, skin rolling and long, sweeping strokes. The pressure is firm but the rhythm is continuous, so it feels both grounding and relaxing.</p>
<p>It suits people who find Swedish massage too light but don't want the slow, targeted intensity of deep tissue.</p>
<h2>Price</h2>
""" + prices(row("balinese")) + """
<h2>Who it's for</h2>
<ul>
<li>You like firm pressure but want the whole body worked, not one area</li>
<li>General stiffness and fatigue, especially after travel</li>
<li>You've had Swedish massages before and want something with more depth</li>
</ul>
<p class="note">As with any firm massage, tell us about pregnancy, blood pressure, recent injuries or surgery before your session.</p>
<h2>What happens in your session</h2>
""" + HOW_IT_WORKS + """
<h2>Make an evening of it</h2>
<p>Our four new massage combos use Swedish Restore by default and can be upgraded to Deep Tissue or 90 minutes. See <a href="/offers/#combos">the combo menu</a>.</p>
"""),
    faqs=[
        ("How much is a Balinese massage at VĀNA?", "₹2,700 for 60 minutes and ₹3,500 for 90 minutes."),
        ("Is Balinese massage painful?", "It shouldn't be. The pressure is firm and the acupressure points can feel intense for a moment, but your therapist will adjust to you. Say so if it's too much."),
        ("Balinese or deep tissue?", "Balinese covers the whole body with firm, flowing pressure. <a href=\"/deep-tissue-massage-kakkanad/\">Deep tissue</a> is slower and concentrates on a few problem areas."),
    ],
    related=["swedish-massage-kakkanad", "deep-tissue-massage-kakkanad", "facials-body-care"],
    book_msg="Hi, I'd like to book a Balinese massage at VĀNA.",
))

PAGES.append(dict(
    slug="sports-massage-kakkanad",
    title="Sports Massage in Kakkanad — VĀNA Wellness Spa, near Infopark",
    description="Sports massage in Kakkanad, Kochi for runners and gym regulars. 60 min ₹3,000, 90 min ₹3,500, steam & shower included. Near Infopark.",
    crumb="Sports massage", crumbs=[("Massage", SITE + "/massage-kakkanad/")],
    card_title="Sports massage", card_text="For runners, gym regulars and weekend athletes.", card_price=price_range("sports"),
    eyebrow="Sports Recovery · Sports massage",
    h1="Sports massage in Kakkanad",
    lede="Sports Recovery is targeted work for overused muscles — warm-up, release, recover. For runners, gym regulars, cyclists, footballers and anyone whose training has started to talk back.",
    facts=[(inr(3000), "60 minutes"), (inr(3500), "90 minutes"), ("Included", "10-min steam &amp; shower")],
    image="/assets/img/treatment-room.jpg", alt="A private treatment room at VĀNA Wellness Spa prepared for a sports massage",
    service=dict(name="Sports Recovery — sports massage", type="Sports massage", keys=["sports"]),
    body=section("""
<h2>What sports massage is</h2>
<p>Sports massage is organised around how you train. Your therapist warms the tissue first, then works into the muscles you load most — calves, hamstrings and hips for runners; shoulders, lats and forearms for lifters and racquet players — and finishes with work that helps you move freely again.</p>
<p>Tell us in the WhatsApp intake the day before what you do, what's tight and whether you have an event coming up. That shapes the whole session.</p>
<h2>Price and duration</h2>
""" + prices(row("sports")) + """
<h2>Timing it around training</h2>
<ul>
<li><strong>After a hard session or race:</strong> give it a day or so, then book a full recovery massage.</li>
<li><strong>In a training block:</strong> every two to four weeks helps many people stay ahead of tightness.</li>
<li><strong>Before an event:</strong> keep it lighter and a few days out — not deep work the day before.</li>
</ul>
<p class="note">Sports massage is not treatment for an injury. A sudden pain, swelling, or anything that stops you training should be seen by a doctor or physiotherapist first.</p>
<h2>What happens in your session</h2>
""" + HOW_IT_WORKS + """
<h2>Sports massage or deep tissue?</h2>
<p>Both are firm. <a href="/deep-tissue-massage-kakkanad/">Deep Tissue Release</a> chases chronic tension wherever it sits — often desk-related. Sports Recovery is built around movement and the muscles your sport uses. If you both train and sit at a desk all day, tell us; we'll balance the two.</p>
"""),
    faqs=[
        ("How much does a sports massage cost at VĀNA?", "₹3,000 for 60 minutes and ₹3,500 for 90 minutes, with a complimentary 10-minute steam and shower."),
        ("Is there a membership for regular sports massage?", "Yes. The Monthly Deep (₹2,500 a month) covers one 60-minute Deep Tissue or Sports session every month, with steam included. The Deep Five pack is ₹12,500. See <a href=\"/offers/\">offers and memberships</a>."),
        ("Can I come straight from the gym?", "Yes — every treatment room has a private bath, and your session includes a steam and shower."),
    ],
    related=["deep-tissue-massage-kakkanad", "massage-kakkanad", "offers"],
    book_msg="Hi, I'd like to book a Sports massage at VĀNA.",
))

PAGES.append(dict(
    slug="couples-spa-kakkanad",
    title="Couples Spa & Couples Massage in Kakkanad — VĀNA Wellness Spa",
    description="Couples massage in Kakkanad, Kochi: a private suite with its own steam and shower. Scrub, massage and steam, 90 min, ₹6,500 for two.",
    crumb="Couples spa",
    card_title="Couples spa", card_text="A private suite with its own steam and shower.", card_price="₹6,500 for two · 90 min",
    eyebrow="The Couples Suite · Kakkanad",
    h1="Couples spa in Kakkanad",
    lede="One private suite for two, with its own steam and shower. The Signature ritual — scrub, massage and a private steam — side by side, for an anniversary, a birthday, or a Tuesday that earned it.",
    facts=[(inr(6500), "90 min, for two"), ("Private", "Steam &amp; shower in-suite")],
    image="/assets/img/couples-suite.jpg", alt="The couples suite at VĀNA Wellness Spa, Kakkanad — two massage tables in warm light with a private steam and shower",
    service=dict(name="Couples massage — Couples Signature", type="Couples massage", keys=["couples", "fourhands", "signature"]),
    body=section("""
<h2>The couples suite</h2>
<p>VĀNA has two floors and five treatment rooms. The couples suite is on the guest floor, and it's the one room we hold back: two tables side by side, its own private steam and its own shower. Nothing is shared but the calm.</p>
<h2>Couples treatments and prices</h2>
""" + prices(
        row("couples"),
        row("fourhands", extra="For one guest — two therapists at once."),
        row("signature"),
        note="Prices for two unless shown. The Together pack — three couples sessions in the suite, steam included — is ₹15,500, valid 6 months.") + """
<h2>What happens in the Couples Signature</h2>
<ol class="steps">
<li><span class="n">01</span><div><b>Before you arrive</b>Each of you answers our three WhatsApp questions, so both therapists know your pressure, focus areas and anything to avoid.</div></li>
<li><span class="n">02</span><div><b>A body scrub</b>A full-body exfoliation to wake the skin and warm the muscles.</div></li>
<li><span class="n">03</span><div><b>Side-by-side massage</b>Two therapists, one room. Pressure is set for each of you separately — one firm, one gentle is fine.</div></li>
<li><span class="n">04</span><div><b>A private steam</b>Fifteen minutes in the suite's own steam and shower, just for the two of you.</div></li>
</ol>
<h2>Booking the suite</h2>
<p>There's one couples suite, so evenings and weekends go first. Message us on WhatsApp with two or three possible times and we'll hold the best one. Tell us if it's a special occasion.</p>
<p>Most bookings are partners, but the suite works for any two people who'd like to be treated side by side — friends, siblings, a parent and a grown-up child. Just tell us when you book.</p>
<h3>Giving it as a gift?</h3>
<p>Gift cards are available at face value. See <a href="/offers/">gift cards and prepaid</a>.</p>
"""),
    faqs=[
        ("How much is a couples massage at VĀNA?", "The Couples Signature is ₹6,500 for 90 minutes, for both of you, including the private steam."),
        ("Can we have different pressures?", "Yes. You each have your own therapist, and each of you answers the intake questions separately."),
        ("Does the couples suite have a steam room?", "Yes, the suite has its own private steam and shower, and the Couples Signature includes 15 minutes in it."),
        ("Can I book the couples suite for an anniversary or birthday?", "Of course — tell us when you book so we can prepare the room."),
        ("How far ahead should we book?", "The couples suite is the one room we hold back, and evenings fill first. A few days ahead is safest for Friday to Sunday."),
    ],
    related=["massage-kakkanad", "facials-body-care", "offers"],
    book_msg="Hi, we'd like to book the couples suite at VĀNA.",
    cta_title="Book the couples suite",
))

PAGES.append(dict(
    slug="facials-body-care",
    title="Facials, Body Scrub & Body Wrap in Kakkanad — VĀNA Wellness Spa",
    description="Facials from ₹2,300, body scrubs and wraps from ₹2,200, and de-tan in Kakkanad, Kochi. Private rooms at VĀNA Wellness Spa, near Infopark.",
    crumb="Facials, scrubs &amp; wraps",
    card_title="Facials, scrubs &amp; wraps", card_text="Three facials, a forest scrub, a cocoon wrap and de-tan.", card_price="From ₹1,200",
    eyebrow="Skin &amp; Body · Kakkanad",
    h1="Facials, body scrubs &amp; wraps in Kakkanad",
    lede="Face, then body. Three facials for three kinds of tired skin, a full-body scrub with natural grains and warm oil, a nourishing cocoon wrap — or both, back to back.",
    facts=[("From ₹2,300", "Facials"), (inr(2200), "Scrub or wrap"), (inr(3300), "Scrub &amp; Cocoon")],
    image="/assets/img/details-oils.jpg", alt="Oils and linens prepared for a body treatment at VĀNA Wellness Spa, Kakkanad",
    service=dict(name="Facials and body treatments", type="Facial and body treatments", keys=["facial_deep", "facial_hyd", "facial_sig", "scrub", "wrap", "scrub_wrap", "detan"]),
    body=section("""
<h2>Facials</h2>
""" + prices(row("facial_deep"), row("facial_hyd"), row("facial_sig")) + """
<p><strong>Which facial?</strong> Oily or congested skin: Deep Cleanse. Dry, tight or dehydrated skin — common after air-conditioned offices: Hydrating. Want the full treatment, including a face massage: VĀNA Signature.</p>
<h2>Body scrub &amp; wrap</h2>
""" + prices(row("scrub"), row("wrap"), row("scrub_wrap"), row("detan")) + """
<h2>Combine with a massage</h2>
""" + prices(*[combo_row(k) for k in COMBOS], note=COMBO_NOTE) + """
<h2>Good to know</h2>
<ul>
<li>Tell us about skin sensitivities, allergies, recent sunburn or recent cosmetic procedures before your treatment.</li>
<li>After a scrub, skip shaving and hot sun for the rest of the day.</li>
<li>Every treatment room has a private bath, so you can shower after a scrub or wrap.</li>
</ul>
"""),
    faqs=[
        ("How much is a facial at VĀNA in Kakkanad?", "The Deep Cleanse Facial (45 min) and Hydrating Facial (60 min) are ₹2,300 each; the VĀNA Signature Facial (60 min) is ₹2,500."),
        ("What is a body wrap?", "A nourishing full-body treatment: the skin is covered and wrapped, then left to rest while it hydrates. Forty-five quiet minutes, and a private bath to shower afterwards."),
        ("Is there a facial pack?", "Yes — Glow Five, five VĀNA Signature Facials for ₹11,000, valid 6 months. See <a href=\"/offers/\">offers and prepaid</a>."),
    ],
    related=["manicure-pedicure-kakkanad", "massage-kakkanad", "couples-spa-kakkanad"],
    book_msg="Hi, I'd like to book a facial / body treatment at VĀNA.",
))

PAGES.append(dict(
    slug="manicure-pedicure-kakkanad",
    title="Manicure & Pedicure in Kakkanad — VĀNA Wellness Spa, Athani",
    description="Manicure and pedicure in Kakkanad, Kochi: Classic Manicure ₹1,400, Classic Pedicure ₹1,600, or both in 90 minutes for ₹2,800. Near Infopark.",
    crumb="Manicure &amp; pedicure",
    card_title="Manicure &amp; pedicure", card_text="Classic and luxury, or both in 90 minutes.", card_price="From ₹1,400",
    eyebrow="Hands &amp; Feet · Kakkanad",
    h1="Manicure &amp; pedicure in Kakkanad",
    lede="Hands and feet, done unhurriedly in a spa rather than a salon chair. Classic for upkeep, Luxury for when they've earned it — or both together in ninety minutes.",
    facts=[(inr(1400), "Classic manicure"), (inr(1600), "Classic pedicure"), (inr(2800), "Both, 90 min")],
    image="/assets/img/balcony-lounge.jpg", alt="The green-view lounge at VĀNA Wellness Spa, Kakkanad",
    service=dict(name="Manicure and pedicure", type="Manicure and pedicure", keys=["mani", "mani_lux", "pedi", "pedi_lux", "mani_pedi"]),
    body=section("""
<h2>Prices</h2>
""" + prices(row("mani"), row("mani_lux"), row("pedi"), row("pedi_lux"), row("mani_pedi"), row("reflexology")) + """
<h2>Classic or Luxury?</h2>
<p>Classic is the 45-minute essential for regular upkeep. Luxury gives you an extra fifteen minutes of care, for hands and feet that need more than a tidy-up.</p>
<h2>Regulars</h2>
<p>Hands &amp; Feet Five — five Manicure &amp; Pedicure sessions — is ₹12,500, valid 6 months. See <a href="/offers/">prepaid packs</a>.</p>
"""),
    faqs=[
        ("How much is a manicure and pedicure at VĀNA?", "Classic Manicure ₹1,400, Classic Pedicure ₹1,600, Luxury Manicure ₹2,000, Luxury Pedicure ₹2,300, or Manicure &amp; Pedicure together (90 minutes) for ₹2,800."),
        ("Can I combine a pedicure with a massage?", "Yes. Ask us to book your massage and pedicure back to back; each is charged at its menu price."),
    ],
    related=["facials-body-care", "massage-kakkanad", "offers"],
    book_msg="Hi, I'd like to book a manicure / pedicure at VĀNA.",
))

PAGES.append(dict(
    slug="spa-near-infopark",
    title="Spa near Infopark, Kochi — Evening Massage in Kakkanad | VĀNA",
    description="A wellness spa minutes from Infopark and SmartCity, Kochi. 30-minute resets from ₹1,000, massages from ₹2,500. Open daily until 9–9:30 PM.",
    crumb="Spa near Infopark",
    card_title="Spa near Infopark", card_text="After-work massage, open until 9:30 PM.", card_price="From ₹1,000",
    eyebrow="After work · Near Infopark &amp; SmartCity",
    h1="A spa near Infopark, open into the evening",
    lede="VĀNA is in Athani, Kakkanad — a few minutes from Infopark and SmartCity, with parking on site. We're open every day until 9 PM, and until 9:30 PM Friday to Sunday, so the detour home is short and the evening is still yours.",
    facts=[("Until 9:30 PM", "Fri – Sun"), ("From ₹1,000", "30-min express"), ("On site", "Parking")],
    image="/assets/img/hero-reception.jpg", alt="The reception at VĀNA Wellness Spa in Athani, Kakkanad, near Infopark",
    service=dict(name="After-work massage near Infopark", type="Massage therapy", keys=["nbs", "head", "reflexology", "deep"]),
    body=section("""
<h2>Built for the Infopark evening</h2>
<p>Most of our guests work in Infopark, SmartCity or around Kakkanad. We shaped the menu around what a day at a desk leaves behind: tight shoulders, a stiff neck, a lower back that aches by six, eyes that need to close.</p>
<h2>30–45 minute resets</h2>
<p>When you have an hour, not an evening.</p>
""" + prices(row("nbs"), row("head"), row("reflexology"), row("foot_head"), row("back_head"), row("steam")) + """
<h2>When you have the whole evening</h2>
""" + prices(row("deep", "/deep-tissue-massage-kakkanad/"), row("swedish", "/swedish-massage-kakkanad/"), combo_row("combo_facial"), note=COMBO_NOTE) + """
<p>The last session begins 90 minutes before close — so a 90-minute massage can start at 7:30 PM Monday to Thursday, and 8 PM Friday to Sunday.</p>
<h2>Timing tips</h2>
<ul>
<li><strong>Book in the afternoon</strong> on WhatsApp for the same evening; 6–8 PM goes first.</li>
<li><strong>Weekday afternoons are quieter.</strong> The Afternoon membership (₹2,000 a month) is one 60-minute Restore massage on weekdays, 11 AM – 4 PM.</li>
<li><strong>Come straight from work.</strong> Every room has a private bath; steam &amp; shower is included with Deep Tissue and Sports.</li>
</ul>
<p>Read more: <a href="/journal/massage-for-neck-and-shoulder-tension-desk-work/">massage for neck and shoulder tension from desk work</a>.</p>
"""),
    faqs=[
        ("How far is VĀNA from Infopark?", "A few minutes' drive. We're at E Tower, Kollamkudimugal Road, Athani, Kakkanad. <a href=\"" + MAPS_URL + "\" target=\"_blank\" rel=\"noopener\">Open in Google Maps</a> for directions from your building."),
        ("What time do you close?", "9 PM Monday to Thursday and 9:30 PM Friday to Sunday. The last session starts 90 minutes before closing."),
        ("Is there parking?", "Yes, parking is on site."),
        ("Do you offer corporate or team bookings?", "Message us on WhatsApp with what you have in mind and we'll work something out."),
    ],
    related=["deep-tissue-massage-kakkanad", "massage-kakkanad", "offers"],
    book_msg="Hi, I'd like to book an evening session at VĀNA.",
))

PAGES.append(dict(
    slug="offers",
    title="Spa Offers, Memberships & Gift Cards — VĀNA Wellness Spa, Kakkanad",
    description="Massage combos from ₹4,200, memberships from ₹2,000 a month, prepaid tiers and gift cards at VĀNA Wellness Spa, Kakkanad, Kochi.",
    crumb="Offers &amp; memberships",
    card_title="Offers &amp; memberships", card_text="Memberships, prepaid packs and gift cards.", card_price="From ₹2,000 / month",
    eyebrow="Offers · Memberships · Gift cards",
    h1="Offers, memberships &amp; gift cards",
    lede="Memberships and prepaid tiers are the kindest way to make VĀNA a habit — and gift cards are always at face value.",
    facts=[("₹2,000", "Memberships from / month"), ("Up to 43%", "Extra prepaid value"), ("Any amount", "Gift cards at face value")],
    image="/assets/img/brand-wall.jpg", alt="The VĀNA Wellness Spa name on a sunlit plaster wall",
    cta2="See memberships", cta2_url="#memberships",
    body=section("""
<h2 id="combos">Massage combos</h2>
""" + prices(*[combo_row(k) for k in COMBOS], note=COMBO_NOTE) + """
<h2 id="memberships">Memberships · choose your rhythm</h2>
<div class="prices">
<div class="price-row"><span class="nm">The Monthly</span><span class="pr">₹2,300 / month</span><span class="ds">One 60-minute Restore massage every month — Swedish, Aromatherapy or Balinese. Steam &amp; Shower included, 10% off anything extra that month, priority on evening slots, one month of rollover.</span></div>
<div class="price-row"><span class="nm">The Monthly Deep</span><span class="pr">₹2,500 / month</span><span class="ds">The same rhythm, for Deep Tissue or Sports Recovery.</span></div>
<div class="price-row"><span class="nm">Twice</span><span class="pr">₹4,600 / month</span><span class="ds">Two 60-minute Restore massages a month, for those who'd rather not wait a whole month.</span></div>
<div class="price-row"><span class="nm">The Afternoon</span><span class="pr">₹2,000 / month</span><span class="ds">One 60-minute Restore massage a month, weekdays 11 AM – 4 PM. The quiet hours, kept for you.</span></div>
</div>
<p class="price-note">Six-month term, renewing monthly. Unused sessions roll over one month. Upgrades pay the menu difference.</p>

<h2 id="prepaid">Prepaid · set aside, for later</h2>
<div class="prices">
<div class="price-row"><span class="nm">Bronze</span><span class="pr">Pay ₹10,000</span><span class="ds">Services worth ₹11,750.</span></div>
<div class="price-row"><span class="nm">Silver</span><span class="pr">Pay ₹20,000</span><span class="ds">Services worth ₹25,000.</span></div>
<div class="price-row"><span class="nm">Gold</span><span class="pr">Pay ₹35,000</span><span class="ds">Services worth ₹46,500.</span></div>
<div class="price-row"><span class="nm">Platinum</span><span class="pr">Pay ₹50,000</span><span class="ds">Services worth ₹71,500.</span></div>
<div class="price-row"><span class="nm">Restore Five · Ten</span><span class="pr">₹11,500 · ₹22,500</span><span class="ds">Five or ten 60-minute Restore massages. Five is valid 6 months and shareable with one named person; ten is valid 12 months.</span></div>
<div class="price-row"><span class="nm">Deep Five · Ten</span><span class="pr">₹12,500 · ₹24,500</span><span class="ds">Five or ten Deep Tissue or Sports Recovery sessions, steam included.</span></div>
<div class="price-row"><span class="nm">Reset Pass</span><span class="pr">₹13,500</span><span class="ds">Ten 30-minute Express sessions, for the evenings that need one. Valid 6 months.</span></div>
<div class="price-row"><span class="nm">Together</span><span class="pr">₹15,500</span><span class="ds">Three Couples sessions in the couples suite, steam included. Valid 6 months.</span></div>
<div class="price-row"><span class="nm">Glow Five · Hands &amp; Feet Five</span><span class="pr">₹11,000 · ₹12,500</span><span class="ds">Five Signature Facials, or five Manicure &amp; Pedicure sessions. Valid 6 months.</span></div>
</div>
<p class="price-note">Prepaid value and packs are non-refundable and valid 12 months (packs as shown), redeemable against any treatment. Not combinable with other offers.</p>

<h2 id="gift">Gift cards</h2>
<p>Any amount, any treatment, always at face value. Message us on WhatsApp with the amount and the name to put on it, and we'll arrange it.</p>
""", sid="details"),
    faqs=[
        ("What massage is included in the combos?", COMBO_NOTE),
        ("Can I share a membership?", "Memberships are personal. The Restore Five pack can be shared with one named person."),
        ("Do you sell gift cards?", "Yes — any amount, at face value. Message us on WhatsApp to arrange one."),
    ],
    related=["massage-kakkanad", "couples-spa-kakkanad", "deep-tissue-massage-kakkanad"],
    book_msg="Hi, I'd like to ask about VĀNA's offers and memberships.",
    cta_title="Ask about a membership",
    cta_text="Message us on WhatsApp and tell us how often you'd like to come — we'll suggest the membership or pack that suits you.",
))

PAGES.append(dict(
    slug="aromatherapy-massage-kakkanad",
    title="Aromatherapy Massage in Kakkanad — VĀNA Wellness Spa, near Infopark",
    description="Aromatherapy massage in Kakkanad, Kochi: essential oils and slow, gentle strokes. 60 min ₹2,500, 90 min ₹3,200. Private rooms near Infopark.",
    crumb="Aromatherapy massage", crumbs=[("Massage", SITE + "/massage-kakkanad/")],
    card_title="Aromatherapy massage", card_text="Essential oils, slow and gentle. The softest landing.", card_price=price_range("aroma"),
    eyebrow="Aromatherapy Calm · Aromatherapy massage",
    h1="Aromatherapy massage in Kakkanad",
    lede="Aromatherapy Calm is the gentlest massage on our menu: essential oils and slow, unhurried strokes that quiet a busy mind. For the weeks when you need rest more than you need knots worked out.",
    facts=[(inr(2500), "60 minutes"), (inr(3200), "90 minutes"), ("Gentle", "Slow, soft pressure")],
    image="/assets/img/details-oils.jpg", alt="Essential oils and warm linen prepared for an aromatherapy massage at VĀNA Wellness Spa, Kakkanad",
    service=dict(name="Aromatherapy Calm — Aromatherapy massage", type="Aromatherapy massage", keys=["aroma"]),
    body=section("""
<h2>What aromatherapy massage is</h2>
<p>An aromatherapy massage pairs a full-body massage with essential oils blended into the massage oil. The strokes are slower and lighter than a Swedish massage, and the pace is deliberately unhurried — the point is to let the nervous system settle, not to work hard into the muscles.</p>
<p>If you'd like a little more pressure and movement, <a href="/swedish-massage-kakkanad/">Swedish Restore</a> is the closer cousin. If you have a specific knot to deal with, <a href="/deep-tissue-massage-kakkanad/">deep tissue</a> is the better choice.</p>
<h2>Price</h2>
""" + prices(row("aroma")) + """
<h2>Who it's for</h2>
<ul>
<li>Stress, a busy mind, a week that won't switch off</li>
<li>Poor sleep — it suits an evening session</li>
<li>You find firm pressure uncomfortable</li>
<li>A gentle first massage</li>
</ul>
<p class="note">Tell us about pregnancy, allergies, sensitive skin or anything else that matters when you book, so your therapist can plan the session and the oils around you.</p>
<h2>What happens in your session</h2>
""" + HOW_IT_WORKS + """
<h2>60 or 90 minutes?</h2>
<p>Sixty minutes covers the back, legs, arms and shoulders. Ninety leaves room for the neck, scalp and feet, and for the slowness that makes an aromatherapy massage work — for ₹700 more. Add a private 15-minute Steam &amp; Shower for ₹500.</p>
"""),
    faqs=[
        ("How much is an aromatherapy massage at VĀNA?", "₹2,500 for 60 minutes and ₹3,200 for 90 minutes. Every price is the full price."),
        ("Aromatherapy or Swedish massage?", "Both are full-body and relaxing. Aromatherapy Calm is slower and gentler, with essential oils; Swedish Restore is a little firmer and more active."),
        ("Is aromatherapy massage good for sleep?", "It's designed to calm rather than to work deep into the muscles, which is why it suits an evening session."),
        ("Can I ask for a female therapist?", "Yes. Tell us on WhatsApp or by phone when you book and we'll arrange it."),
    ],
    related=["swedish-massage-kakkanad", "balinese-massage-kakkanad", "couples-spa-kakkanad"],
    book_msg="Hi, I'd like to book an Aromatherapy massage at VĀNA.",
))

PAGES.append(dict(
    slug="four-hands-massage-kakkanad",
    title="Four Hands Massage in Kakkanad — VĀNA Wellness Spa, near Infopark",
    description="Four hands massage in Kakkanad, Kochi: two therapists, one synchronised rhythm. 60 min ₹4,800, 90 min ₹5,800. Private rooms near Infopark.",
    crumb="Four hands massage", crumbs=[("Massage", SITE + "/massage-kakkanad/")],
    card_title="Four hands massage", card_text="Two therapists, one synchronised rhythm.", card_price=price_range("fourhands"),
    eyebrow="Four Hands · Four hands massage",
    h1="Four hands massage in Kakkanad",
    lede="Two therapists, one synchronised rhythm. With four hands working at once, your mind can't follow any single one of them — so it stops trying. Our most indulgent hour.",
    facts=[(inr(4800), "60 minutes"), (inr(5800), "90 minutes"), ("2 therapists", "Working together")],
    image="/assets/img/treatment-room.jpg", alt="A private treatment room with its own bath at VĀNA Wellness Spa, Kakkanad",
    service=dict(name="Four Hands — Four hands massage", type="Four hands massage", keys=["fourhands"]),
    body=section("""
<h2>What a four hands massage is</h2>
<p>In a four hands massage, two therapists work on you at the same time, mirroring each other's strokes — both shoulders at once, both legs at once. The effect is hard to describe until you've had it: the body gets twice the attention, and the mind lets go because there's too much to keep track of.</p>
<p>Pressure is adjustable, from gentle to firm. Tell us what you'd like when you book and your therapists will agree a sequence before you arrive.</p>
<h2>Price</h2>
""" + prices(row("fourhands")) + """
<h2>Who it's for</h2>
<ul>
<li>A birthday, an anniversary, a promotion — an hour that should feel like an occasion</li>
<li>Regular massage guests who want something different</li>
<li>A gift — see <a href="/offers/">gift cards</a></li>
</ul>
<p>Booking for two people side by side instead? That's the <a href="/couples-spa-kakkanad/">couples suite</a>.</p>
<h2>What happens in your session</h2>
""" + HOW_IT_WORKS + """
<h2>Book a little ahead</h2>
<p>Because a four hands massage needs two therapists free at the same time, it helps to message us a day or two in advance — especially for evenings and weekends.</p>
"""),
    faqs=[
        ("How much is a four hands massage at VĀNA?", "₹4,800 for 60 minutes and ₹5,800 for 90 minutes."),
        ("What is a four hands massage?", "Two therapists massage you at the same time, in mirrored, synchronised strokes. It's a full-body massage with twice the hands."),
        ("Do I need to book in advance?", "It's best to message us a day or two ahead, since we need two therapists free at the same time."),
        ("Can I choose the pressure?", "Yes — anywhere from gentle to firm. Tell us when you book and your therapists will adjust during the session too."),
    ],
    related=["couples-spa-kakkanad", "massage-kakkanad", "offers"],
    book_msg="Hi, I'd like to book a Four Hands massage at VĀNA.",
))

PAGES.append(dict(
    slug="foot-reflexology-kakkanad",
    title="Foot Reflexology & Foot Massage in Kakkanad — VĀNA Wellness Spa",
    description="Foot reflexology in Kakkanad, Kochi: pressure-point work for tired feet and lower legs. 40 min, ₹1,400. Near Infopark, open every day.",
    crumb="Foot reflexology", crumbs=[("Massage", SITE + "/massage-kakkanad/")],
    card_title="Foot reflexology", card_text="A quiet reset for tired feet.", card_price="₹1,400 · 40 min",
    eyebrow="Reflexology &amp; Foot Restore · Foot reflexology",
    h1="Foot reflexology in Kakkanad",
    lede="Pressure-point work for tired feet and lower legs — a quiet reset on our menu. Forty minutes after a long day on your feet, or a long day at a desk, and you walk out lighter.",
    facts=[(inr(1400), "40 minutes"), ("Feet &amp; calves", "Focused work")],
    image="/assets/img/balcony-lounge.jpg", alt="The green-view lounge at VĀNA Wellness Spa, Athani, Kakkanad",
    service=dict(name="Reflexology &amp; Foot Restore — Foot reflexology", type="Foot reflexology", keys=["reflexology"]),
    body=section("""
<h2>What foot reflexology is</h2>
<p>Reflexology uses firm thumb and finger pressure on specific points of the feet, combined with massage of the feet, ankles and lower legs. It's one of the most relaxing things you can do in forty minutes, and you stay fully clothed apart from your feet.</p>
<h2>Prices</h2>
""" + prices(row("reflexology"), row("foot_head")) + """
<h2>Who it's for</h2>
<ul>
<li>Long days standing or walking</li>
<li>Heavy, tired legs after travel</li>
<li>An evening reset when you don't have time for a full massage</li>
<li>Your first visit, if a full-body massage feels like a lot</li>
</ul>
<p class="note">Tell us about any foot injuries, diabetes, circulation problems or pregnancy when you book.</p>
<h2>Make it longer</h2>
<p>Pair your feet with a head massage (<em>Foot &amp; Head</em>, 60 min, ₹2,200).</p>
<h2>How it works</h2>
""" + HOW_IT_WORKS),
    faqs=[
        ("How much is foot reflexology at VĀNA?", "₹1,400 for 40 minutes."),
        ("Do I need to undress for reflexology?", "No. Reflexology only needs your feet and lower legs, so you stay clothed."),
        ("Can I combine a foot massage with something else?", "Yes. Foot &amp; Head is ₹2,200 for 60 minutes."),
    ],
    related=["head-neck-shoulder-massage-kakkanad", "manicure-pedicure-kakkanad", "massage-kakkanad"],
    book_msg="Hi, I'd like to book a Foot Reflexology session at VĀNA.",
))

PAGES.append(dict(
    slug="head-neck-shoulder-massage-kakkanad",
    title="Head, Neck & Shoulder Massage in Kakkanad — VĀNA, near Infopark",
    description="Head, neck, back and shoulder massage in Kakkanad, minutes from Infopark, Kochi. 30-minute express sessions from ₹1,000. Open every day.",
    crumb="Head, neck &amp; shoulder massage", crumbs=[("Massage", SITE + "/massage-kakkanad/")],
    card_title="Head, neck &amp; shoulders", card_text="Express resets for screen-and-commute tension.", card_price="From " + inr(1000),
    eyebrow="Express · Head, neck &amp; shoulders",
    h1="Head, neck &amp; shoulder massage in Kakkanad",
    lede="Straight to the tension a day at a screen leaves behind — the neck, the upper back, the shoulders, the scalp. Thirty or forty-five minutes on your way home from Infopark, and the evening feels different.",
    facts=[(inr(1000), "Head &amp; Scalp · 30 min"), (inr(1500), "Neck, Back &amp; Shoulders · 30 min"), (inr(2200), "Back &amp; Head · 60 min")],
    image="/assets/img/massage.jpg", alt="A massage in a warm, low-lit treatment room at VĀNA Wellness Spa, Kakkanad",
    service=dict(name="Head, neck &amp; shoulder massage", type="Back and shoulder massage", keys=["nbs", "head", "back_head"]),
    body=section("""
<h2>Two short treatments, one simple idea</h2>
<p><strong>Neck, Back &amp; Shoulders</strong> works the areas that carry screen and commute tension — the neck, the upper back and the tops of the shoulders. <strong>Head &amp; Scalp</strong> is a focused head, scalp and neck reset: the fastest way to put down a long day. Choose one, or book both together.</p>
<h2>Prices</h2>
""" + prices(row("nbs"), row("head"), row("back_head")) + """
<h2>Who it's for</h2>
<ul>
<li>Laptop neck, tight shoulders, tension headaches at the end of the day</li>
<li>Evenings when you don't have time for a full massage</li>
<li>A lunch-break or after-work reset near Infopark and SmartCity</li>
</ul>
<p>If the knots have been there for months, a full <a href="/deep-tissue-massage-kakkanad/">deep tissue massage</a> will reach them better. Our note on <a href="/journal/massage-for-neck-and-shoulder-tension-desk-work/">massage for desk tension</a> explains how to choose.</p>
<h2>How it works</h2>
""" + HOW_IT_WORKS),
    faqs=[
        ("How much is a head massage at VĀNA?", "Head &amp; Scalp is ₹1,000 for 30 minutes. Neck, Back &amp; Shoulders is ₹1,500 for 30 minutes and ₹1,800 for 45. Back &amp; Head together is ₹2,200 for 60 minutes."),
        ("Can I combine back and head massage?", "Back &amp; Head is ₹2,200 for 60 minutes."),
        ("Can I come straight from work?", "Yes. We're open into the evening every day and a few minutes from Infopark and SmartCity. The last session begins 90 minutes before closing."),
    ],
    related=["deep-tissue-massage-kakkanad", "foot-reflexology-kakkanad", "spa-near-infopark"],
    book_msg="Hi, I'd like to book a Head, Neck & Shoulder session at VĀNA.",
))

PAGES.append(dict(
    slug="spa-prices-kakkanad",
    title="Spa Prices in Kakkanad, Kochi — Full VĀNA Price List",
    description="VĀNA Wellness Spa price list, Kakkanad: massages from ₹2,500, express from ₹1,000, couples ₹6,500 for two, facials from ₹2,300.",
    crumb="Price list",
    card_title="Full price list", card_text="Every treatment and combo, with full prices.", card_price="From ₹1,000",
    eyebrow="Prices · Every treatment",
    h1="Spa prices at VĀNA, Kakkanad",
    lede="Every treatment we offer, with its full price. No hidden extras and no inflated price to discount from — what's written is what you pay.",
    facts=[("From ₹2,500", "60-minute massage"), ("From ₹1,000", "Express sessions"), ("₹6,500", "Couples Signature for two")],
    image="/assets/img/hero-reception.jpg", alt="The reception at VĀNA Wellness Spa, Kakkanad — warm wood, soft light and greenery",
    cta2="See the prices", cta2_url="#details",
    body=section("""
<h2>Massage · 60 / 90 minutes</h2>
""" + prices(
        row("swedish", "/swedish-massage-kakkanad/"),
        row("aroma", "/aromatherapy-massage-kakkanad/"),
        row("balinese", "/balinese-massage-kakkanad/"),
        row("deep", "/deep-tissue-massage-kakkanad/"),
        row("sports", "/sports-massage-kakkanad/"),
        row("fourhands", "/four-hands-massage-kakkanad/"),
    ) + """
<h2>Signature &amp; couples</h2>
""" + prices(row("signature", "/couples-spa-kakkanad/"), row("couples", "/couples-spa-kakkanad/")) + """
<h2>Express · 30 to 60 minutes</h2>
""" + prices(
        row("nbs", "/head-neck-shoulder-massage-kakkanad/"),
        row("head", "/head-neck-shoulder-massage-kakkanad/"),
        row("reflexology", "/foot-reflexology-kakkanad/"),
        row("foot_head"), row("back_head"), row("detan"), row("steam"),
    ) + """
<h2>Face &amp; body</h2>
""" + prices(row("facial_deep", "/facials-body-care/"), row("facial_hyd", "/facials-body-care/"), row("facial_sig", "/facials-body-care/"),
             row("scrub", "/facials-body-care/"), row("wrap", "/facials-body-care/"), row("scrub_wrap", "/facials-body-care/")) + """
<h2>Hands &amp; feet</h2>
""" + prices(row("mani", "/manicure-pedicure-kakkanad/"), row("mani_lux", "/manicure-pedicure-kakkanad/"), row("pedi", "/manicure-pedicure-kakkanad/"),
             row("pedi_lux", "/manicure-pedicure-kakkanad/"), row("mani_pedi", "/manicure-pedicure-kakkanad/")) + """
<h2 id="combos">Combos</h2>
""" + prices(*[combo_row(k) for k in COMBOS], note=COMBO_NOTE) + """
<p>Coming regularly? <a href="/offers/">Memberships and prepaid packs</a> bring the price down. Prefer a printable copy? <a href="/assets/vana-treatment-menu.pdf" target="_blank" rel="noopener">Download the menu (PDF)</a>.</p>
"""),
    faqs=[
        ("How much does a spa massage cost in Kakkanad at VĀNA?", "A 60-minute full-body massage is ₹2,500–3,000 and 90 minutes is ₹3,200–3,500, depending on the style. Express sessions start at ₹1,000."),
        ("How much is a couples massage?", "The Couples Signature — scrub, massage and a private steam, side by side in the couples suite — is ₹6,500 for 90 minutes, for two."),
        ("Are there any extra charges?", "No. Every price shown is the full price. A private Steam &amp; Shower is an optional ₹500 add-on, and is included with Deep Tissue, Sports and the Signature."),
        ("How can I pay?", "Cash, UPI, and credit or debit cards."),
    ],
    related=["massage-kakkanad", "couples-spa-kakkanad", "offers"],
    book_msg="Hi, I'd like to book a session at VĀNA.",
))

# ── Journal ──────────────────────────────────────────────────────────────────
PAGES.append(dict(
    slug="journal/swedish-vs-deep-tissue-massage",
    title="Swedish vs Deep Tissue Massage: Which to Choose? | VĀNA",
    description="Swedish or deep tissue massage? How they differ in pressure, pace and purpose, who each one suits, and how to choose between them.",
    crumb="Swedish vs deep tissue", crumbs=[("Journal", SITE + "/journal/")],
    card_title="Swedish vs deep tissue massage", card_text="Which should you choose? Pressure, pace and purpose compared.", card_price="Read the guide",
    eyebrow="Journal · Choosing a massage",
    h1="Swedish vs deep tissue massage: which should you choose?",
    lede="It's the question we hear most on WhatsApp. The short answer: Swedish is for letting go, deep tissue is for a specific knot. Here's the longer one.",
    image="/assets/img/massage.jpg", alt="A massage session at VĀNA Wellness Spa, Kakkanad",
    article="2026-09-25", cta2="Compare side by side", cta2_url="#details",
    body=section("""
<h2>At a glance</h2>
<div class="table-scroll"><table class="compare">
<tr><th></th><th>Swedish massage</th><th>Deep tissue massage</th></tr>
<tr><td>Goal</td><td>Whole-body relaxation, circulation, rest</td><td>Release chronic tension in specific areas</td></tr>
<tr><td>Pressure</td><td>Light to firm — your choice</td><td>Firm, built up slowly</td></tr>
<tr><td>Pace</td><td>Flowing, rhythmic</td><td>Slow, sustained</td></tr>
<tr><td>Coverage</td><td>Whole body, evenly</td><td>Fewer areas, worked longer</td></tr>
<tr><td>Feels like</td><td>Soothing throughout</td><td>Intense in places, never sharp</td></tr>
<tr><td>Next day</td><td>Loose and rested</td><td>Can be a little tender, then easier</td></tr>
<tr><td>At VĀNA</td><td>Swedish Restore · 60 min ₹2,500 · 90 min ₹3,200</td><td>Deep Tissue Release · 60 min ₹2,800 · 90 min ₹3,500, steam included</td></tr>
</table></div>

<h2>What Swedish massage is for</h2>
<p>Swedish massage uses long gliding strokes, kneading and gentle rhythmic movement across the whole body. It's the massage most people picture, and the best place to start if you're new to massage or mostly want to switch off. The pressure can be surprisingly firm if you ask — Swedish doesn't have to mean light.</p>
<p><a href="/swedish-massage-kakkanad/">More about Swedish Restore →</a></p>

<h2>What deep tissue massage is for</h2>
<p>Deep tissue massage slows everything down. The therapist sinks gradually into the deeper layers of muscle using forearms, knuckles and thumbs, and stays on one area long enough for it to let go. It's for the knot under your shoulder blade, the neck that clicks when you turn, the lower back that aches by evening.</p>
<p><a href="/deep-tissue-massage-kakkanad/">More about Deep Tissue Release →</a></p>

<h2>How to choose</h2>
<ul>
<li><strong>Choose Swedish</strong> if it's your first massage, you're stressed or tired rather than sore, or you want to leave feeling light.</li>
<li><strong>Choose deep tissue</strong> if you can point to where it hurts, a lighter massage hasn't lasted, or you spend most of the day at a desk.</li>
<li><strong>Choose neither, yet,</strong> if you have a recent injury, numbness or tingling, or pain that spreads — see a doctor or physiotherapist first.</li>
</ul>
<p>There's a middle path too. <a href="/balinese-massage-kakkanad/">Balinese Harmony</a> is firmer and more active than Swedish but still covers the whole body. And if you train, <a href="/sports-massage-kakkanad/">Sports Recovery</a> is built around the muscles you use.</p>

<h2>Common myths</h2>
<p><strong>"Deep tissue has to hurt to work."</strong> It doesn't. If you're holding your breath or tensing against the pressure, the muscle is fighting back and the session is less effective. Intense is fine; sharp is not.</p>
<p><strong>"Swedish is just a relaxing massage."</strong> Relaxation is the point, but a good Swedish massage still loosens stiff muscles and improves how you feel for days.</p>
<p><strong>"You have to pick one forever."</strong> Many regulars alternate — deep tissue when something's flared up, Swedish when they need rest.</p>

<h2>Still unsure?</h2>
<p>Tell us what's bothering you when you book. The day before, we'll send three short questions on WhatsApp — what hurts, what you're hoping for, what to avoid — and your therapist will shape the session around your answers either way.</p>
"""),
    faqs=[
        ("Is deep tissue massage better than Swedish?", "Neither is better — they do different jobs. Swedish is best for relaxation and general stiffness; deep tissue for specific, long-standing tension."),
        ("Which is better for a first massage?", "Swedish, usually. Your therapist can make it firmer if you'd like."),
        ("Which is better for back pain from sitting?", "Deep tissue, if the tension has built up over weeks or months. For a quick reset, try a 30 or 45-minute Neck, Back &amp; Shoulders session."),
    ],
    related=["deep-tissue-massage-kakkanad", "swedish-massage-kakkanad", "journal/massage-for-neck-and-shoulder-tension-desk-work"],
    book_msg="Hi, I'd like help choosing a massage at VĀNA.",
))

PAGES.append(dict(
    slug="journal/massage-for-neck-and-shoulder-tension-desk-work",
    title="Massage for Desk-Work Neck & Shoulder Tension | VĀNA",
    description="Why desk work tightens your neck, shoulders and upper back, which massage helps, how often to come, and three small habits between sessions.",
    crumb="Desk tension", crumbs=[("Journal", SITE + "/journal/")],
    card_title="Massage for desk tension", card_text="Neck, shoulders and upper back — what helps and how often.", card_price="Read the guide",
    eyebrow="Journal · Desk shoulders",
    h1="Massage for neck and shoulder tension from desk work",
    lede="Laptop neck, Infopark shoulders, the ache between your shoulder blades by six o'clock. Here's why it happens, what massage can do about it, and what it can't.",
    image="/assets/img/treatment-room.jpg", alt="A private treatment room at VĀNA Wellness Spa, near Infopark, Kakkanad",
    article="2026-09-25", cta2="What helps", cta2_url="#details",
    body=section("""
<h2>Why desks do this</h2>
<p>Hours at a screen pull the head forward and round the shoulders. The muscles at the back of the neck and between the shoulder blades hold that position all day, while the chest muscles shorten. By evening, the overworked muscles feel tight and tender — and some develop the familiar knots you can press on and feel.</p>
<p>A long commute, a heavy laptop bag and a phone checked with your chin down don't help.</p>

<h2>What massage can do</h2>
<p>Massage can ease muscle tension, help you notice and drop the shoulders you've been holding up, and make it easier to move and sit well afterwards. Most people also sleep better that night. It works best as part of a rhythm, not a one-off rescue.</p>

<h2>Which session to book</h2>
<ul>
<li><strong>A quick reset after work:</strong> <em>Neck, Back &amp; Shoulders</em>, 30 min ₹1,500 or 45 min ₹1,800.</li>
<li><strong>Tension and a headache-y head:</strong> <em>Back &amp; Head</em> — 60 minutes, ₹2,200.</li>
<li><strong>Long-standing knots:</strong> <a href="/deep-tissue-massage-kakkanad/">Deep Tissue Release</a>, 60 min ₹2,800 or 90 min ₹3,500, with steam and shower.</li>
<li><strong>Tired all over, not just sore:</strong> <a href="/swedish-massage-kakkanad/">Swedish Restore</a>.</li>
</ul>

<h2>How often?</h2>
<p>If the tension has built over months, two sessions a couple of weeks apart, then every three to four weeks, is a sensible rhythm for many people. The Monthly Deep membership (₹2,500 a month) and the Reset Pass (ten 30-minute Express sessions, ₹13,500) are made for exactly this — see <a href="/offers/">memberships</a>.</p>

<h2>Three small habits between sessions</h2>
<ol>
<li><strong>Raise the screen.</strong> The top of the screen at about eye level, so your head sits over your shoulders.</li>
<li><strong>Move every 45 minutes.</strong> Stand, roll the shoulders back and down five times, look out of a window.</li>
<li><strong>Chin tucks.</strong> Gently draw the chin back — making a double chin — hold for five seconds, ten times. It undoes the forward-head position.</li>
</ol>
<p>Your follow-up note after each VĀNA session will suggest what to carry forward for your own body.</p>

<h2>When to see a doctor first</h2>
<p>Massage is not a substitute for medical care. Numbness, tingling or weakness in the arms or hands, pain that spreads, headaches that are new or severe, or pain after a fall or accident should be checked by a doctor or physiotherapist before you book a massage.</p>

<h2>A few minutes from Infopark</h2>
<p>VĀNA is at E Tower, Athani, Kakkanad, open until 9 PM on weekdays and 9:30 PM Friday to Sunday. See <a href="/spa-near-infopark/">evening sessions near Infopark</a>.</p>
"""),
    faqs=[
        ("What's the best massage for neck and shoulder pain from sitting?", "For long-standing tension, deep tissue. For a quick after-work reset, a 30 or 45-minute Neck, Back &amp; Shoulders session."),
        ("How often should I get a massage for desk tension?", "Many people find every three to four weeks keeps it manageable once the first knots have eased."),
    ],
    related=["deep-tissue-massage-kakkanad", "spa-near-infopark", "journal/swedish-vs-deep-tissue-massage"],
    book_msg="Hi, I'd like to book a session for neck and shoulder tension at VĀNA.",
))

PAGES.append(dict(
    slug="journal/first-spa-visit-what-to-expect",
    title="Your First Spa Visit: What to Expect | VĀNA, Kakkanad",
    description="First time at a spa? What happens before, during and after a massage at VĀNA in Kakkanad, what to tell us, and which treatment to start with.",
    crumb="First visit", crumbs=[("Journal", SITE + "/journal/")],
    card_title="Your first spa visit", card_text="What happens before, during and after your massage.", card_price="Read the guide",
    eyebrow="Journal · First visit",
    h1="Your first spa visit: what to expect",
    lede="Never had a massage before, or just new to VĀNA? Here's the whole visit in order: what we ask before you come, what happens in the room, and what to do afterwards.",
    image="/assets/img/balcony-lounge.jpg", alt="The green-view lounge at VĀNA Wellness Spa, Kakkanad",
    article="2027-01-01", cta2="Step by step", cta2_url="#details",
    body=section("""
<h2>Which treatment to start with</h2>
<ul>
<li><strong>Not sure:</strong> <a href="/swedish-massage-kakkanad/">Swedish Restore</a>, 60 min ₹2,500. Long, warm strokes over the whole body. It's the one we suggest most often for a first visit.</li>
<li><strong>Just a short try:</strong> <a href="/head-neck-shoulder-massage-kakkanad/">Head &amp; Scalp</a>, 30 min ₹1,000, or Neck, Back &amp; Shoulders, 30 min ₹1,500.</li>
<li><strong>You'd rather stay dressed:</strong> <a href="/foot-reflexology-kakkanad/">Reflexology &amp; Foot Restore</a>, 40 min ₹1,400. It only needs your feet and lower legs.</li>
<li><strong>Coming as a pair:</strong> the <a href="/couples-spa-kakkanad/">Couples Signature</a>, 90 min ₹6,500 for two: a scrub, massage and private steam, side by side, with a therapist each.</li>
</ul>
<p>Torn between gentle and firm? Our guide to <a href="/journal/swedish-vs-deep-tissue-massage/">Swedish vs deep tissue</a> explains the difference.</p>

<h2>Booking</h2>
<p>Book online to see which slots are free, or message us on WhatsApp with a treatment, day and time. If you'd prefer a female therapist, say so when you book.</p>
<p>Evenings fill first. The last session begins 90 minutes before we close, so that's 7:30 PM Monday to Thursday and 8 PM Friday to Sunday.</p>

<h2>The day before: three short questions</h2>
<p>We'll ask you three things on WhatsApp: how firm you'd like the pressure, where to focus, and what to avoid. It takes about two minutes.</p>
<p>This is the moment to mention an injury, a pregnancy, an area you don't want touched, or anything your skin reacts to. Your therapist reads your answers before you arrive.</p>

<h2>When you arrive</h2>
<p>Come about ten minutes early. Parking is on site at E Tower, and reception is up one flight of stairs. There's no form to fill in, so you can sit in the lounge until your room is ready.</p>

<h2>In the room</h2>
<p>Every treatment room is private and has its own bath. There is CCTV in the common areas, and never in the rooms.</p>
<p><strong>What do I wear?</strong> For a full-body massage, undress only as far as you're comfortable. Your therapist steps out while you get ready, and you stay covered throughout, apart from the area being worked on.</p>
<p>Your therapist will check the pressure early on and adjust as you go. If you'd like it softer or firmer, or want to skip an area or stop, just say so. You don't need to make conversation, and it's fine to fall asleep.</p>

<h2>Afterwards</h2>
<p>There's a private bath if you'd like a shower. A 10-minute steam and shower is included with Deep Tissue and Sports sessions. With any other massage, you can add a private 15-minute steam and shower for ₹500.</p>
<p>You can pay by cash, UPI or card, and the price on the <a href="/spa-prices-kakkanad/">price list</a> is the full price. That evening we'll send you a short note on what was worked and what to stretch.</p>

<h2>When to ask a doctor first</h2>
<p>Massage is not a substitute for medical care. Check with your doctor before you book if you're pregnant, have had recent surgery or an injury, have a fever or a skin infection, have or have had a blood clot, or are being treated for a medical condition.</p>

<h2>Finding us</h2>
<p>VĀNA is at E Tower, Athani, Kakkanad, a few minutes from Infopark and SmartCity. We're open every day: Monday to Thursday 12 PM to 9 PM, and Friday to Sunday 11 AM to 9:30 PM.</p>
"""),
    faqs=[
        ("Which massage is best for a first visit?", "Swedish, usually. It's the one we suggest most often to first-timers, and your therapist can make it firmer if you'd like."),
        ("How early should I arrive?", "Ten minutes before your session is enough. Your therapist already has your answers, so there is no form to fill in at reception."),
        ("Can I ask for a female therapist?", "Yes. Tell us when you book and we'll arrange it."),
        ("How can I pay?", "Cash, UPI, and credit or debit cards. Every price shown is the full price."),
    ],
    related=["swedish-massage-kakkanad", "spa-prices-kakkanad", "journal/swedish-vs-deep-tissue-massage"],
    book_msg="Hi, I'd like to book my first visit to VĀNA.",
))

JOURNAL_POSTS = ["journal/first-spa-visit-what-to-expect", "journal/swedish-vs-deep-tissue-massage", "journal/massage-for-neck-and-shoulder-tension-desk-work"]

PAGE_INDEX = {p["slug"]: p for p in PAGES}


def build_journal_index():
    items = "".join('<a href="/{}/"><b>{}</b><span>{}</span></a>'.format(s, PAGE_INDEX[s]["card_title"], PAGE_INDEX[s]["description"]) for s in JOURNAL_POSTS)
    p = dict(
        slug="journal",
        title="Journal — Massage & Wellness Notes | VĀNA Wellness Spa, Kakkanad",
        description="Plain-spoken notes on massage and wellness from VĀNA Wellness Spa in Kakkanad, Kochi: choosing a massage, desk tension and more.",
        crumb="Journal",
        eyebrow="Journal",
        h1="Notes from VĀNA",
        lede="Plain-spoken guides to choosing a massage and looking after yourself between sessions — written by the people who run the spa.",
        image="/assets/img/brand-wall.jpg", alt="The VĀNA Wellness Spa name on a sunlit wall",
        cta2="Read the notes", cta2_url="#details",
        body=section('<h2>Latest</h2><div class="posts">{}</div>'.format(items)),
    )
    return p


def build_404():
    links = [("/massage-kakkanad/", "Massage"), ("/couples-spa-kakkanad/", "Couples spa"), ("/spa-prices-kakkanad/", "Prices"), ("/#visit", "Hours &amp; directions")]
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | VĀNA Wellness Spa</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/css/pages.css">
</head>
<body>
{header}
<main class="wrap nf">
  <p class="eyebrow">Page not found</p>
  <h1>This path doesn't lead anywhere</h1>
  <p class="p-lede">The page may have moved. These should get you where you were going.</p>
  <p class="nf-links">{links}</p>
  <div class="p-ctas"><a class="btn btn-primary" href="{book}" target="_blank" rel="noopener">Book online</a><a class="btn btn-dark" href="/">Go to the homepage</a></div>
</main>
{footer}
</body>
</html>
""".format(header=header(""), footer=footer(), book=BOOK_URL, links="".join('<a href="{}">{}</a>'.format(u, n) for u, n in links))


def main():
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(build_404())
    pages = PAGES + [build_journal_index()]
    for p in pages:
        out_dir = os.path.join(ROOT, p["slug"])
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(render(p))
        print("wrote /{}/".format(p["slug"]))

    urls = [("/", "1.0", "weekly")] + [("/{}/".format(p["slug"]), "0.6" if p["slug"].startswith("journal") else "0.8", "monthly") for p in pages]
    body = "".join("  <url>\n    <loc>{}{}</loc>\n    <lastmod>{}</lastmod>\n    <changefreq>{}</changefreq>\n    <priority>{}</priority>\n  </url>\n".format(SITE, u, TODAY, c, pr) for u, pr, c in urls)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")
    print("wrote sitemap.xml ({} urls)".format(len(urls)))


if __name__ == "__main__":
    main()
