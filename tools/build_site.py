#!/usr/bin/env python3
"""Build the NextBlade landing page in Czech and English from one template.

No dependencies, no build step on the server: run it locally and commit the output.

    python3 tools/build_site.py

Writes index.html (EN, served at /) and cs/index.html (CS, served at /cs/).
Every visible string is written as L("česky", "English") next to its markup, so both
languages always have the same structure. Terminology follows the app (src/i18n/locales).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANG = "cs"


def L(cs: str, en: str) -> str:
    return cs if LANG == "cs" else en


# ----------------------------------------------------------------------------- shared bits

def tab_bar(active: int) -> str:
    icons = [
        '<path d="M4 11.5 12 5l8 6.5V20H4z"/><path d="M10 20v-5h4v5"/>',
        '<path d="M8 7h12M8 12h12M8 17h12"/><path d="M4 7h.01M4 12h.01M4 17h.01"/>',
        '<path d="M3 6c3-1.5 6-1.5 9 0v13c-3-1.5-6-1.5-9 0z"/><path d="M21 6c-3-1.5-6-1.5-9 0v13c3-1.5 6-1.5 9 0z"/>',
        '<path d="M4 17l5-5 4 3 7-8"/><path d="M15 7h5v5"/>',
    ]
    names = [L("Dnes", "Today"), L("Deník", "Logbook"), "Playbook", L("Pokrok", "Progress")]
    out = []
    for i, (ic, n) in enumerate(zip(icons, names)):
        cls = ' class="on"' if i == active else ""
        out.append(f'<span{cls}><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg>{n}</span>')
    return f'<div class="tabs">{"".join(out)}</div>'


def status_bar() -> str:
    return '<div class="sb"><span>9:41</span><i></i></div>'


def row(title, meta="", trail="", lead="", trail_cls="al") -> str:
    lead_html = f'<span class="{lead}"></span>' if lead else '<span class="nd"></span>'
    trail_html = f'<span class="{trail_cls}">{trail}</span>' if trail else "<span></span>"
    meta_html = f"<small>{meta}</small>" if meta else ""
    return f'<div class="row">{lead_html}<div><b>{title}</b>{meta_html}</div>{trail_html}<span class="ch"></span></div>'


GROWTH_SMALL = ('<svg class="gl" viewBox="0 0 280 120" aria-hidden="true">'
                '<path d="M0 112 C 90 104, 170 70, 290 6" stroke-width="1.4" opacity=".55"/>'
                '<path d="M30 120 C 120 116, 200 86, 290 34" stroke-width="1" opacity=".22"/></svg>')

MOMENTUM = ["0a00000", "00b0000", "000a0a0", "0000000", "0b00a00", "a000000",
            "00b0000", "000a00b", "0a00000", "00b0000", "0000ba0", "ba0tfff"]


def momentum_cells(animated: bool) -> str:
    weeks = []
    n = 0
    for w in MOMENTUM:
        cells = []
        for c in w:
            cls = {"0": "", "a": "a", "b": "b", "t": "t", "f": "f"}[c]
            style = f' style="--d:{n}"' if animated else ""
            cells.append(f'<i class="{cls}"{style}></i>' if cls else f"<i{style}></i>")
            n += 1
        weeks.append(f'<div class="wk">{"".join(cells)}</div>')
    return "".join(weeks)


def phone(inner: str, label: str, dark=False) -> str:
    cls = "app dk" if dark else "app"
    return (f'<div class="phone" role="img" aria-label="{label}">'
            f'<div class="scr"><div class="{cls}" aria-hidden="true">{inner}</div></div></div>')


def proto_label() -> str:
    return f'<p class="proto">{L("Ilustrace obrazovky · ukázková data", "Screen illustration · sample data")}</p>'


# ----------------------------------------------------------------------------- R+ screens

def screen_today(dark=False, evening=True) -> str:
    greet = L("Dobrý večer", "Good evening") if evening else L("Dobrý den", "Good afternoon")
    inner = (
        f'<div class="h1">{GROWTH_SMALL}{status_bar()}'
        f'<div class="br"><img src="{ASSET}logo-symbol.svg" alt="">NextBlade<span class="gear"></span></div>'
        f'<div class="dt">{L("Čtvrtek 3. prosince", "Thursday, 3 December")}</div>'
        f'<div class="gr">{greet}, <em>{L("Tomáši", "Tom")}</em></div></div>'
        '<div class="bd">'
        f'<div class="ctx">{L("Čeká 19 kontrol výsledků", "19 outcome checks waiting")}<span class="ch"></span></div>'
        f'<div class="sl">{L("Rychlý zápis", "Quick log")}</div>'
        + row(L("Cholecystektomie", "Cholecystectomy"), L("Laparoskopicky", "Laparoscopic"), "LCHE")
        + row(L("Apendektomie", "Appendectomy"), L("Laparoskopicky", "Laparoscopic"), "LAPE")
        + row(L("Tříselná kýla", "Inguinal hernia"), "Lichtenstein", L("TKL", "IHR"))
        + f'<div class="sl">{L("Dnes · 2", "Today · 2")}<em>{L("Uzavřít den", "Close the day")}</em></div>'
        + row(L("Cholecystektomie", "Cholecystectomy"), L("Hlavní operatér · 62 min", "Primary surgeon · 62 min"), lead="dot")
        + row(L("Tříselná kýla", "Inguinal hernia"), L("Hlavní operatér · 48 min", "Primary surgeon · 48 min"), lead="dot")
        + f'<div class="cta">{L("Zapsat výkon", "Log case")}<span class="plus"></span></div>'
        '</div>' + tab_bar(0)
    )
    return inner


def screen_logbook() -> str:
    return (
        status_bar() + '<div class="bd">'
        f'<div class="ttl">{L("Deník", "Logbook")}</div>'
        f'<div class="search">{L("Hledat výkon", "Search cases")}</div>'
        f'<div class="chips"><span class="on">{L("Vše", "All")}</span><span>{L("Hlavní operatér", "Primary surgeon")}</span><span>{L("Asistent", "Assistant")}</span><span>{L("Reflexe", "Reflection")}</span></div>'
        + row(L("Kontroly výsledků", "Outcome checks"), "", "19", lead="dot", trail_cls="al")
        + f'<div class="sl">{L("Dnes", "Today")}<em style="color:#5C6B67">{L("čt 3. 12.", "Thu 3 Dec")}</em></div>'
        + row(L("Cholecystektomie laparoskopicky", "Laparoscopic cholecystectomy"), L("Hlavní operatér · 62 min · Reflexe", "Primary surgeon · 62 min · Reflection"), lead="dot")
        + row(L("Tříselná kýla – Lichtenstein", "Inguinal hernia – Lichtenstein"), L("Hlavní operatér · 48 min", "Primary surgeon · 48 min"), lead="dot")
        + f'<div class="sl">{L("Včera", "Yesterday")}<em style="color:#5C6B67">{L("st 2. 12.", "Wed 2 Dec")}</em></div>'
        + row(L("Osteosyntéza hlezna (ORIF)", "Ankle fracture ORIF"), L("Hlavní operatér · 95 min · Reflexe", "Primary surgeon · 95 min · Reflection"), lead="dot")
        + row(L("Apendektomie laparoskopicky", "Laparoscopic appendectomy"), L("Asistent · 35 min", "Assistant · 35 min"), lead="dot o")
        + f'<div class="sl">{L("Po", "Mon")}<em style="color:#5C6B67">30. 11.</em></div>'
        + row(L("Revize rány", "Wound revision"), L("Asistent · délka neuvedena", "Assistant · duration not recorded"), lead="dot o")
        + '</div>' + tab_bar(1)
    )


def screen_progress(dark=False) -> str:
    rows = [
        ('<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/>', L("Přehled týdne a měsíce", "Weekly and monthly review"), L("23.–29. 11.", "23–29 Nov")),
        ('<path d="M6 21V4"/><path d="M6 4h11l-2 4 2 4H6"/>', L("Milníky", "Milestones"), L("100 výkonů", "100 cases")),
        ('<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>', L("Chirurgická cesta", "Surgical Journey"), ""),
        ('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>', L("Osobní cíle", "Personal goals"), L("1 aktivní", "1 active")),
    ]
    rows_html = "".join(
        f'<div class="row"><svg class="ico" viewBox="0 0 24 24">{ic}</svg><div><b>{t}</b></div>'
        f'<span class="al" style="font-family:var(--font-body);letter-spacing:0;font-size:calc(12 * var(--u))">{m}</span><span class="ch"></span></div>'
        for ic, t, m in rows)
    return (
        status_bar() + '<div class="bd">'
        f'<div class="ttl">{L("Pokrok", "Progress")}</div>'
        f'<div class="per">{L("Od 14. 9. 2026 do dnes", "14 Sep 2026 to today")}</div>'
        f'<div class="bign"><strong class="num">23</strong><span>{L("zaznamenaných výkonů", "cases recorded")}</span></div>'
        f'<div class="prim"><b>18</b> {L("jako hlavní operatér", "as primary surgeon")}</div>'
        '<div class="trip">'
        f'<div><strong class="num">16</strong>{L("dnů s výkony", "days with cases")}</div>'
        f'<div><strong class="num">11</strong>{L("týdnů s výkony", "weeks with cases")}</div>'
        f'<div><strong class="num">16 h 41</strong>{L("známá délka, 21 z 23 výkonů", "known duration, 21 of 23 cases")}</div></div>'
        f'<div class="sl" style="border:0">{L("Momentum · 12 týdnů", "Momentum · 12 weeks")}<em>{L("Otevřít", "Open")}</em></div>'
        f'<div class="mini">{momentum_cells(False)}</div>'
        f'<div style="border-top:1px solid {"#2C403B" if dark else "#D9DFDC"}"></div>'
        + rows_html + '</div>' + tab_bar(3)
    )


def screen_hub() -> str:
    rows = [
        ('<path d="M5 12l4 4 10-10"/>', L("Můj Playbook", "My Playbook"), L("4 body checklistu", "4 checklist items")),
        ('<path d="M4 20h4L19 9l-4-4L4 16z"/>', L("Reflexe", "Reflections"), L("3 · poslední dnes", "3 · latest today")),
        ('<path d="M10 14a4 4 0 0 0 6 0l3-3a4 4 0 0 0-6-6l-1 1"/><path d="M14 10a4 4 0 0 0-6 0l-3 3a4 4 0 0 0 6 6l1-1"/>', L("Zdroje", "Sources"), L("2 osobní odkazy", "2 personal links")),
        ('<path d="M8 7h12M8 12h12M8 17h12M4 7h.01M4 12h.01M4 17h.01"/>', L("Historie v Deníku", "History in your Logbook"), L("45 záznamů", "45 entries")),
    ]
    rows_html = "".join(
        f'<div class="row"><svg class="ico" viewBox="0 0 24 24">{ic}</svg><div><b>{t}</b><small>{m}</small></div><span></span><span class="ch"></span></div>'
        for ic, t, m in rows)
    return (
        status_bar() + '<div class="bd">'
        f'<div class="crumb">{L("Všeobecná chirurgie · LCHE", "General surgery · Lap chole")}</div>'
        f'<div class="pt">{L("Laparoskopická cholecystektomie", "Laparoscopic cholecystectomy")}</div>'
        '<div class="trip" style="margin-top:calc(14 * var(--u))">'
        f'<div><strong class="num">45</strong>{L("zaznamenaných", "recorded")}</div>'
        f'<div><strong class="num">38</strong>{L("jako hlavní operatér", "as primary surgeon")}</div>'
        f'<div><strong>{L("dnes", "today")}</strong>{L("poslední výkon", "last case")}</div></div>'
        f'<div class="primary">{L("Příprava", "Prepare")}<span>&rarr;</span></div>'
        f'<div class="note" style="margin-top:0">{L("Soustředěný režim: váš checklist, cíl a poslední reflexe. Dobrovolné.", "Focused mode: your checklist, goal and latest reflection. Optional.")}</div>'
        + rows_html + '</div>' + tab_bar(2)
    )


def screen_prepare() -> str:
    items = [(True, L("Nástroje a kamera připraveny", "Instruments and camera ready")),
             (True, L("Poloha pacienta a stolu", "Patient and table position")),
             (False, L("Zkontrolovat sadu trokarů", "Check the trocar set")),
             (False, L("Domluvit asistenci", "Agree on assistance"))]
    cbs = "".join(f'<div class="cb"><i class="{"on" if on else ""}"></i>{t}</div>' for on, t in items)
    return (
        status_bar() + '<div class="bd">'
        f'<div class="crumb" style="text-align:center">{L("Příprava · volitelná", "Prepare · optional")}</div>'
        f'<div class="pt" style="margin-top:calc(10 * var(--u))">{L("Laparoskopická cholecystektomie", "Laparoscopic cholecystectomy")}</div>'
        f'<div class="note">{L("Vaše osobní poznámky. Nejsou klinickým doporučením.", "Your personal notes. Not clinical guidance.")}</div>'
        f'<div class="sl">{L("Můj checklist", "My checklist")}<em style="color:#5C6B67">{L("2 z 4", "2 of 4")}</em></div>'
        + cbs +
        f'<div class="sl" style="border:0;padding-top:calc(18 * var(--u))">{L("Můj cíl", "My goal")}<span></span></div>'
        f'<div class="goal">{L("Zkrátit přípravu trokarů, nespěchat s polohou stolu.", "Set up trocars faster; take time with the table position.")}</div>'
        f'<div class="sl" style="border:0;padding-top:calc(16 * var(--u))">{L("Poslední reflexe · dnes", "Latest reflection · today")}<span></span></div>'
        f'<div class="quote">{L("„Příště dřív upravit polohu stolu a zkontrolovat kameru před incizí.“", "“Next time adjust the table earlier and check the camera before the incision.”")}</div>'
        f'<div class="cta out">{L("Hotovo", "Done")}</div>'
        '</div>'
    )


def screen_quicklog() -> str:
    base = screen_today()
    sheet = (
        '<div class="dim"></div><div class="sheet"><div class="grab"></div>'
        f'<div class="per">{L("Zkontrolujte a uložte", "Review and save")}</div>'
        f'<div class="pt" style="margin-top:calc(6 * var(--u))">{L("Cholecystektomie", "Cholecystectomy")}</div>'
        f'<div class="note" style="margin:calc(2 * var(--u)) 0 calc(8 * var(--u))">{L("Laparoskopicky", "Laparoscopic")}</div>'
        f'<div class="per">{L("Vaše role", "Your role")}</div>'
        f'<div class="seg"><span class="on">{L("Hlavní operatér", "Primary surgeon")}</span><span>{L("Asistent", "Assistant")}</span></div>'
        f'<div class="note" style="margin:0">{L("Předvyplněno z posledního výkonu.", "Pre-filled from your last case.")}</div>'
        f'<div class="kv"><span class="per">{L("Datum", "Date")}</span><b>{L("3. 12. 2026", "3 Dec 2026")}</b></div>'
        f'<div class="pills" style="margin-top:calc(8 * var(--u))"><span class="on">{L("Dnes", "Today")}</span><span>{L("Včera", "Yesterday")}</span><span>{L("Jiné", "Other")}</span></div>'
        f'<div class="kv"><span class="per">{L("Délka výkonu (nepovinné)", "Duration (optional)")}</span><b>— min</b></div>'
        f'<div class="cta">{L("Uložit výkon", "Save case")}</div>'
        f'<div class="link">{L("Podrobný zápis", "Detailed entry")}</div></div>'
    )
    return base + sheet


# ----------------------------------------------------------------------------- page

ICON_ARROW = '<svg class="go" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def page() -> str:
    other = "../" if LANG == "cs" else "cs/"
    url = "https://nextblade.app/cs/" if LANG == "cs" else "https://nextblade.app/"
    title = L("NextBlade · operační deník a osobní Playbook pro chirurgy",
              "NextBlade · surgical logbook and personal playbook for surgeons")
    desc = L("Osobní pracovní prostor pro chirurgy: zapisujte výkony a svou roli, připravujte se podle vlastního Playbooku a sledujte svou zaznamenanou zkušenost v čase. Data zůstávají v telefonu.",
             "A personal workspace for surgeons: log your cases and role, prepare with your own Playbook and follow your recorded experience over time. Your data stays on your phone.")
    og_img = "https://nextblade.app/assets/og-image-cs.png" if LANG == "cs" else "https://nextblade.app/assets/og-image.png"

    momentum_big = momentum_cells(True)

    return f"""<!doctype html>
