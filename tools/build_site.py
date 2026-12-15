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

# Day calendar (Kalendář dní): 12 weeks x 7 days, Mon..Sun. 0 none, 1-4 = 1, 2, 3, 4+ cases, t today, f upcoming.
MOMENTUM = ["1010000", "0020000", "0101010", "0000000", "0200100", "1000000",
            "0030000", "0001102", "0100000", "0020000", "0000310", "21tffff"]


def momentum_cells(animated: bool) -> str:
    weeks = []
    n = 0
    for w in MOMENTUM:
        cells = []
        for c in w:
            cls = {"0": "", "1": "l1", "2": "l2", "3": "l3", "4": "l4", "t": "t", "f": "f"}[c]
            style = f' style="--d:{n}"' if animated else ""
            cells.append(f'<i class="{cls}"{style}></i>' if cls else f"<i{style}></i>")
            n += 1
        weeks.append(f'<div class="wk">{"".join(cells)}</div>')
    return "".join(weeks)


def role_chart() -> str:
    """Pokrok "Cases over time · 12 months": stacked columns, surgeon + assisting, count on top."""
    top = max(a + b for a, b in zip(YEAR_PRIMARY, YEAR_ASSIST))
    cols = []
    for p_, a_, m in zip(YEAR_PRIMARY, YEAR_ASSIST, months_short()):
        t = p_ + a_
        cols.append(
            f'<span><i class="op" style="height:{p_ / top * 82:.1f}%"></i>'
            f'<i class="as" style="height:{a_ / top * 82:.1f}%"></i>'
            f'<em class="num">{t}</em><small>{m}</small></span>')
    return f'<div class="rchart">{"".join(cols)}</div>'


def phone(inner: str, label: str, dark=False) -> str:
    cls = "app dk" if dark else "app"
    return (f'<div class="phone" role="img" aria-label="{label}">'
            f'<div class="scr"><div class="{cls}" aria-hidden="true">{inner}</div></div></div>')


def proto_label() -> str:
    return f'<p class="proto">{L("Ilustrace obrazovky · ukázková data", "Screen illustration · sample data")}</p>'


# ----------------------------------------------------------------------------- R+ screens

# Sample data shared by the phone illustrations and the Progress section (one consistent story).
YEAR_PRIMARY = [4, 6, 6, 5, 6, 7, 7, 3, 1, 8, 6, 1]
YEAR_ASSIST = [0, 2, 0, 3, 1, 0, 0, 5, 5, 0, 3, 1]
MONTHS_SHORT = (["Led", "Úno", "Bře", "Dub", "Kvě", "Čvn", "Čvc", "Srp", "Zář", "Říj", "Lis", "Pro"],
                ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])


def months_short() -> list:
    return MONTHS_SHORT[0] if LANG == "cs" else MONTHS_SHORT[1]


def year_bars() -> str:
    """Home "Your year by month": one teal bar per month, December still running."""
    totals = [a + b for a, b in zip(YEAR_PRIMARY, YEAR_ASSIST)]
    top = max(totals)
    bars = "".join(
        f'<span><i style="height:{max(4, round(t / top * 100))}%"></i><small>{m}</small></span>'
        for t, m in zip(totals, months_short()))
    return f'<div class="ybars">{bars}</div>'


def home_header(greet: str) -> str:
    return (
        f'<div class="h1">{GROWTH_SMALL}{status_bar()}'
        f'<div class="br"><img src="{ASSET}logo-symbol.svg" alt="">NextBlade<span class="gear"></span></div>'
        f'<div class="gr"><span data-greet>{greet}</span>, <em>{L("Tomáši", "Tom")}</em></div>'
        f'<div class="dt" data-today>{L("čtvrtek 3. prosince", "Thursday, 3 December")}</div></div>')


def next_milestone() -> str:
    return (
        f'<div class="sl" style="border:0">{L("Další milník", "Next milestone")}<span></span></div>'
        '<div class="ms">'
        f'<div class="ms-h"><b>{L("Laparoskopická cholecystektomie", "Laparoscopic cholecystectomy")}</b><strong class="num">44 / 50</strong></div>'
        '<div class="bar"><i style="width:88%"></i></div>'
        f'<p>{L("Do 50 jako operatér zbývá 6. Poslední milník: 25× Plastika tříselné kýly (5. 11.).", "6 more as surgeon to reach 50. Latest milestone: 25× Inguinal hernia repair (5 Nov).")}</p>'
        '</div>')


def today_block(n: int, rows_: list, more: bool) -> str:
    word = L("výkony" if n < 5 else "výkonů", "cases")
    out = f'<div class="sl" style="border:0">{L("Dnes", "Today")} · {n} {word}<em>{L("Uzavřít den", "Close the day")}</em></div>'
    out += "".join(row(t, m, lead=ld) for t, m, ld in rows_)
    if more:
        out += f'<div class="more">{L(f"Zobrazit všechny {n} dnešní výkony", f"Show all {n} cases from today")}</div>'
    return out


