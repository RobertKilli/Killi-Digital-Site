"""Builds the Norwegian and English pages from one template."""
import json
from datetime import date
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent / "public"
APP_URL = "https://ai-automation-platform-killi-digital.vercel.app"
EMAIL = "killidigital@gmail.com"

# Molde panorama: a jagged line of peaks drawn across the hero.
RANGE = (
    "M0 200 L0 150 L60 128 L95 140 L140 96 L170 118 L205 70 L232 104 L268 86 L300 120 "
    "L340 64 L362 92 L392 48 L420 88 L455 74 L490 110 L528 58 L552 80 L585 40 L612 76 "
    "L648 66 L680 104 L716 52 L742 84 L778 36 L806 78 L842 92 L880 62 L912 98 L950 70 "
    "L986 112 L1020 82 L1060 120 L1100 92 L1140 130 L1185 104 L1230 138 L1280 118 L1330 146 "
    "L1380 128 L1440 152 L1440 200 Z"
)

T = {
    "no": {
        "lang": "nb", "path": "no/", "other": "/en/", "other_label": "English",
        "title": "Killi Digital – AI-automatisering og programvareutvikling",
        "desc": "Killi Digital utvikler AI-automatisering, kundeassistenter, systemintegrasjoner, apper og nettsider for bedrifter i Norge og internasjonalt.",
        "nav": ["Tjenester", "Priser", "Prosjekter", "Kontakt"],
        "h1": "AI-automatisering og programvare for bedrifter.",
        "lead": "Killi Digital utvikler digitale løsninger som forenkler arbeidsoppgaver og kundeservice. Fra AI-assistenter og systemintegrasjoner til skreddersydde apper og nettsider.",
        "cta": "Book en gratis prat", "cta2": "Se plattformen", "demo_cta": "Prøv AI-demo",
        "mail_subject": "Gratis prat om digitale løsninger",
        "services_h": "Digitale løsninger for din bedrift",
        "services_lead": "Velg en ferdig løsning eller ta kontakt om et tilpasset prosjekt.",
        "services": [
            ("AI-automatisering", "Automatiser kundehenvendelser med en AI-assistent som svarer fra bedriftens godkjente kunnskap og sender videre det den ikke kan løse."),
            ("Systemintegrasjoner", "Få hjelp til å koble sammen systemer og automatisere arbeidsflyter. Integrasjoner planlegges og utvikles etter behov."),
            ("App- og webutvikling", "Skreddersydde apper, nettsider og digitale verktøy utviklet for bedriftens behov."),
        ],
        "chat": {
            "name": "Fjordkafeen", "sub": "Svarer vanligvis med en gang", "tag": "Eksempel",
            "q1": "Har dere glutenfritt brød?",
            "a1": "Ja. Vi baker glutenfritt brød fredag og lørdag, og du kan bestille det dagen før.",
            "src": "Kilde: Meny og allergener",
            "q2": "Kan jeg bestille bord til 8 på lørdag?",
            "a2": "Det ordner en av oss. Legg igjen navn og nummer, så ringer vi deg i morgen.",
            "handoff": "Sendt videre til Fjordkafeen",
        },
        "how_h": "AI-assistent: fra prat til ferdig chat",
        "how_lead": "Du trenger ikke skrive noe selv eller kunne noe teknisk. Jeg gjør jobben, du godkjenner.",
        "steps": [
            ("Vi tar en prat", "20 minutter på telefon. Du forteller hva kundene ofte spør om, og hva som skal sendes videre til deg."),
            ("Jeg setter det opp", "Jeg legger inn informasjonen fra nettsiden din, prisene og åpningstidene, og tilpasser farger og tone."),
            ("Chatten er på nettsiden", "Kundene får svar med en gang. Det chatten ikke kan svare på, får du som en henvendelse med navn og nummer."),
        ],
        "price_h": "AI-assistent: fast pris, ingen bindingstid",
        "price_lead": "Prisene under gjelder AI-assistenten. Andre løsninger og integrasjoner prises etter avtale.",
        "prices": [
            ("Oppsett", "Jeg setter opp chatten, legger inn informasjonen din og installerer den på nettsiden.", "2 990 kr", "én gang"),
            ("Drift", "Chatten er på, informasjonen holdes oppdatert, og du får henvendelsene samlet.", "490 kr", "per måned"),
        ],
        "side_h": "Trenger du en app, nettside eller integrasjon?",
        "side_p": "Jeg utvikler programvare og integrasjoner på oppdrag. Du får et tilpasset tilbud etter en gratis prat.",
        "side_cta": "Fortell meg om prosjektet",
        "side_subject": "Prosjekt: digital løsning eller integrasjon",
        "self_h": "Vil du sette det opp selv?",
        "self_p": "Plattformen kan også brukes uten meg. Opprett en konto og kom i gang på egen hånd.",
        "self_cta": "Opprett konto",
        "fine": "Prisene er oppgitt eksklusive mva.",
        "proj_h": "Det jeg bygger",
        "proj_lead": "Killi Digital lager egne produkter, og det er samme kode og erfaring kundeprosjektene bygger på.",
        "projects": [
            ("AI Automation Platform", "Plattformen chatten kjører på: kunnskapsbase, chat på nettsiden, henvendelser og fakturering.", "I drift", True, "Åpne"),
            ("Integrasjoner for Outlook og mer", "Vi bygger integrasjoner mot Outlook og andre verktøy, for eksempel timebooking og ryddig e-post.", "Etter avtale", False, None),
            ("Thoughtwyn", "Mobilapp med dagbok og øvelser for mental trening.", "Under utvikling", False, None),
            ("Workout with AI", "Treningsapp som setter opp økter tilpasset deg og målene dine.", "Under utvikling", False, None),
        ],
        "about_h": "Én person, fra idé til drift",
        "about": [
            "Killi Digital er et enkeltpersonforetak drevet av Robert Killi, med base i Molde.",
            "Jeg bygger programvaren selv, fra første skisse til den er i drift. Når du tar kontakt, snakker du med den som faktisk gjør jobben, og du får svar raskt.",
            "Jeg jobber med bedrifter i Norge og i utlandet. Alt kan gjøres på telefon og e-post, så det spiller ingen rolle hvor du holder til.",
        ],
        "contact_h": "Ta kontakt",
        "contact_p": "Skriv noen ord om bedriften din, så foreslår jeg et tidspunkt for en gratis prat.",
        "contact_cta": "Send e-post",
        "footer_left": "Killi Digital, Molde",
        "footer_right": "Org.nr. 939 037 896",
    },
    "en": {
        "lang": "en", "path": "en/", "other": "/no/", "other_label": "Norsk",
        "title": "Killi Digital – AI Automation & Software Development",
        "desc": "Killi Digital develops AI automation, customer service assistants, system integrations, apps and websites for businesses in Norway and worldwide.",
        "nav": ["Services", "Pricing", "Projects", "Contact"],
        "h1": "AI automation and software for businesses.",
        "lead": "Killi Digital builds digital solutions that simplify everyday work and customer service, from AI assistants and system integrations to custom apps and websites.",
        "cta": "Book a free call", "cta2": "See the platform", "demo_cta": "Try the AI demo",
        "mail_subject": "Free call about digital solutions",
        "services_h": "Digital solutions for your business",
        "services_lead": "Choose a ready-to-use solution or get in touch about a custom project.",
        "services": [
            ("AI automation", "Automate customer enquiries with an AI assistant that answers from your approved business knowledge and hands over what it cannot resolve."),
            ("System integrations", "Connect your systems and automate workflows. Integrations are planned and developed to suit your needs."),
            ("App and web development", "Custom apps, websites and digital tools built around the needs of your business."),
        ],
        "chat": {
            "name": "Fjord Café", "sub": "Usually replies instantly", "tag": "Example",
            "q1": "Do you have gluten-free bread?",
            "a1": "Yes. We bake gluten-free bread on Fridays and Saturdays, and you can order it the day before.",
            "src": "Source: Menu and allergens",
            "q2": "Can I book a table for 8 on Saturday?",
            "a2": "One of us will sort that out. Leave your name and number and we'll call you tomorrow.",
            "handoff": "Passed on to Fjord Café",
        },
        "how_h": "AI assistant: from first call to live chat",
        "how_lead": "You don't need to write anything or know anything technical. I do the work, you approve it.",
        "steps": [
            ("We talk", "20 minutes by phone. You tell me what customers often ask, and what should be passed on to you."),
            ("I set it up", "I add the information from your website, your prices and opening hours, and match the colours and tone."),
            ("The chat goes live", "Customers get answers straight away. Anything the chat can't answer reaches you as an enquiry with a name and number."),
        ],
        "price_h": "AI assistant: fixed price, no lock-in",
        "price_lead": "The prices below apply to the AI assistant. Other software and integrations are quoted separately.",
        "prices": [
            ("Setup", "I set up the chat, add your information and install it on your website.", "NOK 2,990", "one-off"),
            ("Running", "The chat stays on, your information is kept up to date, and enquiries arrive in one place.", "NOK 490", "per month"),
        ],
        "side_h": "Need an app, website or integration?",
        "side_p": "I build software and integrations for clients. You'll receive a tailored quote after a free call.",
        "side_cta": "Tell me about your project",
        "side_subject": "Project: digital solution or integration",
        "self_h": "Prefer to set it up yourself?",
        "self_p": "The platform also works without me. Create an account and get started on your own.",
        "self_cta": "Create an account",
        "fine": "Prices exclude VAT. All prices are in Norwegian kroner (NOK); your bank converts the amount at its own rate.",
        "proj_h": "What I build",
        "proj_lead": "Killi Digital makes its own products, and client work builds on the same code and experience.",
        "projects": [
            ("AI Automation Platform", "The platform the chat runs on: knowledge base, website chat, enquiries and billing.", "Live", True, "Open"),
            ("Integrations for Outlook and more", "We build integrations with Outlook and other tools, for example appointment booking and e-mail organisation.", "On request", False, None),
            ("Thoughtwyn", "Mobile app with a journal and exercises for mental training.", "In development", False, None),
            ("Workout with AI", "Training app that builds sessions around you and your goals.", "In development", False, None),
        ],
        "about_h": "One person, from idea to running product",
        "about": [
            "Killi Digital is a sole proprietorship run by Robert Killi, based in Molde, Norway.",
            "I build the software myself, from the first sketch until it runs in production. When you get in touch, you talk to the person doing the work, and you get a quick answer.",
            "I work with businesses in Norway and abroad. Everything can be done by phone and email, so it doesn't matter where you are.",
        ],
        "contact_h": "Get in touch",
        "contact_p": "Write a few words about your business, and I'll suggest a time for a free call.",
        "contact_cta": "Send an email",
        "footer_left": "Killi Digital, Molde, Norway",
        "footer_right": "Org. no. 939 037 896",
    },
}