<html lang="{LANG}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="https://nextblade.app/">
<link rel="alternate" hreflang="cs" href="https://nextblade.app/cs/">
<link rel="alternate" hreflang="x-default" href="https://nextblade.app/">
<meta name="theme-color" content="#0C3B35">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NextBlade">
<meta property="og:locale" content="{L('cs_CZ', 'en_GB')}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{L('Every case, a little better. Osobní operační deník, Playbook a přehled vaší zaznamenané zkušenosti.', 'Every case, a little better. A personal surgical logbook, Playbook and overview of your recorded experience.')}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{ASSET}icon.svg">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="64x64" href="{ASSET}favicon.png">
<link rel="apple-touch-icon" href="{ASSET}apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="{ASSET}fonts/space-grotesk-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{ASSET}fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ASSET}styles.css">
<script>document.documentElement.className='js'</script>
<script type="application/ld+json">
{{"@context":"https://schema.org","@graph":[
 {{"@type":"Organization","name":"NextBlade","url":"https://nextblade.app/","logo":"https://nextblade.app/assets/icon.png","slogan":"Every case, a little better.","email":"hello@nextblade.app"}},
 {{"@type":"WebSite","name":"NextBlade","url":"{url}","inLanguage":"{LANG}"}},
 {{"@type":"SoftwareApplication","name":"NextBlade","operatingSystem":"Android","applicationCategory":"BusinessApplication","description":"{L('Osobní operační deník a Playbook pro chirurgy. Uzavřená beta pro Android.', 'A personal surgical logbook and Playbook for surgeons. Closed Android beta.')}","inLanguage":"{LANG}"}}
]}}
</script>
</head>
<body>
<a class="skip" href="#main">{L("Přeskočit na obsah", "Skip to content")}</a>