def overview(month: int) -> str:
    return (
        f'<div class="sl" style="border:0">{L("Váš přehled", "Your overview")}<em>{L("Pokrok", "Progress")}</em></div>'
        f'<div class="bign"><strong class="num">80</strong><span>{L("výkonů letos", "cases this year")}</span></div>'
        f'<div class="prim">{L("Loni ke stejnému dni: 71", "Last year by this date: 71")}</div>'
        '<div class="trip">'
        f'<div><strong class="num">186</strong>{L("celkem", "in total")}</div>'
        f'<div><strong class="num">{month}</strong>{L("tento měsíc", "this month")}</div>'
        f'<div><strong>{L("dnes", "today")}</strong>{L("poslední výkon", "latest case")}</div></div>')


def screen_today(dark=False, evening=True) -> str:
    """Home (Dnes) in NextBlade 1.0: today's cases first (max 3 + link), then the long-term overview."""
    greet = L("Dobrý večer", "Good evening") if evening else L("Dobrý den", "Good afternoon")
    cta = f'<div class="cta">{L("Zapsat výkon", "Log case")}<span class="plus"></span></div>'
    op, asst = L("Operatér", "Surgeon"), L("Asistent", "Assistant")
    chole = (L("Cholecystektomie laparoskopicky", "Laparoscopic cholecystectomy"), f"{op} · 62 min", "dot")
    hernia = (L("Plastika tříselné kýly", "Inguinal hernia repair"), f"{op} · 48 min", "dot")
    appx = (L("Apendektomie laparoskopicky", "Laparoscopic appendectomy"), f"{asst} · 35 min", "dot o")
    if not dark:
        body = today_block(2, [chole, hernia], False) + overview(2) + (
            f'<div class="sl" style="border:0">{L("Váš rok po měsících", "Your year by month")}<span></span></div>'
            + year_bars())
    else:
        # A busy day: three of four cases, a link to the rest, the overview below.
        body = today_block(4, [chole, hernia, appx], True) + overview(4) + next_milestone()
    return home_header(greet) + '<div class="bd">' + body + '</div><div class="foot">' + cta + '</div>' + tab_bar(0)