IDS = ["services", "pricing", "projects", "contact"]


def mailto(subject: str) -> str:
    from urllib.parse import quote
    return f"mailto:{EMAIL}?subject={quote(subject)}"


SITE = "https://killi-digital-site.vercel.app"

BUSINESS = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "@id": SITE + "/#organization",
    "name": "Killi Digital",
    "url": SITE + "/",
    "logo": SITE + "/brand/killi-digital-mark.svg",
    "email": "killidigital@gmail.com",
    "founder": {"@type": "Person", "name": "Robert Killi"},
    "areaServed": "Worldwide",
    "address": {"@type": "PostalAddress", "addressLocality": "Molde", "addressCountry": "NO"},
    "knowsLanguage": ["nb", "en"],
}


def structured_data(t: dict) -> str:
    return json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": SITE + "/#website",
                "name": "Killi Digital",
                "url": SITE + "/",
                "inLanguage": ["nb", "en"],
                "publisher": {"@id": BUSINESS["@id"]},
            },
            {**{k: v for k, v in BUSINESS.items() if k != "@context"}, "description": t["desc"]},
        ],
    }, ensure_ascii=False)


def page(t: dict) -> str:
    e = escape
    c = t["chat"]
    nav = "".join(f'<a href="#{i}">{e(label)}</a>' for i, label in zip(IDS, t["nav"]))
    steps = "".join(f"<li><h3>{e(h)}</h3><p>{e(p)}</p></li>" for h, p in t["steps"])
    services = "".join(f"<li><h3>{e(h)}</h3><p>{e(p)}</p></li>" for h, p in t["services"])
    prices = "".join(
        f'<div class="price"><div><h3>{e(h)}</h3><p>{e(p)}</p></div>'
        f'<div class="amount">{e(a)} <small>{e(u)}</small></div></div>'
        for h, p, a, u in t["prices"]
    )
    projects = ""
    for name, desc, status, live, link in t["projects"]:
        action = f'<a href="{APP_URL}">{e(link)}</a>' if link else ""
        projects += (
            f'<li><h3>{e(name)}</h3><p>{e(desc)}</p>'
            f'<span class="status{" live" if live else ""}">{e(status)}{" " if action else ""}{action}</span></li>'
        )
    about = "".join(f"<p>{e(p)}</p>" for p in t["about"])
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{SITE}/{t['path']}">
<link rel="alternate" hreflang="nb" href="{SITE}/no/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Killi Digital">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{SITE}/{t['path']}">
<meta property="og:locale" content="{'nb_NO' if t['lang'] == 'nb' else 'en_GB'}">
<meta property="og:locale:alternate" content="{'en_GB' if t['lang'] == 'nb' else 'nb_NO'}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{e(t['title'])}">
<meta name="twitter:description" content="{e(t['desc'])}">
<script type="application/ld+json">{structured_data(t)}</script>
<link rel="icon" type="image/svg+xml" href="/brand/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<a class="skip" href="#main">{'Hopp til innhold' if t['lang'] == 'nb' else 'Skip to content'}</a>
<header class="site-header"><div class="wrap">
  <a class="wordmark" href="/{t['path']}"><img src="/brand/killi-digital-mark.svg" alt="" width="43" height="32"><span>KILLI DIGITAL</span></a>
  <nav class="nav" aria-label="{'Hovedmeny' if t['lang'] == 'nb' else 'Main'}">{nav}<a class="lang" href="{t['other']}" hreflang="{'en' if t['lang'] == 'nb' else 'nb'}">{e(t['other_label'])}</a></nav>