<header class="site-header dark" id="header">
  <div class="wrap nav">
    <a href="#top" class="brand" aria-label="{L('NextBlade, na začátek stránky', 'NextBlade, back to top')}"><img src="{ASSET}logo-symbol.svg" alt="" width="36" height="36">NextBlade</a>
    <a class="btn btn-mint mobile-cta" href="#pristup">{L("Získat přístup", "Get access")}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="{L('Otevřít menu', 'Open menu')}"><span></span></button>
    <nav class="site-nav" id="site-nav" aria-label="{L('Hlavní', 'Main')}">
      <ul class="nav-links">
        <li><a href="#produkt">{L("Produkt", "Product")}</a></li>
        <li><a href="#pokrok">{L("Pokrok", "Progress")}</a></li>
        <li><a href="#kliniky">{L("Pro kliniky", "For clinics")}</a></li>
        <li><a href="#soukromi">{L("Soukromí", "Privacy")}</a></li>
        <li><a class="lang" href="{other}" hreflang="{L('en', 'cs')}" lang="{L('en', 'cs')}">{L('<span aria-hidden="true">EN</span><span class="sr">English</span>', '<span aria-hidden="true">CZ</span><span class="sr">Česky</span>')}</a></li>
        <li><a class="btn btn-mint" href="#pristup">{L("Získat přístup", "Get access")}{ICON_ARROW}</a></li>
      </ul>
    </nav>
  </div>
</header>

<main id="main">
<div id="top"></div>

<!-- HERO -->
<section class="hero dark" aria-labelledby="hero-title">
  <svg class="growth" viewBox="0 0 1100 520" aria-hidden="true" focusable="false">
    <path class="g1 draw" style="--len:1300" d="M0 500 C 380 470, 700 330, 1120 20"/>
    <path class="g2 draw" style="--len:1300" d="M120 520 C 480 500, 780 380, 1120 110"/>
  </svg>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 id="hero-title"><span class="label hero-kicker">{L("Operační deník a osobní Playbook pro chirurgy", "Surgical logbook and personal Playbook for surgeons")}</span>Every case,<br><em>a little better.</em></h1>
      <p class="lead">{L("<strong>Vaše výkony. Vaše zkušenost. Váš profesní růst.</strong> Zapisujte výkony a svou roli, připravujte se podle vlastního Playbooku a sledujte, jak vaše zaznamenaná zkušenost roste.", "<strong>Your cases. Your experience. Your growth.</strong> Log each case and your role, prepare with your own Playbook and watch your recorded experience build up over time.")}</p>
      <div class="ctas">
        <a class="btn btn-primary" href="#pristup">{L("Získat přístup k betě", "Get beta access")}{ICON_ARROW}</a>
        <a class="btn btn-ghost" href="#produkt">{L("Jak NextBlade funguje", "See how it works")}</a>
      </div>
      <p class="hero-meta"><span>{L("Beta 0.2.0 pro Android", "Android beta 0.2.0")}</span><span>{L("iPhone připravujeme", "iPhone in preparation")}</span><span>{L("Data zůstávají v telefonu", "Data stays on your phone")}</span></p>
    </div>
    <figure class="hero-shot">
      {phone(screen_today(), L("Obrazovka Dnes: osobní hlavička, rychlý zápis oblíbených výkonů, dnešní záznamy a tlačítko Zapsat výkon. Ilustrace, ukázková data.", "Today screen: personal header, quick log of favourite procedures, today's entries and the Log case button. Illustration, sample data."))}
      <figcaption class="proto">{L("Dnes · ukázková data", "Today · sample data")}</figcaption>
    </figure>
  </div>
</section>

<!-- POSITIONING -->
<section aria-labelledby="pos-title">
  <div class="wrap position-grid">
    <div class="reveal">
      <p class="label" style="margin-bottom:20px">{L("Co je NextBlade", "What NextBlade is")}</p>
      <h2 class="h2" id="pos-title">{L("Váš osobní deník. Ne nemocniční systém.", "Your personal logbook. Not a hospital system.")}</h2>
    </div>
    <ul class="is-not reveal">
      <li class="yes"><span>{L("Je", "It is")}</span><span>{L("Soukromý prostor, kde chirurg zaznamenává své výkony, připravuje se a reflektuje vlastní práci.", "A private space where a surgeon records cases, prepares and reflects on their own work.")}</span></li>
      <li><span>{L("Není", "It is not")}</span><span>{L("Nemocniční informační systém ani zdravotnická dokumentace. Neobsahuje pole pro identifikaci pacientů.", "A hospital information system or medical record. It has no fields that identify patients.")}</span></li>
      <li><span>{L("Není", "It is not")}</span><span>{L("Nástroj k hodnocení kompetence. Počet výkonů popisuje, co jste zaznamenali, nikoli kvalitu práce.", "A competence assessment. Case counts describe what you recorded, not the quality of your work.")}</span></li>
      <li><span>{L("Není", "It is not")}</span><span>{L("Systém klinického rozhodování. Nedává doporučení k péči o pacienty a nenahrazuje odborné postupy.", "Clinical decision support. It gives no patient-care advice and does not replace professional guidelines.")}</span></li>
    </ul>
  </div>
</section>