def screen_logbook() -> str:
    return (
        status_bar() + '<div class="bd">'
        f'<div class="ttl">{L("Deník", "Logbook")}</div>'
        f'<div class="search">{L("Hledat výkon", "Search cases")}</div>'
        f'<div class="chips"><span class="on">{L("Vše", "All")}</span><span>{L("Operatér", "Surgeon")}</span><span>{L("Asistent", "Assistant")}</span><span>{L("Reflexe", "Reflection")}</span></div>'
        + row(L("Kontroly výsledků", "Outcome checks"), "", "19", lead="dot", trail_cls="al")
        + f'<div class="sl">{L("Dnes", "Today")}<em style="color:#5C6B67">{L("čt 3. 12.", "Thu 3 Dec")}</em></div>'
        + row(L("Cholecystektomie laparoskopicky", "Laparoscopic cholecystectomy"), L("Operatér · 62 min · Reflexe", "Surgeon · 62 min · Reflection"), lead="dot")
        + row(L("Tříselná kýla – Lichtenstein", "Inguinal hernia – Lichtenstein"), L("Operatér · 48 min", "Surgeon · 48 min"), lead="dot")
        + f'<div class="sl">{L("Včera", "Yesterday")}<em style="color:#5C6B67">{L("st 2. 12.", "Wed 2 Dec")}</em></div>'
        + row(L("Osteosyntéza hlezna (ORIF)", "Ankle fracture ORIF"), L("Operatér · 95 min · Reflexe", "Surgeon · 95 min · Reflection"), lead="dot")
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
        f'<div class="prim"><b>18</b> {L("jako operatér", "as surgeon")}</div>'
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
        f'<div><strong class="num">38</strong>{L("jako operatér", "as surgeon")}</div>'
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
        f'<div class="seg"><span class="on">{L("Operatér", "Surgeon")}</span><span>{L("Asistent", "Assistant")}</span></div>'
        f'<div class="note" style="margin:0">{L("Předvyplněno z posledního výkonu.", "Pre-filled from your last case.")}</div>'
        f'<div class="kv"><span class="per">{L("Datum", "Date")}</span><b data-today-short>{L("3. 12. 2026", "3 Dec 2026")}</b></div>'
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
 {{"@type":"SoftwareApplication","name":"NextBlade","operatingSystem":"Android","applicationCategory":"BusinessApplication","description":"{L('Osobní operační deník a Playbook pro chirurgy. Verze 1.0, zdarma.', 'A personal surgical logbook and Playbook for surgeons. Version 1.0, free.')}","inLanguage":"{LANG}"}}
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
      <p class="maker"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4 9.5 14.5M20 4c-4 .5-9 3-12 7l-3 7 7-3c4-3 6.5-8 7-12z"/></svg>{L("Od chirurga pro chirurgy", "Made by a surgeon, for surgeons")}</p>
      <h1 id="hero-title"><span class="label hero-kicker">{L("Operační deník a osobní Playbook pro chirurgy", "Surgical logbook and personal Playbook for surgeons")}</span>Every case,<br><em>a little better.</em></h1>
      <p class="lead">{L("<strong>Vaše výkony. Vaše zkušenost.</strong> Zapište si každý výkon a svou roli, připravte se podle vlastních poznámek a hned na úvodní obrazovce uvidíte, kolik toho máte za sebou.", "<strong>Your cases. Your experience.</strong> Log every case and your role, prepare with your own notes and see on the Home screen how much you have done.")}</p>
      <div class="ctas">
        <a class="btn btn-primary" href="#pristup">{L("Získat přístup", "Get access")}{ICON_ARROW}</a>
        <a class="btn btn-ghost" href="#produkt">{L("Jak NextBlade funguje", "See how it works")}</a>
      </div>
      <p class="hero-meta"><span>{L("Verze 1.0 pro Android", "Version 1.0 for Android")}</span><span>{L("iPhone připravujeme", "iPhone in preparation")}</span><span>{L("Deník zůstává v telefonu", "Your logbook stays on your phone")}</span></p>
    </div>
    <figure class="hero-shot">
      {phone(screen_today(), L("Úvodní obrazovka Dnes: pozdrav, nahoře dva dnešní výkony s odkazem Uzavřít den, pod nimi Váš přehled s 80 výkony letos a 186 celkem, rok po měsících a tlačítko Zapsat výkon. Ilustrace, ukázková data.", "Home screen: greeting, two cases today at the top with Close the day, then Your overview with 80 cases this year and 186 in total, the year by month and the Log case button. Illustration, sample data."))}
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
      <p class="origin">{L("NextBlade vytvořil chirurg, nejdřív pro svůj vlastní operační deník, potom pro kolegy.", "NextBlade was built by a surgeon, first for his own operative log, then for his colleagues.")}</p>
    </div>
    <ul class="is-not reveal">
      <li class="yes"><span>{L("Je", "It is")}</span><span>{L("Soukromý deník v telefonu: co jste operovali, v jaké roli a co si z toho chcete odnést.", "A private logbook on your phone: what you operated on, in which role and what you want to take from it.")}</span></li>
      <li><span>{L("Není", "It is not")}</span><span>{L("Nemocniční systém ani zdravotnická dokumentace. Nemá žádná pole pro údaje o pacientech.", "A hospital system or medical record. It has no fields for patient details.")}</span></li>
      <li><span>{L("Není", "It is not")}</span><span>{L("Hodnocení ani rádce. Nehodnotí kvalitu vaší práce a nedává klinická doporučení.", "A rating or an adviser. It does not judge the quality of your work or give clinical advice.")}</span></li>
    </ul>
  </div>
</section>

<!-- DAY CYCLE -->
<section id="produkt" aria-labelledby="cycle-title" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("Produkt", "Product")}</p>
      <h2 class="h2" id="cycle-title">{L("Jak ho používáte během dne.", "How you use it during the day.")}</h2>
      <p class="lead">{L("Před výkonem se připravíte, po výkonu ho zapíšete, večer vidíte celý den. Vše popsané na této stránce je ve verzi 1.0.", "Prepare before the case, log it afterwards, see the whole day in the evening. Everything on this page is in version 1.0.")}</p>
    </div>
    <nav class="cycle-index" aria-label="{L('Během dne', 'During the day')}">
      <span class="progress" aria-hidden="true"></span>
      <a href="#pred"><span>01</span><strong>{L("Před výkonem", "Before the case")}</strong></a>
      <a href="#po"><span>02</span><strong>{L("Po výkonu", "After the case")}</strong></a>
      <a href="#vecer"><span>03</span><strong>{L("Na konci dne", "End of the day")}</strong></a>
      <a href="#pokrok"><span>04</span><strong>{L("V čase", "Over time")}</strong></a>
    </nav>

    <article class="stage" id="pred" aria-labelledby="st1">
      <div class="stage-copy reveal" id="playbook">
        <p class="k">01</p>
        <h3 id="st1">{L("Před výkonem: váš Playbook", "Before the case: your Playbook")}</h3>
        <p class="body">{L("Ke každému výkonu si vedete vlastní poznámky: postup, úskalí, checklist a cíl na příště. Před operací si je otevřete na jedné obrazovce. Obsahuje jen to, co napíšete vy.", "For each procedure you keep your own notes: approach, pitfalls, a checklist and a goal for next time. Before the operation you open them on one screen. It holds only what you write.")}</p>
        <ul class="facts">
          <li>{L("Vlastní checklist a cíl na příště", "Your own checklist and goal for next time")}</li>
          <li>{L("Vaše předchozí poznámky ke stejnému výkonu", "Your earlier notes on the same procedure")}</li>
          <li>{L("Uložené odkazy na odborné zdroje", "Saved links to professional sources")}</li>
        </ul>
      </div>
      <figure class="stage-shot">{phone(screen_prepare(), L("Obrazovka Příprava: osobní checklist, můj cíl a poslední reflexe k laparoskopické cholecystektomii. Ilustrace, ukázková data.", "Prepare screen: personal checklist, my goal and latest reflection for laparoscopic cholecystectomy. Illustration, sample data."))}<figcaption class="proto">{L("Příprava · ukázková data", "Prepare · sample data")}</figcaption></figure>
    </article>

    <article class="stage" id="po" aria-labelledby="st2">
      <div class="stage-copy reveal">
        <p class="k">02</p>
        <h3 id="st2">{L("Po výkonu: zápis na pár ťuknutí", "After the case: logged in a few taps")}</h3>
        <p class="body">{L("Vyberete výkon a potvrdíte. Role se předvyplní podle minula, datum je dnes. Délku a poznámku doplníte, jen když chcete. Každý zápis pak najdete v Deníku.", "Pick the procedure and confirm. Your role is pre-filled from last time and the date is today. Add the duration or a note only if you want to. Every entry is then in your Logbook.")}</p>
        <ul class="facts">
          <li>{L("Výkon najdete i podle zkratky", "Find a procedure by its abbreviation too")}</li>
          <li>{L("Délka a poznámka jsou nepovinné", "Duration and note are optional")}</li>
          <li>{L("Zápis i nadiktováním přes klávesnici telefonu (Voice Lite)", "Or dictate it with your phone keyboard (Voice Lite)")}</li>
          <li>{L("Deník s vyhledáváním, export do CSV a portfolio k tisku nebo do PDF", "Searchable logbook, CSV export and a portfolio to print or save as PDF")}</li>
          <li>{L("Starší výkony nahrajete z Excelu nebo CSV", "Bring older cases in from Excel or CSV")}</li>
        </ul>
      </div>
      <figure class="stage-shot">{phone(screen_quicklog(), L("Rychlý zápis: list Zkontrolujte a uložte s rolí Operatér, datem Dnes, nepovinnou délkou a tlačítkem Uložit výkon. Ilustrace, ukázková data.", "Quick log: the Review and save sheet with role Surgeon, date Today, optional duration and the Save case button. Illustration, sample data."))}<figcaption class="proto">{L("Rychlý zápis · ukázková data", "Quick log · sample data")}</figcaption></figure>
    </article>

    <article class="stage" id="vecer" aria-labelledby="st3">
      <div class="stage-copy reveal">
        <p class="k">03</p>
        <h3 id="st3">{L("Na konci dne: co jste dnes odoperovali", "End of the day: what you operated on today")}</h3>
        <p class="body">{L("Dnešní výkony máte hned nahoře na úvodní obrazovce. Když jich je víc, uvidíte první tři a odkaz na celý den. Pokud chcete, den uzavřete a připíšete si krátkou poznámku. Žádné výčitky za dny bez zápisu.", "Today's cases sit right at the top of the Home screen. On a busy day you see the first three and a link to the whole day. If you like, close the day and add a short note. No guilt for days without entries.")}</p>
        <ul class="facts">
          <li>{L("Dnešní výkony nahoře, dlouhodobý přehled pod nimi", "Today's cases on top, the long-term overview below")}</li>
          <li>{L("Připomenutí jen když si ho zapnete", "Reminders only if you turn them on")}</li>
        </ul>
      </div>
      <figure class="stage-shot">{phone(screen_today(dark=True), L("Obrazovka Dnes v tmavém vzhledu při rušném dni: tři ze čtyř dnešních výkonů, odkaz na všechny čtyři, pod nimi přehled a další milník. Ilustrace, ukázková data.", "Home screen in dark appearance on a busy day: three of four cases today, a link to all four, then the overview and the next milestone. Illustration, sample data."), dark=True)}<figcaption class="proto">{L("Dnes, tmavý vzhled · ukázková data", "Today, dark · sample data")}</figcaption></figure>
    </article>
  </div>