</div></header>
<main id="main">
<section class="hero">
  <svg class="range" viewBox="0 0 1440 200" preserveAspectRatio="none" aria-hidden="true"><path d="{RANGE}" fill="currentColor"/></svg>
  <div class="wrap">
    <div>
      <h1>{e(t['h1'])}</h1>
      <p class="lead">{e(t['lead'])}</p>
      <div class="actions">
        <a class="btn btn-primary" href="{mailto(t['mail_subject'])}">{e(t['cta'])}</a>
        <a class="btn btn-quiet" href="{APP_URL}/kundedemo{'?lang=en' if t['lang'] == 'en' else ''}">{e(t['demo_cta'])}</a>
        <a class="btn btn-quiet" href="{APP_URL}">{e(t['cta2'])}</a>
      </div>
    </div>
    <div class="chat" role="img" aria-label="{e(c['tag'])}: {e(c['q1'])} {e(c['a1'])} {e(c['q2'])} {e(c['a2'])}">
      <div class="chat-head" aria-hidden="true"><span class="chat-dot">F</span><div><strong>{e(c['name'])}</strong><small>{e(c['sub'])}</small></div><span class="example-tag">{e(c['tag'])}</span></div>
      <div aria-hidden="true">
        <p class="msg visitor">{e(c['q1'])}</p>
        <p class="msg bot">{e(c['a1'])}<span class="source">{e(c['src'])}</span></p>
        <p class="msg visitor">{e(c['q2'])}</p>
        <p class="msg bot handoff">{e(c['a2'])}<span class="source"><b>{e(c['handoff'])}</b></span></p>
      </div>
    </div>
  </div>