<!-- DAY CYCLE -->
<section id="produkt" aria-labelledby="cycle-title" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("Produkt", "Product")}</p>
      <h2 class="h2" id="cycle-title">{L("Jeden den na sále. Celá kariéra v souvislostech.", "One day in theatre. A whole career in context.")}</h2>
      <p class="lead">{L("NextBlade není jen seznam výkonů. Provází vás před operací, hned po ní, na konci dne i v dlouhodobém pohledu.", "NextBlade is more than a list of cases. It is there before the operation, right after it, at the end of the day and over the years.")}</p>
    </div>
    <nav class="cycle-index" aria-label="{L('Čtyři okamžiky', 'Four moments')}">
      <span class="progress" aria-hidden="true"></span>
      <a href="#pred"><span>01</span><strong>{L("Před výkonem", "Before the case")}</strong></a>
      <a href="#po"><span>02</span><strong>{L("Po výkonu", "After the case")}</strong></a>
      <a href="#vecer"><span>03</span><strong>{L("Na konci dne", "End of the day")}</strong></a>
      <a href="#kariera"><span>04</span><strong>{L("V průběhu kariéry", "Across your career")}</strong></a>
    </nav>

    <article class="stage" id="pred" aria-labelledby="st1">
      <div class="stage-copy reveal">
        <p class="k">01</p>
        <h3 id="st1">{L("Před výkonem: vaše vlastní příprava", "Before the case: your own preparation")}</h3>
        <p class="body">{L("Otevřete svůj Playbook k výkonu, projděte si osobní checklist, cíl na dnešek a poslední reflexi. Všechno jste napsali vy, NextBlade nic nedoplňuje.", "Open your Playbook for the procedure and go through your personal checklist, today's goal and your latest reflection. You wrote all of it; NextBlade adds nothing of its own.")}</p>
        <ul class="facts">
          <li>{L("Vlastní kroky přípravy a checklist", "Your own preparation steps and checklist")}</li>
          <li>{L("Osobní cíl pro další výkon", "A personal goal for the next case")}</li>
          <li>{L("Předchozí reflexe ke stejnému výkonu", "Earlier reflections on the same procedure")}</li>
        </ul>
        <p class="avail">{L("Playbook a Příprava s checklistem jsou v betě", "Playbook and Prepare with checklist are in the beta")}</p>
      </div>
      <figure class="stage-shot">{phone(screen_prepare(), L("Obrazovka Příprava: osobní checklist, můj cíl a poslední reflexe k laparoskopické cholecystektomii. Ilustrace, ukázková data.", "Prepare screen: personal checklist, my goal and latest reflection for laparoscopic cholecystectomy. Illustration, sample data."))}<figcaption class="proto">{L("Příprava · ukázková data", "Prepare · sample data")}</figcaption></figure>
    </article>

    <article class="stage" id="po" aria-labelledby="st2">
      <div class="stage-copy reveal">
        <p class="k">02</p>
        <h3 id="st2">{L("Po výkonu: rychlý zápis", "After the case: a quick log")}</h3>
        <p class="body">{L("U oblíbeného výkonu stačí ťuknout na jeho řádek a potvrdit. Role a přístup se předvyplní z vašeho posledního stejného výkonu, datum je dnes. Délku a reflexi doplníte, jen když chcete.", "For a favourite procedure, tap its row and confirm. Your role and approach are pre-filled from your last case of the same procedure and the date is today. Add the duration or a reflection only if you want to.")}</p>
        <ul class="facts">
          <li>{L("Šest rolí, od hlavního operatéra po pozorovatele", "Six roles, from primary surgeon to observer")}</li>
          <li>{L("Datum: dnes, včera nebo jiné", "Date: today, yesterday or another day")}</li>
          <li>{L("Délka výkonu je nepovinná", "Duration is optional")}</li>
          <li>{L("Podrobný zápis a dobrovolná reflexe", "Detailed entry and optional reflection")}</li>
        </ul>
        <p class="avail">{L("Rychlý zápis je v betě", "Quick log is in the beta")}</p>
      </div>
      <figure class="stage-shot">{phone(screen_quicklog(), L("Rychlý zápis: list Zkontrolujte a uložte s rolí Hlavní operatér, datem Dnes, nepovinnou délkou a tlačítkem Uložit výkon. Ilustrace, ukázková data.", "Quick log: the Review and save sheet with role Primary surgeon, date Today, optional duration and the Save case button. Illustration, sample data."))}<figcaption class="proto">{L("Rychlý zápis · ukázková data", "Quick log · sample data")}</figcaption></figure>
    </article>

    <article class="stage" id="vecer" aria-labelledby="st3">
      <div class="stage-copy reveal">
        <p class="k">03</p>
        <h3 id="st3">{L("Na konci dne: klidné uzavření", "End of the day: a calm close")}</h3>
        <p class="body">{L("Večer uvidíte, co jste dnes zaznamenali, a můžete den dobrovolně uzavřít. Bez připomínání dluhů, bez červených dnů.", "In the evening you see what you recorded today and can close the day if you wish. No guilt reminders, no red days.")}</p>
        <ul class="facts">
          <li>{L("Dnešní záznamy na jednom místě", "Today's entries in one place")}</li>
          <li>{L("Dobrovolné Uzavřít den", "Optional Close the day")}</li>
          <li>{L("Volitelné připomenutí, ve výchozím stavu vypnuté", "Optional reminder, off by default")}</li>
          <li>{L("Světlý i tmavý vzhled", "Light and dark appearance")}</li>
        </ul>
        <p class="avail">{L("Obrazovka Dnes a uzavření dne jsou v betě", "The Today screen and Close the day are in the beta")}</p>
      </div>
      <figure class="stage-shot">{phone(screen_today(dark=True), L("Obrazovka Dnes v tmavém vzhledu se dvěma dnešními výkony a odkazem Uzavřít den. Ilustrace, ukázková data.", "Today screen in dark appearance with two cases today and the Close the day link. Illustration, sample data."), dark=True)}<figcaption class="proto">{L("Dnes, tmavý vzhled · ukázková data", "Today, dark · sample data")}</figcaption></figure>
    </article>

    <article class="stage" id="kariera" aria-labelledby="st4">
      <div class="stage-copy reveal">
        <p class="k">04</p>
        <h3 id="st4">{L("V průběhu kariéry: přehled, který dává smysl", "Across your career: an overview that makes sense")}</h3>
        <p class="body">{L("Pokrok ukazuje jasně ohraničené období, počet zaznamenaných výkonů, kolik z nich jako hlavní operatér a rytmus vaší práce v Momentu. Odtud vede cesta k týdenním a měsíčním přehledům, milníkům a Chirurgické cestě.", "Progress shows a clearly labelled period, how many cases you recorded, how many as primary surgeon and the rhythm of your work in Momentum. From there you reach weekly and monthly reviews, milestones and your Surgical Journey.")}</p>
        <ul class="facts">
          <li>{L("Období je vždy uvedené", "The period is always stated")}</li>
          <li>{L("Chybějící délky zůstávají viditelné", "Missing durations stay visible")}</li>
          <li>{L("Žádné skóre, série ani srovnávání", "No scores, streaks or comparisons")}</li>
        </ul>
        <p class="avail">{L("Pokrok, Momentum a přehledy jsou v betě", "Progress, Momentum and reviews are in the beta")}</p>
      </div>
      <figure class="stage-shot">{phone(screen_progress(), L("Obrazovka Pokrok: 23 zaznamenaných výkonů od 14. 9. 2026, 18 jako hlavní operatér, Momentum za 12 týdnů a odkazy na přehledy, milníky, Chirurgickou cestu a osobní cíle. Ilustrace, ukázková data.", "Progress screen: 23 cases recorded since 14 September 2026, 18 as primary surgeon, 12 weeks of Momentum and links to reviews, milestones, Surgical Journey and personal goals. Illustration, sample data."))}<figcaption class="proto">{L("Pokrok · ukázková data", "Progress · sample data")}</figcaption></figure>
    </article>
  </div>
</section>

<!-- LOGBOOK -->
<section aria-labelledby="log-title" style="background:#EDF1EE">
  <div class="wrap split rev">
    <div class="split-copy reveal">
      <p class="label">{L("Deník", "Logbook")}</p>
      <h2 class="h2" id="log-title">{L("Vaše profesní historie, přehledně.", "Your professional history, at a glance.")}</h2>
      <p class="lead">{L("Každý zápis nese výkon, vaši přesnou roli, datum a délku. Najdete ho vyhledáváním nebo filtrem a vrátíte se k reflexi, kterou jste si k němu napsali.", "Every entry holds the procedure, your exact role, the date and the duration. Find it by search or filter and return to the reflection you wrote.")}</p>
      <ul class="facts">
        <li>{L("Přesné role, například Hlavní operatér pod dohledem", "Precise roles, such as Primary surgeon, supervised")}</li>
        <li>{L("Vyhledávání a filtry podle role a reflexe", "Search and filters by role and reflection")}</li>
        <li>{L("Kontroly výsledků po 14 a 30 dnech", "Outcome checks after 14 and 30 days")}</li>
        <li>{L("Přehled portfolia jako CSV nebo HTML", "Portfolio summary as CSV or HTML")}</li>
      </ul>
      <p class="avail">{L("Deník je v betě", "The Logbook is in the beta")}</p>
    </div>
    <figure class="split-shot">{phone(screen_logbook(), L("Obrazovka Deník: vyhledávání, filtry Vše, Hlavní operatér, Asistent a Reflexe, kontroly výsledků a výkony seskupené podle dnů. Ilustrace, ukázková data.", "Logbook screen: search, filters All, Primary surgeon, Assistant and Reflection, outcome checks and cases grouped by day. Illustration, sample data."))}<figcaption class="proto">{L("Deník · ukázková data", "Logbook · sample data")}</figcaption></figure>
  </div>
</section>