</section>

<!-- PROGRESS -->
<section class="dark deep" id="pokrok" aria-labelledby="pk-title">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("04 · Pokrok v čase", "04 · Progress over time")}</p>
      <h2 class="h2" id="pk-title">{L("Kolik toho máte za sebou.", "How much you have done.")}</h2>
      <p class="lead">{L("Hned na úvodní obrazovce vidíte, kolik výkonů máte letos a celkem a kolik zbývá do dalšího milníku. V Pokroku je pak všechno podrobněji: sloupce po měsících, milníky na dosah a kalendář dní. Bez skóre a bez srovnávání s kolegy.", "The Home screen shows how many cases you have this year and in total, and how far the next milestone is. Progress has the detail: columns by month, milestones within reach and a day calendar. No scores, no comparison with colleagues.")}</p>
    </div>
    <div class="pk-grid">
      <div class="reveal">
        <p class="pk-period">{L("Od prvního záznamu 18. 9. 2023 · ukázková data", "Since the first record, 18 Sep 2023 · sample data")}</p>
        <p class="pk-numeral"><strong class="num">186</strong><span>{L("zapsaných výkonů", "cases recorded")}</span></p>
        <p class="pk-primary"><b class="num">152</b> {L("z toho jako operatér", "of them as surgeon")}</p>
        <div class="triplet two">
          <div><strong class="num">80</strong><span>{L("letos · loni ke stejnému dni 71", "this year · last year by this date 71")}</span></div>
          <div><strong class="num">82</strong><span>{L("posledních 12 měsíců · předtím 69", "last 12 months · the 12 before 69")}</span></div>
        </div>
        <div class="near">
          <p class="label">{L("Na dosah", "Within reach")}</p>
          <ul>
            <li><b>{L("Laparoskopická cholecystektomie", "Laparoscopic cholecystectomy")}</b><span class="num">44 / 50</span><i><i style="width:88%"></i></i></li>
            <li><b>{L("Osteosyntéza zlomeniny hlezna", "Ankle fracture fixation")}</b><span class="num">7 / 10</span><i><i style="width:70%"></i></i></li>
            <li><b>{L("Laparoskopická apendektomie", "Laparoscopic appendectomy")}</b><span class="num">19 / 25</span><i><i style="width:76%"></i></i></li>
          </ul>
          <p class="near-note">{L("Milníky jako operatér, ke kterým máte nejblíž.", "Surgeon milestones you are closest to.")}</p>
        </div>
      </div>
      <div class="pk-right">
        <div class="mgrid-wrap reveal">
          <div class="mgrid-head"><p class="label">{L("Výkony v čase · 12 měsíců", "Cases over time · 12 months")}</p><p class="label">2026</p></div>
          <div class="rchart-wrap" role="img" aria-label="{L('Sloupcový graf výkonů po měsících roku 2026, rozdělený na hlavního operatéra a asistenci. Nejvíc v listopadu, 9 výkonů. Ukázková data.', 'Column chart of cases by month in 2026, split into surgeon and assisting. Busiest in November, 9 cases. Sample data.')}">{role_chart()}</div>
          <p class="mlegend"><span><i style="background:var(--c-op)"></i>{L("Operatér", "Surgeon")}</span><span><i style="background:var(--c-as)"></i>{L("Asistence", "Assisting")}</span></p>
        </div>
        <div class="mgrid-wrap">
          <div class="mgrid-head"><p class="label">{L("Kalendář dní · 12 týdnů", "Day calendar · 12 weeks")}</p><p class="label">{L("po–ne", "Mon–Sun")}</p></div>
          <div class="mgrid" role="img" aria-label="{L('Kalendář dní za posledních 12 týdnů: každý čtvereček je jeden den, čím tmavší, tím víc výkonů. Ukázková data.', 'Day calendar for the last 12 weeks: each square is one day, the brighter the square, the more cases. Sample data.')}">{momentum_big}</div>
          <p class="mlegend"><span><i style="background:var(--k0)"></i>{L("nic", "none")}</span><span><i style="background:var(--k1)"></i>1</span><span><i style="background:var(--k2)"></i>2</span><span><i style="background:var(--k3)"></i>3</span><span><i style="background:var(--k4)"></i>4+</span><span><i style="box-shadow:inset 0 0 0 2px var(--d-text)"></i>{L("dnes", "today")}</span></p>
        </div>
      </div>
    </div>
    <ul class="pk-rows reveal">
      <li><h3>Review</h3><p>{L("Váš týden a měsíc: kolik výkonů, v jaké roli a kolik dnů na sále.", "Your week and month: how many cases, in which role and how many days in theatre.")}</p></li>
      <li><h3>{L("Moje milníky", "My milestones")}</h3><p>{L("Například 100. zapsaný výkon nebo 25. cholecystektomie jako operatér.", "For example your 100th recorded case or your 25th cholecystectomy as surgeon.")}</p></li>
      <li><h3>{L("Moje chirurgická cesta", "My surgical journey")}</h3><p>{L("Mapa typů výkonů, které jste zaznamenali.", "A map of the types of procedures you have recorded.")}</p></li>
    </ul>
    <p class="honest">{L("Čísla ukazují jen to, co jste sami zapsali. Nehodnotí kvalitu práce ani kvalifikaci.", "The numbers show only what you logged yourself. They do not rate the quality of your work or your qualification.")}</p>
  </div>