</section>
<section id="services"><div class="wrap">
  <h2>{e(t['services_h'])}</h2>
  <p class="section-lead">{e(t['services_lead'])}</p>
  <ul class="projects">{services}</ul>
</div></section>
<section id="how"><div class="wrap">
  <h2>{e(t['how_h'])}</h2>
  <p class="section-lead">{e(t['how_lead'])}</p>
  <ol class="steps">{steps}</ol>
</div></section>
<section id="pricing" class="pricing"><div class="wrap">
  <h2>{e(t['price_h'])}</h2>
  <p class="section-lead">{e(t['price_lead'])}</p>
  <div class="price-list">
    <div class="price-main">{prices}
      <a class="btn btn-primary" href="{mailto(t['mail_subject'])}">{e(t['cta'])}</a>
      <p class="fineprint">{e(t['fine'])}</p>
    </div>
    <div class="price-side">
      <h3>{e(t['side_h'])}</h3><p>{e(t['side_p'])}</p>
      <a class="btn btn-quiet" href="{mailto(t['side_subject'])}">{e(t['side_cta'])}</a>
      <h3>{e(t['self_h'])}</h3><p>{e(t['self_p'])}</p>
      <a class="btn btn-quiet" href="{APP_URL}/signup">{e(t['self_cta'])}</a>
    </div>
  </div>