<!-- PLAYBOOK -->
<section class="playbook" id="playbook" aria-labelledby="pb-title">
  <div class="wrap">
    <div class="split">
      <div class="split-copy reveal">
        <p class="label">Playbook</p>
        <h2 class="h2" id="pb-title">{L("Vaše zkušenost, připravená na další výkon.", "Your experience, ready for the next case.")}</h2>
        <p class="pb-quote">{L("Ne databáze postupů. <span>Váš osobní pracovní prostor</span> ke každému výkonu.", "Not a database of procedures. <span>Your personal workspace</span> for each one.")}</p>
        <p class="note-line">{L("Playbook obsahuje jen to, co do něj sami napíšete. NextBlade negeneruje operační návody ani klinická doporučení.", "Your Playbook holds only what you write in it. NextBlade does not generate operative instructions or clinical guidance.")}</p>
      </div>
      <div class="shots-col">
        <div class="two-phones">
          {phone(screen_hub(), L("Hub výkonu Laparoskopická cholecystektomie: 45 zaznamenaných, 38 jako hlavní operatér, tlačítko Příprava, Můj Playbook, Reflexe, Zdroje a Historie v Deníku. Ilustrace, ukázková data.", "Procedure hub for laparoscopic cholecystectomy: 45 recorded, 38 as primary surgeon, a Prepare button, My Playbook, Reflections, Sources and Logbook history. Illustration, sample data."))}
          {phone(screen_prepare(), L("Příprava: checklist, cíl a poslední reflexe. Ilustrace, ukázková data.", "Prepare: checklist, goal and latest reflection. Illustration, sample data."))}
        </div>
        <p class="proto">{L("Hub výkonu a Příprava · ukázková data", "Procedure hub and Prepare · sample data")}</p>
      </div>
    </div>
    <div class="pb-cols reveal">
      <div><h3>{L("Poznámky a kroky", "Notes and steps")}</h3><p>{L("Vlastní postup, úskalí a checklist přípravy, jak vyhovují vám.", "Your own approach, pitfalls and preparation checklist, the way you work.")}</p></div>
      <div><h3>{L("Cíle a reflexe", "Goals and reflections")}</h3><p>{L("Osobní cíl na příští výkon a předchozí reflexe ke stejnému výkonu.", "A personal goal for next time and your earlier reflections on the same procedure.")}</p></div>
      <div><h3>{L("Osobní zdroje", "Personal sources")}</h3><p>{L("Odkazy na odborné zdroje, které si sami uložíte. Zůstávají jen ve vašem telefonu.", "Links to professional sources you save yourself. They stay on your phone.")}</p></div>
    </div>
    <p class="avail" style="margin-top:24px">{L("Playbook, hub výkonu, Příprava s checklistem a osobní zdroje jsou v betě", "Playbook, procedure hub, Prepare with checklist and personal sources are in the beta")}</p>
  </div>
</section>

<!-- PROGRESS & MOMENTUM -->
<section class="dark deep" id="pokrok" aria-labelledby="pk-title">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("Pokrok a Momentum", "Progress and Momentum")}</p>
      <h2 class="h2" id="pk-title">{L("Vidět, jak zkušenost roste.", "See your experience build up.")}</h2>
      <p class="lead">{L("Přesná čísla s jasně uvedeným obdobím a rytmus vaší práce za posledních dvanáct týdnů. Žádné skóre, žádné srovnávání s ostatními.", "Precise numbers with a clearly stated period, and the rhythm of your work over the last twelve weeks. No scores, no comparison with others.")}</p>
    </div>
    <div class="pk-grid">
      <div class="reveal">
        <p class="pk-period">{L("Od 14. 9. 2026 do dnes · ukázková data", "14 Sep 2026 to today · sample data")}</p>
        <p class="pk-numeral"><strong class="num">23</strong><span>{L("zaznamenaných výkonů", "cases recorded")}</span></p>
        <p class="pk-primary"><b class="num">18</b> {L("jako hlavní operatér", "as primary surgeon")}</p>
        <div class="triplet">
          <div><strong class="num">16</strong><span>{L("dnů s výkony", "days with cases")}</span></div>
          <div><strong class="num">11</strong><span>{L("týdnů s výkony", "weeks with cases")}</span></div>
          <div><strong class="num">16 h 41</strong><span>{L("známá délka, 21 z 23 výkonů", "known duration, 21 of 23 cases")}</span></div>
        </div>
      </div>
      <div class="mgrid-wrap">
        <div class="mgrid-head"><p class="label">Momentum · {L("12 týdnů", "12 weeks")}</p><p class="label">{L("po–ne", "Mon–Sun")}</p></div>
        <div class="mgrid" role="img" aria-label="{L('Momentum za 12 týdnů: výkony v 16 dnech, z toho 7 dnů se dvěma a více výkony; jeden týden bez výkonů. Ukázková data.', 'Momentum over 12 weeks: cases on 16 days, 7 of them with two or more cases; one week without cases. Sample data.')}">{momentum_big}</div>
        <p class="mlegend"><span><i style="background:var(--m0-d)"></i>0</span><span><i style="background:var(--m1-d)"></i>1</span><span><i style="background:var(--m2-d)"></i>{L("2+ výkonů za den", "2+ cases a day")}</span><span><i style="box-shadow:inset 0 0 0 2px var(--d-text)"></i>{L("dnes", "today")}</span><span><i style="box-shadow:inset 0 0 0 1.5px var(--d-hairline)"></i>{L("budoucnost", "future")}</span></p>
      </div>
    </div>
    <ul class="pk-rows reveal">
      <li><h3>{L("Přehled týdne a měsíce", "Weekly and monthly review")}</h3><span class="avail">{L("V betě", "In the beta")}</span><p>{L("Klidné shrnutí uplynulého týdne nebo měsíce: výkony, role, dny s výkony a známá délka.", "A calm summary of the past week or month: cases, roles, days with cases and known duration.")}</p></li>
      <li><h3>Momentum</h3><span class="avail">{L("V betě", "In the beta")}</span><p>{L("Kalendář rytmu vaší práce. Prázdné dny nejsou chyba ani dluh.", "A calendar of your working rhythm. Empty days are not a failure or a debt.")}</p></li>
      <li><h3>{L("Osobní cíle", "Personal goals")}</h3><span class="avail">{L("V betě", "In the beta")}</span><p>{L("Cíle, které si nastavíte sami, například podle vzdělávacího plánu.", "Goals you set yourself, for example from your training plan.")}</p></li>
    </ul>
    <p class="honest">{L("Počet výkonů popisuje, co jste zaznamenali. Není měřítkem chirurgické kvality ani kvalifikace. Známá délka není celkový operační čas: započítává jen výkony, u kterých jste délku zapsali.", "Case counts describe what you recorded. They do not measure surgical quality or qualification. Known duration is not total operating time: it only counts cases where you entered a duration.")}</p>
  </div>
</section>