</section>

<!-- SHARE -->
<section class="share" aria-labelledby="sh-title">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("Sdílení", "Sharing")}</p>
      <h2 class="h2" id="sh-title">{L("Když se chcete pochlubit.", "When you want to share.")}</h2>
      <p class="lead">{L("Týden, měsíc nebo milník můžete uložit jako obrázek pro sociální sítě. Bez údajů o pacientech. Nic se nesdílí samo.", "Save a week, a month or a milestone as an image for social media. No patient details. Nothing is ever shared automatically.")}</p>
    </div>
    <div class="share-rail" role="list">
      <figure class="story" role="listitem"><img src="{ASSET}share/week-dark-story-{LANG}.webp" width="640" height="1138" loading="lazy" decoding="async" alt="{L('Karta Můj týden na sále, tmavý styl, formát Stories: 12 zaznamenaných výkonů, 7 jako operatér, 20 h 15 min evidovaný čas. Ukázková data.', 'My week in theatre card, dark style, Stories format: 12 cases recorded, 7 as surgeon, 20 h 15 min recorded time. Sample data.')}"><figcaption><b>{L("Můj týden na sále", "My week in theatre")}</b></figcaption></figure>
      <figure class="feed" role="listitem"><img src="{ASSET}share/month-light-feed-{LANG}.webp" width="640" height="800" loading="lazy" decoding="async" alt="{L('Karta Můj měsíc na sále, světlý styl: 47 zaznamenaných výkonů za říjen 2026. Ukázková data.', 'My month in theatre card, light style: 47 cases recorded in October 2026. Sample data.')}"><figcaption><b>{L("Můj měsíc na sále", "My month in theatre")}</b></figcaption></figure>
      <figure class="feed" role="listitem"><img src="{ASSET}share/milestone-dark-feed-{LANG}.webp" width="640" height="800" loading="lazy" decoding="async" alt="{L('Karta milníku 100 zaznamenaných výkonů, tmavý styl. Ukázková data.', 'Milestone card, 100 cases recorded, dark style. Sample data.')}"><figcaption><b>{L("Osobní milník", "Personal milestone")}</b></figcaption></figure>
    </div>
    <div class="share-foot">
      <p class="proto">{L("Skutečné obrázky z aplikace · ukázková data", "Real images from the app · sample data")}</p>
    </div>
  </div>