</div></section>
<section id="projects"><div class="wrap">
  <h2>{e(t['proj_h'])}</h2>
  <p class="section-lead">{e(t['proj_lead'])}</p>
  <ul class="projects">{projects}</ul>
</div></section>
<section id="contact" class="about"><div class="wrap">
  <div><h2>{e(t['about_h'])}</h2>{about}</div>
  <div class="contact-card">
    <h3>{e(t['contact_h'])}</h3><p>{e(t['contact_p'])}</p>
    <a class="email" href="mailto:{EMAIL}">{EMAIL}</a><br>
    <a class="btn btn-primary" href="{mailto(t['mail_subject'])}">{e(t['contact_cta'])}</a>
  </div>
</div></section>
</main>
<footer class="site-footer"><div class="wrap"><span class="footer-brand"><img src="/brand/killi-digital-mark.svg" alt="" width="26" height="20">{e(t['footer_left'])}</span><span>{e(t['footer_right'])}</span></div></footer>
<script>
(function () {{
  var languageLink = document.querySelector('.nav .lang');
  if (!languageLink) return;
  languageLink.addEventListener('click', function () {{
    // Remember deliberate language choices only; never persist the visitor's IP or country.
    document.cookie = 'kd_language={'en' if t['lang'] == 'nb' else 'nb'}; Max-Age=31536000; Path=/; SameSite=Lax; Secure';
  }});
}})();
(function () {{
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  document.documentElement.classList.add('js');
  var msgs = document.querySelectorAll('.chat .msg');
  msgs.forEach(function (m, i) {{ setTimeout(function () {{ m.classList.add('shown'); }}, 400 + i * 900); }});
}})();
</script>
<script async src="https://ai-automation-platform-killi-digital.vercel.app/widget.js" data-public-id="20fb1396-beed-4a0b-aa9c-c02f22cabaef" data-lang="{t['lang']}" data-greeting="{'Hei! Hva kan jeg hjelpe deg med?' if t['lang'] == 'nb' else 'Hi! How can I help?'}"></script>
</body>
</html>
"""


for key, t in T.items():
    out = ROOT / t["path"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(t), encoding="utf-8")
    print("wrote", out.relative_to(ROOT.parent))

# Portable fallback for static hosting; the Vercel root uses temporary geo redirects.
(ROOT / "index.html").write_text(page(T["no"]), encoding="utf-8")

(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
today = date.today().isoformat()
urls = "".join(
    f"  <url>\n    <loc>{SITE}/{t['path']}</loc>\n    <lastmod>{today}</lastmod>\n"
    f"    <xhtml:link rel=\"alternate\" hreflang=\"nb\" href=\"{SITE}/no/\"/>\n"
    f"    <xhtml:link rel=\"alternate\" hreflang=\"en\" href=\"{SITE}/en/\"/>\n"
    f"    <xhtml:link rel=\"alternate\" hreflang=\"x-default\" href=\"{SITE}/\"/>\n  </url>\n"
    for t in T.values()
)
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n",
    encoding="utf-8",
)
print("wrote robots.txt and sitemap.xml")