<!-- JOURNEY & MILESTONES -->
<section aria-labelledby="jr-title">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("Chirurgická cesta a milníky", "Surgical Journey and milestones")}</p>
      <h2 class="h2" id="jr-title">{L("Šíře vaší zkušenosti v čase.", "The breadth of your experience over time.")}</h2>
      <p class="lead">{L("Chirurgická cesta ukazuje, v jakých oblastech a u kolika typů výkonů máte záznamy. Milníky připomínají okamžiky, které jste sami zaznamenali. Na konci roku vše shrne Můj rok na sále.", "Your Surgical Journey shows the areas and how many types of procedure you have records for. Milestones mark moments you recorded yourself. At the end of the year, My year in surgery brings it all together.")}</p>
    </div>
    <div class="journey-grid">
      <figure class="reveal">
        <svg class="jmap" viewBox="0 0 520 440" role="img" aria-label="{L('Mapa zaznamenané zkušenosti: čtyři oblasti. Hepatobiliární 4 typy výkonů, Břišní stěna 3, Traumatologie 2, Kolorektální 1 typ jen jako asistent. Ukázková data.', 'Map of recorded experience: four areas. Hepatobiliary 4 procedure types, Abdominal wall 3, Trauma 2, Colorectal 1 type as assistant only. Sample data.')}">
          <line class="axis" x1="260" y1="70" x2="260" y2="370"/><line class="axis" x1="90" y1="220" x2="430" y2="220"/>
          <circle class="ring" cx="260" cy="220" r="38"/>
          <circle class="node n1" cx="260" cy="70" r="40"/><text x="260" y="70">4</text>
          <circle class="node n2" cx="430" cy="220" r="33"/><text x="430" y="220">3</text>
          <circle class="node n3" cx="260" cy="370" r="27"/><text x="260" y="370">2</text>
          <circle class="node open n4" cx="90" cy="220" r="22"/><text class="node-open-t" x="90" y="220">1</text>
          <text class="lbl" x="318" y="58" style="text-anchor:start">{L("Hepatobiliární", "Hepatobiliary")}</text><text class="lbl-s" x="318" y="78" style="text-anchor:start">{L("4 typy výkonů", "4 procedure types")}</text>
          <text class="lbl" x="430" y="276">{L("Břišní stěna", "Abdominal wall")}</text><text class="lbl-s" x="430" y="296">{L("3 typy", "3 types")}</text>
          <text class="lbl" x="316" y="362" style="text-anchor:start">{L("Traumatologie", "Trauma")}</text><text class="lbl-s" x="316" y="382" style="text-anchor:start">{L("2 typy", "2 types")}</text>
          <text class="lbl" x="90" y="266">{L("Kolorektální", "Colorectal")}</text><text class="lbl-s" x="90" y="286">{L("jen jako asistent", "assistant only")}</text>
        </svg>
        <figcaption class="proto" style="justify-content:center;width:100%;margin-top:12px">{L("Chirurgická cesta · ukázková data", "Surgical Journey · sample data")}</figcaption>
      </figure>
      <div class="reveal">
        <p class="label" style="margin-bottom:18px">{L("Milníky · ukázková data", "Milestones · sample data")}</p>
        <ol class="timeline">
          <li class="done"><strong class="num">100</strong><span><b>{L("zaznamenaných výkonů", "cases recorded")}</b>{L("listopad 2026", "November 2026")}</span></li>
          <li class="done"><strong class="num">50</strong><span><b>{L("výkonů jako hlavní operatér", "cases as primary surgeon")}</b>{L("září 2026", "September 2026")}</span></li>
          <li class="done"><strong class="num">25</strong><span><b>{L("Laparoskopická cholecystektomie jako hlavní operatér", "Laparoscopic cholecystectomy as primary surgeon")}</b>{L("duben 2026", "April 2026")}</span></li>
        </ol>
        <p class="body" style="margin-top:28px;font-size:15px">{L("Zaznamenaná zkušenost není ověřená odborná způsobilost. Chirurgická cesta nic nehodnotí, jen ukazuje, co jste zapsali.", "Recorded experience is not verified competence. Your Surgical Journey rates nothing; it only shows what you logged.")}</p>
        <p class="avail" style="margin-top:16px">{L("Chirurgická cesta, milníky a Můj rok na sále jsou v betě", "Surgical Journey, milestones and My year in surgery are in the beta")}</p>
      </div>
    </div>
  </div>
</section>

<!-- SHARE -->
<section class="dark share" aria-labelledby="sh-title">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">NextBlade Share</p>
      <h2 class="h2" id="sh-title">{L("Když se chcete podělit.", "When you want to share.")}</h2>
      <p class="lead">{L("Z týdenního či měsíčního přehledu, z milníku nebo z ročního shrnutí vytvoříte kartu pro Stories nebo Feed. Ve dvou stylech, Dark Signature a Light Editorial. Nic se nesdílí samo.", "Turn a weekly or monthly review, a milestone or your year into a card for Stories or Feed, in two styles: Dark Signature and Light Editorial. Nothing is ever shared automatically.")}</p>
    </div>
    <div class="share-rail" role="list">
      <figure class="story" role="listitem"><img src="{ASSET}share/week-dark-story-{LANG}.webp" width="640" height="1138" loading="lazy" decoding="async" alt="{L('Karta Můj týden na sále, styl Dark Signature, formát Stories: 12 zaznamenaných výkonů, 7 jako operatér, 20 h 15 min evidovaný čas. Ukázková data.', 'My week in theatre card, Dark Signature style, Stories format: 12 cases recorded, 7 as surgeon, 20 h 15 min recorded time. Sample data.')}"><figcaption><b>{L("Můj týden na sále", "My week in theatre")}</b>Dark Signature · Stories</figcaption></figure>
      <figure class="feed" role="listitem"><img src="{ASSET}share/month-light-feed-{LANG}.webp" width="640" height="800" loading="lazy" decoding="async" alt="{L('Karta Můj měsíc na sále, styl Light Editorial, formát Feed: 47 zaznamenaných výkonů za říjen 2026. Ukázková data.', 'My month in theatre card, Light Editorial style, Feed format: 47 cases recorded in October 2026. Sample data.')}"><figcaption><b>{L("Můj měsíc na sále", "My month in theatre")}</b>Light Editorial · Feed</figcaption></figure>
      <figure class="feed" role="listitem"><img src="{ASSET}share/milestone-dark-feed-{LANG}.webp" width="640" height="800" loading="lazy" decoding="async" alt="{L('Karta milníku 100 zaznamenaných výkonů, styl Dark Signature, formát Feed. Ukázková data.', 'Milestone card, 100 cases recorded, Dark Signature style, Feed format. Sample data.')}"><figcaption><b>{L("Osobní milník", "Personal milestone")}</b>Dark Signature · Feed</figcaption></figure>
      <figure class="story" role="listitem"><img src="{ASSET}share/milestone-proc-light-story-{LANG}.webp" width="640" height="1138" loading="lazy" decoding="async" alt="{L('Karta milníku u konkrétního výkonu, styl Light Editorial, formát Stories. Ukázková data.', 'Procedure milestone card, Light Editorial style, Stories format. Sample data.')}"><figcaption><b>{L("Milník výkonu", "Procedure milestone")}</b>Light Editorial · Stories</figcaption></figure>
    </div>
    <div class="share-foot">
      <p class="proto">{L("Skutečné exporty z aplikace · ukázková data", "Real exports from the app · sample data")}</p>
      <p class="avail">{L("Sdílení karet je v betě", "Card sharing is in the beta")}</p>
    </div>
  </div>
</section>

<!-- SMART HELPERS -->
<section aria-labelledby="in-title">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("Chytří pomocníci", "Smart helpers")}</p>
      <h2 class="h2" id="in-title">{L("Chytré tam, kde šetří čas. Nic víc.", "Smart where it saves time. Nothing more.")}</h2>
      <p class="lead">{L("Pomocné funkce běží jen ve vašem telefonu a nic neodesílají. Nikdy nedávají klinická doporučení.", "Helper features run only on your phone and send nothing anywhere. They never give clinical advice.")}</p>
    </div>
    <ul class="intel reveal">
      <li><h3>{L("Vyhledávání výkonů", "Procedure search")}</h3><p>{L("Najde výkon podle názvu, zkratky nebo běžného označení, i když ho napíšete jinak než v katalogu.", "Finds a procedure by name, abbreviation or common shorthand, even if you write it differently from the catalogue.")}</p><span class="avail">{L("V betě", "In the beta")}</span></li>
      <li><h3>{L("Okamžitá zpětná vazba", "Instant feedback")}</h3><p>{L("Po uložení výkonu jedna krátká věcná věta o vaší zaznamenané zkušenosti. Žádné hodnocení.", "After you save a case, one short factual sentence about your recorded experience. No ratings.")}</p><span class="avail">{L("V betě", "In the beta")}</span></li>
      <li><h3>{L("Chytrá připomenutí", "Smart reminders")}</h3><p>{L("Volitelné připomenutí uzavřít den a týdenní přehled. Plánují se v telefonu a ve výchozím stavu neobsahují názvy výkonů.", "Optional reminders to close the day and for your weekly review. They are scheduled on the phone and by default contain no procedure names.")}</p><span class="avail">{L("V betě", "In the beta")}</span></li>
    </ul>
  </div>
</section>