</section>

<!-- PRIVACY -->
<section class="privacy" id="soukromi" aria-labelledby="pv-title">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("Soukromí od návrhu", "Privacy by design")}</p>
      <h2 class="h2" id="pv-title">{L("Vaše data patří vám. A zůstávají u vás.", "Your data is yours. And it stays with you.")}</h2>
      <p class="lead">{L("Deník je uložený jen ve vašem telefonu, ne na našem serveru.", "Your logbook is stored only on your phone, not on our server.")}</p>
    </div>
    <ul class="priv-grid reveal">
      <li><h3>{L("Deník zůstává v telefonu", "The logbook stays on your phone")}</h3><p>{L("Přihlašujete se e-mailem a heslem. K účtu se ukládá jen profil a nastavení, výkony ani poznámky na server neposíláme. Statistiky používání jen s vaším souhlasem. Žádné reklamy ani externí AI.", "You sign in with e-mail and password. Only your profile and settings are saved to the account; cases and notes are never sent to a server. Usage statistics only with your consent. No ads or external AI.")}</p></li>
      <li><h3>{L("Žádné údaje o pacientech", "No patient details")}</h3><p>{L("Zapíšete jen věkovou skupinu, pohlaví a ASA. Pole pro jméno nebo rodné číslo neexistuje a aplikace upozorní, když poznámka vypadá jako identifikátor.", "You record only age band, sex and ASA. There is no field for a name or ID number, and the app warns you if a note looks like an identifier.")}</p></li>
      <li><h3>{L("Záloha je na vás", "Backups are up to you")}</h3><p>{L("Zálohu vytvoříte sami a sami rozhodnete, kam ji uložíte. Soubor není šifrovaný, nesdílejte ho. Systémová záloha telefonu může databázi aplikace obsahovat podle nastavení telefonu.", "You create backups yourself and choose where they go. The file is not encrypted, so do not share it. Your phone's system backup may include the app's database, depending on your phone settings.")}</p></li>
      <li><h3>{L("Zámek a smazání", "Lock and delete")}</h3><p>{L("Aplikaci zamknete otiskem, obličejem nebo kódem. Účet smažete v Nastavení → Profil a účet, deník v Nastavení → Záloha a obnova.", "Lock the app with fingerprint, face or passcode. Delete your account in Settings → Profile and account, and the logbook in Settings → Backup and restore.")}</p></li>
    </ul>
    <p class="fine">{L("Tento web nepoužívá analytiku ani cookies. Údaje z formuláře zpracovává služba Formspree a použijeme je jen ke komunikaci o přístupu k aplikaci. Do zpětné vazby ani snímků obrazovky nepřikládejte údaje o pacientech ani zálohy. NextBlade slouží k osobnímu vzdělávání. Není zdravotnický prostředek a nenahrazuje oficiální logbook.", "This website uses no analytics or cookies. Form details are processed by Formspree and used only to contact you about access to the app. Leave patient details and backups out of feedback and screenshots. NextBlade is for personal education. It is not a medical device and does not replace an official logbook.")}</p>
  </div>
</section>