<!-- PRIVACY -->
<section class="privacy" id="soukromi" aria-labelledby="pv-title">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("Soukromí od návrhu", "Privacy by design")}</p>
      <h2 class="h2" id="pv-title">{L("Vaše data patří vám. A zůstávají u vás.", "Your data is yours. And it stays with you.")}</h2>
      <p class="lead">{L("NextBlade je postavený local-first: deník je uložený ve vašem telefonu, ne na našem serveru.", "NextBlade is local-first: your logbook is stored on your phone, not on our server.")}</p>
    </div>
    <ul class="priv-grid reveal">
      <li><h3>{L("Data v telefonu", "Data on your phone")}</h3><p>{L("Beta nemá účet ani synchronizaci a nic neodesílá na server. Neobsahuje analytiku, reklamy ani externí AI.", "The beta has no account and no sync and sends nothing to any server. It contains no analytics, ads or external AI.")}</p></li>
      <li><h3>{L("Bez identifikace pacientů", "No patient identifiers")}</h3><p>{L("O pacientovi lze zapsat jen věkovou skupinu, pohlaví a ASA. Pole pro jméno, rodné číslo ani číslo chorobopisu neexistuje a aplikace upozorní, když poznámka vypadá jako identifikátor.", "For patients, only the age band, sex and ASA can be recorded. There is no field for a name, national ID or record number, and the app warns you if a note looks like an identifier.")}</p></li>
      <li><h3>{L("Záloha pod vaší kontrolou", "Backups in your hands")}</h3><p>{L("Zálohu vytváříte sami a sami rozhodnete, kam ji uložíte. Soubor zálohy není šifrovaný, uchovávejte ho proto soukromě a nesdílejte ho.", "You create backups yourself and choose where they go. The backup file is not encrypted, so keep it private and do not share it.")}</p></li>
      <li><h3>{L("Systémová záloha telefonu", "Your phone's system backup")}</h3><p>{L("Pokud ji máte zapnutou, může obsahovat databázi aplikace. Její rozsah a šifrování určuje operační systém, ne NextBlade.", "If it is turned on, it may contain the app's database. Its scope and encryption are decided by the operating system, not by NextBlade.")}</p></li>
      <li><h3>{L("Oznámení jen v telefonu", "Notifications stay on the phone")}</h3><p>{L("Připomenutí se plánují lokálně v telefonu a ve výchozím stavu neobsahují názvy výkonů.", "Reminders are scheduled locally on the phone and by default contain no procedure names.")}</p></li>
      <li><h3>{L("Zámek a smazání", "Lock and delete")}</h3><p>{L("Aplikaci lze zamknout biometrií nebo kódem zařízení. Jedním krokem v Nastavení smažete celý deník z telefonu. Zálohy uložené mimo aplikaci smažte sami.", "Lock the app with biometrics or your device passcode. One step in Settings deletes the whole logbook from your phone. Delete any backups you saved elsewhere yourself.")}</p></li>
    </ul>
    <p class="fine">{L("Tento web nepoužívá analytiku ani cookies a písma načítá z vlastního serveru. Údaje z formuláře pro přístup k betě zpracovává služba Formspree a používáme je jen ke komunikaci o betě. Pokud nám posíláte zpětnou vazbu nebo snímky obrazovky, nepřikládejte údaje o pacientech ani soubory záloh. NextBlade slouží k osobnímu vzdělávání a dokumentaci. Není zdravotnickým prostředkem, nenahrazuje oficiální logbook a nehodnotí chirurgickou způsobilost.", "This website uses no analytics or cookies and serves its fonts itself. Details from the beta access form are processed by Formspree and used only to contact you about the beta. If you send feedback or screenshots, please leave out patient details and backup files. NextBlade is for personal education and documentation. It is not a medical device, does not replace an official logbook and does not assess surgical competence.")}</p>
  </div>
</section>

<!-- CLINICS -->
<section class="dark" id="kliniky" aria-labelledby="cl-title">
  <div class="wrap clinic-grid">
    <div class="reveal" style="display:grid;gap:24px;align-content:start">
      <p class="label">{L("Pro kliniky a nemocnice", "For clinics and hospitals")}</p>
      <h2 class="h2" id="cl-title">{L("Profesní benefit, který lékaři skutečně používají.", "A professional benefit doctors actually use.")}</h2>
      <p class="lead">{L("NextBlade může být součástí péče o profesní rozvoj vašich chirurgů, zejména těch na začátku kariéry. Data zůstávají každému lékaři.", "NextBlade can be part of how you support your surgeons' professional development, especially early in their careers. The data stays with each doctor.")}</p>
      <ul class="audience">
        <li>{L("Chirurgická oddělení", "Surgical departments")}</li><li>{L("Traumatologie", "Trauma units")}</li><li>{L("Chirurgické kliniky", "Surgical clinics")}</li><li>{L("Nemocnice a skupiny", "Hospitals and groups")}</li><li>{L("Vzdělávací instituce", "Training institutions")}</li>
      </ul>
      <div class="ctas" style="margin-top:8px"><a class="btn btn-primary" href="mailto:hello@nextblade.app?subject={L('NextBlade%20pro%20kliniky', 'NextBlade%20for%20clinics')}">{L("Domluvit spolupráci", "Talk to us")}{ICON_ARROW}</a></div>
    </div>
    <div class="reveal">
      <ul class="promise">
        <li><h3>{L("Podpora profesního rozvoje", "Support for professional development")}</h3><p>{L("Osobní reflexe a příprava jako přirozená součást práce.", "Personal reflection and preparation as a natural part of the work.")}</p></li>
        <li><h3>{L("Mladí chirurgové", "Surgeons in training")}</h3><p>{L("Přehled o vlastní zaznamenané zkušenosti v průběhu vzdělávání.", "An overview of their own recorded experience throughout training.")}</p></li>
        <li><h3>{L("Kontinuita vzdělávání", "Continuity of learning")}</h3><p>{L("Zkušenost z jednoho výkonu se přenáší do přípravy na další.", "What they learn from one case carries into preparing for the next.")}</p></li>
        <li><h3>{L("Moderní pracoviště", "A modern workplace")}</h3><p>{L("Kvalitní nástroj jako součást atraktivity zaměstnavatele.", "A well-made tool as part of what makes an employer attractive.")}</p></li>
      </ul>
      <p class="not-promise"><b>{L("Co nenabízíme:", "What we do not offer:")}</b> {L("manažerský přehled, centrální přístup k osobním datům lékařů ani napojení na nemocniční systémy. Podmínky spolupráce řešíme individuálně.", "a management dashboard, central access to doctors' personal data or integration with hospital systems. Terms are agreed individually.")}</p>
    </div>
  </div>
</section>

<!-- ACCESS -->
<section id="pristup" aria-labelledby="ac-title">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("Přístup", "Access")}</p>
      <h2 class="h2" id="ac-title">{L("Vyzkoušejte NextBlade v betě.", "Try NextBlade in the beta.")}</h2>
      <p class="lead">{L("Betu testuje malá skupina chirurgů. Je zdarma a vaše zpětná vazba přímo ovlivní, co postavíme dál.", "A small group of surgeons is testing the beta. It is free, and your feedback directly shapes what we build next.")}</p>
    </div>
    <div class="access-grid">
      <div class="reveal">
        <ul class="platforms">
          <li><b>Android</b><span>{L("Uzavřená beta, verze 0.2.0. Stažení je chráněné heslem, které dostanou testeři.", "Closed beta, version 0.2.0. The download is password protected; testers receive the password.")}</span></li>
          <li><b>iPhone</b><span>{L("Zatím není k dispozici. Pokud o něj máte zájem, uveďte to ve formuláři.", "Not available yet. If you would like it, say so in the form.")}</span></li>
          <li><b>{L("Novinky ve verzi 0.2.0", "New in 0.2.0")}</b><span>{L("Nový vzhled Signature s logem Signature Blade, obrazovka Dnes, Momentum, týdenní a měsíční přehledy, milníky, Chirurgická cesta, Můj rok na sále, Příprava v Playbooku, osobní zdroje a sdílení karet.", "The new Signature look with the Signature Blade logo, the Today screen, Momentum, weekly and monthly reviews, milestones, Surgical Journey, My year in surgery, Prepare in the Playbook, personal sources and card sharing.")}</span></li>
        </ul>
        <ol class="steps">
          <li>{L("Požádejte o přístup formulářem. Heslo ke stažení posíláme testerům e-mailem.", "Request access with the form. We email the download password to testers.")}</li>
          <li>{L("V telefonu s Androidem otevřete beta.nextblade.app a zadejte heslo.", "On your Android phone, open beta.nextblade.app and enter the password.")}</li>
          <li>{L("Stáhněte a nainstalujte aplikaci. Android se může zeptat na povolení instalace z tohoto zdroje.", "Download and install the app. Android may ask you to allow installs from this source.")}</li>
        </ol>
        <p style="margin-top:28px"><a class="btn btn-ghost" href="https://beta.nextblade.app/">{L("Mám heslo, stáhnout Android betu", "I have the password, download the beta")}{ICON_ARROW}</a></p>
      </div>
      <form class="form reveal" id="beta-form" novalidate>
        <h3>{L("Požádat o přístup", "Request access")}</h3>
        <p class="intro">{L("Ozveme se vám e-mailem.", "We will get back to you by email.")}</p>
        <div class="row-2">
          <div class="field"><label for="f-name">{L("Jméno", "Name")}</label><input id="f-name" name="name" type="text" autocomplete="name" required maxlength="120" aria-describedby="e-name"><p class="err" id="e-name"></p></div>
          <div class="field"><label for="f-email">E-mail</label><input id="f-email" name="email" type="email" autocomplete="email" required maxlength="200" aria-describedby="e-email"><p class="err" id="e-email"></p></div>
        </div>
        <div class="row-2">
          <div class="field"><label for="f-spec">{L("Obor", "Specialty")}</label>
            <select id="f-spec" name="specialty" required aria-describedby="e-spec"><option value="">{L("Vyberte…", "Choose…")}</option>
            {L("<option>Všeobecná chirurgie</option><option>Traumatologie / ortopedie</option><option>Cévní chirurgie</option><option>Plastická chirurgie / chirurgie ruky</option><option>Urologie</option><option>Gynekologie</option><option>Jiný chirurgický obor</option>", "<option>General surgery</option><option>Trauma / orthopaedics</option><option>Vascular surgery</option><option>Plastic / hand surgery</option><option>Urology</option><option>Gynaecology</option><option>Other surgical specialty</option>")}
            </select><p class="err" id="e-spec"></p></div>
          <div class="field"><label for="f-stage">{L("Fáze kariéry", "Career stage")}</label>
            <select id="f-stage" name="career_stage" required aria-describedby="e-stage"><option value="">{L("Vyberte…", "Choose…")}</option>
            {L("<option>Student medicíny</option><option>Rezident / v přípravě</option><option>Fellow</option><option>Atestovaný chirurg</option>", "<option>Medical student</option><option>Resident / trainee</option><option>Fellow</option><option>Consultant / attending</option>")}
            </select><p class="err" id="e-stage"></p></div>
        </div>
        <div class="field"><label for="f-country">{L("Země", "Country")}</label><input id="f-country" name="country" type="text" autocomplete="country-name" required maxlength="80" aria-describedby="e-country"><p class="err" id="e-country"></p></div>
        <div class="field"><label for="f-feedback">{L("Telefon a poznámka", "Phone and note")} <span class="opt">{L("(nepovinné, např. Android nebo iPhone)", "(optional, e.g. Android or iPhone)")}</span></label><textarea id="f-feedback" name="feedback" maxlength="1000"></textarea></div>
        <div class="hp" aria-hidden="true"><label for="f-company">{L("Toto pole nechte prázdné", "Leave this field empty")}</label><input id="f-company" name="_gotcha" type="text" tabindex="-1" autocomplete="off"></div>
        <div class="field"><label class="check"><input type="checkbox" id="f-consent" name="beta_contact" value="yes" required aria-describedby="e-consent"><span>{L("Souhlasím, aby mě NextBlade na těchto údajích kontaktoval ohledně bety.", "I agree that NextBlade may contact me at these details about the beta.")}</span></label><p class="err" id="e-consent"></p></div>
        <label class="check"><input type="checkbox" name="marketing_consent" value="yes"><span>{L("Nepovinné: občas mi pošlete novinky o produktu. Odhlásit se mohu kdykoli.", "Optional: send me occasional product news. I can unsubscribe at any time.")}</span></label>
        <button class="btn btn-primary" type="submit" id="beta-submit">{L("Požádat o pozvánku", "Request an invite")}{ICON_ARROW}</button>
        <div class="form-status" id="form-status" role="status" aria-live="polite"></div>
        <p class="form-fine">{L("Nevyplňujte prosím žádné údaje o pacientech. Vaše údaje použijeme jen pro betu.", "Please do not include any patient information. We use your details only for the beta.")}</p>
      </form>
    </div>
  </div>
</section>

<!-- FAQ -->
<section class="faq" aria-labelledby="faq-title" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><p class="label">FAQ</p><h2 class="h2" id="faq-title">{L("Časté otázky", "Frequently asked questions")}</h2></div>
    <div class="faq-list">
      <details><summary>{L("Na kterých telefonech NextBlade funguje?", "Which phones does NextBlade run on?")}</summary><p>{L("Testovací verze je zatím jen pro Android. Verzi pro iPhone připravujeme.", "The test version is Android only for now. An iPhone version is in preparation.")}</p></details>
      <details><summary>{L("Potřebuji účet?", "Do I need an account?")}</summary><p>{L("Ne. Beta nepotřebuje účet a záznamy ukládá jen ve vašem telefonu. Pro přechod na jiný telefon použijte zálohu.", "No. The beta needs no account and stores your records only on your phone. Use a backup to move to another phone.")}</p></details>
      <details><summary>{L("Nahrazuje NextBlade oficiální logbook?", "Does it replace an official logbook?")}</summary><p>{L("Ne. NextBlade je osobní deník pro vaše vlastní vzdělávání a funguje vedle oficiálních logbooků.", "No. NextBlade is a personal log for your own learning and works alongside official logbooks.")}</p></details>
      <details><summary>{L("Je NextBlade zdravotnický prostředek?", "Is NextBlade a medical device?")}</summary><p>{L("Ne. Nedává klinická doporučení a nehodnotí vaši způsobilost. Playbook obsahuje jen to, co do něj sami napíšete.", "No. It gives no clinical recommendations and does not assess your competence. The Playbook contains only what you write in it.")}</p></details>
      <details><summary>{L("Které obory podporuje?", "Which specialties does it support?")}</summary><p>{L("Katalog výkonů zatím pokrývá hlavně všeobecnou chirurgii a traumatologii s ortopedií. Vlastní výkony si můžete přidat.", "The procedure catalogue currently covers mainly general surgery and trauma and orthopaedics. You can add your own procedures.")}</p></details>
      <details><summary>{L("Kolik to stojí?", "What does it cost?")}</summary><p>{L("Beta je zdarma. Ceny pro veřejnou verzi oznámíme později.", "The beta is free. Pricing for the public version will be announced later.")}</p></details>
    </div>
  </div>
</section>

<!-- FINAL CTA -->
<section class="dark final" aria-labelledby="fin-title">
  <svg class="growth" viewBox="0 0 1200 200" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="g1" d="M0 196 C 420 190, 820 140, 1200 20"/><path class="g2" d="M0 200 C 480 198, 860 160, 1200 70"/></svg>
  <div class="wrap">
    <h2 id="fin-title">Every case,<br><em>a little better.</em></h2>
    <p class="lead" style="margin-top:24px">{L("Začněte zaznamenávat svou zkušenost ještě dnes.", "Start recording your experience today.")}</p>
    <div class="ctas"><a class="btn btn-primary" href="#pristup">{L("Získat přístup k betě", "Get beta access")}{ICON_ARROW}</a></div>
  </div>
</section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div><a href="#top" class="brand"><img src="{ASSET}logo-symbol.svg" alt="" width="36" height="36">NextBlade</a><p>Every case, a little better.</p></div>
      <div><h2 class="foot-h">{L("Produkt", "Product")}</h2><ul><li><a href="#produkt">{L("Jak funguje", "How it works")}</a></li><li><a href="#playbook">Playbook</a></li><li><a href="#pokrok">{L("Pokrok", "Progress")}</a></li><li><a href="#pristup">{L("Přístup k betě", "Beta access")}</a></li></ul></div>
      <div><h2 class="foot-h">{L("Společnost", "Company")}</h2><ul><li><a href="#kliniky">{L("Pro kliniky", "For clinics")}</a></li><li><a href="#soukromi">{L("Soukromí", "Privacy")}</a></li><li><a href="mailto:hello@nextblade.app">hello@nextblade.app</a></li><li><a href="{other}" hreflang="{L('en', 'cs')}" lang="{L('en', 'cs')}">{L("English", "Česky")}</a></li></ul></div>
    </div>
    <div class="foot-bottom"><span>© 2026 NextBlade</span><span>{L("Pro osobní vzdělávání a dokumentaci. Neslouží k rozhodování o péči o pacienty.", "For personal education and documentation only. Not for patient-care decisions.")}</span></div>
  </div>
</footer>
<script src="{ASSET}main.js" defer></script>
</body>
</html>
"""


def build() -> None:
    global LANG, ASSET
    for lang, out, asset in (("en", ROOT / "index.html", "assets/"), ("cs", ROOT / "cs" / "index.html", "../assets/")):
        LANG, ASSET = lang, asset
        out.write_text(page(), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


ASSET = "assets/"

if __name__ == "__main__":
    build()