<!-- CLINICS -->
<section class="dark" id="kliniky" aria-labelledby="cl-title">
  <div class="wrap clinic-grid">
    <div class="reveal" style="display:grid;gap:24px;align-content:start">
      <p class="label">{L("Pro kliniky a nemocnice", "For clinics and hospitals")}</p>
      <h2 class="h2" id="cl-title">{L("Profesní benefit, který lékaři skutečně používají.", "A professional benefit doctors actually use.")}</h2>
      <p class="lead">{L("Nabídněte NextBlade svým chirurgům jako podporu profesního rozvoje. Data zůstávají každému lékaři.", "Offer NextBlade to your surgeons to support their professional development. The data stays with each doctor.")}</p>
      <div class="ctas" style="margin-top:8px"><a class="btn btn-primary" href="mailto:hello@nextblade.app?subject={L('NextBlade%20pro%20kliniky', 'NextBlade%20for%20clinics')}">{L("Domluvit spolupráci", "Talk to us")}{ICON_ARROW}</a></div>
    </div>
    <div class="reveal">
      <ul class="promise">
        <li><h3>{L("Pro chirurgy v přípravě", "For surgeons in training")}</h3><p>{L("Přehled o vlastních výkonech během celého vzdělávání.", "An overview of their own cases throughout training.")}</p></li>
        <li><h3>{L("Příprava a reflexe", "Preparation and reflection")}</h3><p>{L("Co se naučí u jednoho výkonu, mají připravené na příště.", "What they learn from one case is ready for the next.")}</p></li>
        <li><h3>{L("Benefit pro zaměstnance", "A benefit for staff")}</h3><p>{L("Moderní nástroj, který lékaři skutečně používají.", "A modern tool doctors actually use.")}</p></li>
      </ul>
      <p class="not-promise"><b>{L("Co nenabízíme:", "What we do not offer:")}</b> {L("přehled pro vedení, přístup k datům lékařů ani napojení na nemocniční systém.", "a management dashboard, access to doctors' data or integration with hospital systems.")}</p>
    </div>
  </div>
</section>

<!-- ACCESS -->
<section id="pristup" aria-labelledby="ac-title">
  <div class="wrap">
    <div class="sec-head reveal">
      <p class="label">{L("Přístup", "Access")}</p>
      <h2 class="h2" id="ac-title">{L("Vyzkoušejte NextBlade 1.0.", "Try NextBlade 1.0.")}</h2>
      <p class="lead">{L("NextBlade 1.0 zatím používá uzavřená skupina chirurgů. Všechny funkce jsou zdarma a vaše zpětná vazba rozhodne, co postavíme dál.", "NextBlade 1.0 is used by a closed group of surgeons for now. All features are free, and your feedback decides what we build next.")}</p>
    </div>
    <div class="access-grid">
      <div class="reveal">
        <ul class="platforms">
          <li><b>Android</b><span>{L("Uzavřené testování, verze 1.0. Stažení je chráněné heslem, které dostanou testeři.", "Closed testing, version 1.0. The download is password protected; testers receive the password.")}</span></li>
          <li><b>iPhone</b><span>{L("Pro testery zatím není k dispozici. Verzi pro iPhone připravujeme; pokud o ni máte zájem, uveďte to ve formuláři.", "Not available to testers yet. The iPhone version is in preparation; if you would like it, say so in the form.")}</span></li>
        </ul>
        <ol class="steps">
          <li>{L("Požádejte o přístup formulářem. Heslo ke stažení posíláme testerům e-mailem.", "Request access with the form. We email the download password to testers.")}</li>
          <li>{L("V telefonu s Androidem otevřete beta.nextblade.app a zadejte heslo.", "On your Android phone, open beta.nextblade.app and enter the password.")}</li>
          <li>{L("Stáhněte a nainstalujte aplikaci. Android se může zeptat na povolení instalace z tohoto zdroje.", "Download and install the app. Android may ask you to allow installs from this source.")}</li>
          <li>{L("Při prvním spuštění si vytvoříte účet e-mailem a heslem a e-mail jednou potvrdíte kódem.", "On first launch, create an account with your e-mail and a password, and confirm the e-mail once with a code.")}</li>
        </ol>
        <p style="margin-top:28px"><a class="btn btn-ghost" href="https://beta.nextblade.app/">{L("Mám heslo, stáhnout pro Android", "I have the password, download for Android")}{ICON_ARROW}</a></p>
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
        <div class="field"><label class="check"><input type="checkbox" id="f-consent" name="beta_contact" value="yes" required aria-describedby="e-consent"><span>{L("Souhlasím, aby mě NextBlade na těchto údajích kontaktoval ohledně přístupu k aplikaci.", "I agree that NextBlade may contact me at these details about access to the app.")}</span></label><p class="err" id="e-consent"></p></div>
        <label class="check"><input type="checkbox" name="marketing_consent" value="yes"><span>{L("Nepovinné: občas mi pošlete novinky o produktu. Odhlásit se mohu kdykoli.", "Optional: send me occasional product news. I can unsubscribe at any time.")}</span></label>
        <button class="btn btn-primary" type="submit" id="beta-submit">{L("Požádat o pozvánku", "Request an invite")}{ICON_ARROW}</button>
        <div class="form-status" id="form-status" role="status" aria-live="polite"></div>
        <p class="form-fine">{L("Nevyplňujte prosím žádné údaje o pacientech. Vaše údaje použijeme jen k přístupu k aplikaci.", "Please do not include any patient information. We use your details only for access to the app.")}</p>
      </form>
    </div>
  </div>
</section>

<!-- FAQ -->
<section class="faq" aria-labelledby="faq-title" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><p class="label">FAQ</p><h2 class="h2" id="faq-title">{L("Časté otázky", "Frequently asked questions")}</h2></div>
    <div class="faq-list">
      <details><summary>{L("Potřebuji účet?", "Do I need an account?")}</summary><p>{L("Ano, e-mail a heslo. E-mail jednou ověříte osmimístným kódem. K účtu se ukládá jen profil a nastavení; záznamy zůstávají ve vašem telefonu a na nový telefon je přenesete zálohou.", "Yes, an e-mail and a password. You confirm the e-mail once with an eight-digit code. Only your profile and settings are saved to the account; your records stay on your phone, and you move them to a new phone with a backup.")}</p></details>
      <details><summary>{L("Nahrazuje NextBlade oficiální logbook?", "Does it replace an official logbook?")}</summary><p>{L("Ne. Je to osobní deník vedle oficiálního logbooku. Není zdravotnický prostředek a nedává klinická doporučení.", "No. It is a personal log alongside your official logbook. It is not a medical device and gives no clinical advice.")}</p></details>
      <details><summary>{L("Mám starší výkony v Excelu. Můžu je nahrát?", "I have older cases in Excel. Can I import them?")}</summary><p>{L("Ano. V Nastavení → Import a export zvolte Nahrát výkony z tabulky a vyberte soubor .xlsx nebo .csv. Před uložením uvidíte přehled a nic se neuloží bez vašeho potvrzení. Soubor se čte jen v telefonu a aplikace použije pouze sloupce s datem, výkonem, rolí, typem výkonu a délkou; ostatní sloupce, například jména pacientů, nečte ani neukládá. Poslední import jde jedním krokem vrátit.", "Yes. In Settings → Import and export choose Import cases from a table and pick an .xlsx or .csv file. You see a summary first and nothing is saved until you confirm. The file is read on your phone only, and the app uses just the date, procedure, role, urgency and duration columns; it never reads or stores other columns, such as patient names. The last import can be undone in one step.")}</p></details>
      <details><summary>{L("Které obory podporuje?", "Which specialties does it support?")}</summary><p>{L("Katalog má přes 150 výkonů, hlavně ze všeobecné chirurgie, traumatologie a ortopedie. Vlastní výkony si můžete přidat.", "The catalog has more than 150 procedures, mainly from general surgery, trauma and orthopaedics. You can add your own procedures.")}</p></details>
      <details><summary>{L("Kolik to stojí?", "What does it cost?")}</summary><p>{L("Všechny funkce jsou zdarma.", "All features are free.")}</p></details>
    </div>
  </div>
</section>

<!-- FINAL CTA -->
<section class="dark final" aria-labelledby="fin-title">
  <svg class="growth" viewBox="0 0 1200 200" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="g1" d="M0 196 C 420 190, 820 140, 1200 20"/><path class="g2" d="M0 200 C 480 198, 860 160, 1200 70"/></svg>
  <div class="wrap">
    <h2 id="fin-title">Every case,<br><em>a little better.</em></h2>
    <p class="lead" style="margin-top:24px">{L("Začněte zaznamenávat svou zkušenost ještě dnes.", "Start recording your experience today.")}</p>
    <div class="ctas"><a class="btn btn-primary" href="#pristup">{L("Získat přístup", "Get access")}{ICON_ARROW}</a></div>
  </div>
</section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div><a href="#top" class="brand"><img src="{ASSET}logo-symbol.svg" alt="" width="36" height="36">NextBlade</a><p>Every case, a little better.</p></div>
      <div><h2 class="foot-h">{L("Produkt", "Product")}</h2><ul><li><a href="#produkt">{L("Jak funguje", "How it works")}</a></li><li><a href="#playbook">Playbook</a></li><li><a href="#pokrok">{L("Pokrok", "Progress")}</a></li><li><a href="#pristup">{L("Přístup", "Access")}</a></li></ul></div>
      <div><h2 class="foot-h">{L("Společnost", "Company")}</h2><ul><li><a href="#kliniky">{L("Pro kliniky", "For clinics")}</a></li><li><a href="#soukromi">{L("Soukromí", "Privacy")}</a></li><li><a href="mailto:hello@nextblade.app">hello@nextblade.app</a></li><li><a href="{other}" hreflang="{L('en', 'cs')}" lang="{L('en', 'cs')}">{L("English", "Česky")}</a></li></ul></div>
    </div>
    <div class="foot-bottom"><span>© 2026 MUDr. Lukáš Petružela</span><span>{L("Pro osobní vzdělávání a dokumentaci. Neslouží k rozhodování o péči o pacienty.", "For personal education and documentation only. Not for patient-care decisions.")}</span></div>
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
