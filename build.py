#!/usr/bin/env python3
"""Builds index.html (Slovak) and en/index.html (English). Run: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent
BASE = "https://joztoz.github.io/referencie/"
MAIL = "apps@maddog.sk"
AS = "https://apps.apple.com/app/id"
GH = "https://schoendorf.sk/ghosthost"
MAP = "https://schoendorf.sk/map-viewer/20260920-01/"


def page(lang):
    sk = lang == "sk"
    t = lambda a, b: a if sk else b
    up = "" if sk else "../"
    A = up + "assets/"
    new = 'target="_blank" rel="noopener"'
    store = t("App Store", "App Store")

    def app(img, icon, name, text, ident, frame=False):
        return f'''<a class="app" href="{AS}{ident}" {new}>
<div class="pic{' frame' if frame else ''}"><img {'class="ph" ' if frame else ''}src="{A}{img}.webp" alt="" loading="lazy"></div>
<div class="meta"><img src="{A}icon-{icon}.webp" alt="" width="52" height="52" loading="lazy"><div><h3>{name}</h3><p>{text}</p><span class="go">{store}</span></div></div></a>'''

    def shelf():
        items = [("", "map3d-crop"), ("dev", "clima-02-detail"), ("", "foldguess"), ("", "web-hostel"),
                 ("obj", "hw2"), ("", "mathrace"), ("", "web-climapilot"), ("", "foldfail"), ("obj", "hw1")]
        return "".join(f'<li class="{c}"><img src="{A}{i}.webp" alt=""></li>' for c, i in items)

    rows = [
        ("GhostHost", t("Systém na prevádzku hostela bez recepcie", "System for running a hostel with no reception"), "2019–", (GH, t("Pozrieť", "View"))),
        ("ClimaPilot", t("iPhone a iPad, servis chladenia a tepelných čerpadiel", "iPhone and iPad, HVAC and heat pump service"), "2026", (AS + "6846401039", "App Store")),
        ("FoldGuess", t("iPhone, párty hra", "iPhone, party game"), "2026", (AS + "6832191535", "App Store")),
        ("FoldFail", t("iPhone, zábava", "iPhone, entertainment"), "2026", (AS + "6831820307", "App Store")),
        ("Math Race Kids", t("iPhone, iPad a Apple Watch, vzdelávanie", "iPhone, iPad and Apple Watch, education"), "2026", (AS + "6757974592", "App Store")),
        ("TaxDrive", t("iPhone a CarPlay, kniha jázd", "iPhone and CarPlay, mileage log"), "2025", (AS + "6756425455", "App Store")),
        ("Schöndorf Hostel", t("Web s rezerváciou, platbou a online check-inom", "Website with booking, payment and online check-in"), "2026", ("https://schoendorf.sk/", t("Pozrieť", "View"))),
        (t("Web ClimaPilot", "ClimaPilot website"), t("Produktová stránka v 10 jazykoch", "Product page in 10 languages"), "2026", ("https://maddog.sk/climapilot/" + ("sk/" if sk else ""), t("Pozrieť", "View"))),
        (t("3D mapa a kiosk", "3D map and kiosk"), t("Navigácia hostí po budove", "Guest wayfinding inside the building"), "2026", (MAP, t("Pozrieť", "View"))),
        (t("Menu a predobjednávky kaviarne", "Café menu and pre-orders"), t("Online menu, objednávka vopred, QR pri pulte", "Online menu, ordering ahead, QR at the counter"), "2026", ("https://schoendorf.sk/cafe-menu", t("Pozrieť", "View"))),
        (t("Karty do Apple a Google Wallet", "Apple and Google Wallet passes"), t("Vstup a zľavy jedným QR kódom", "Access and discounts with one QR code"), "2026", t("V prevádzke", "Live")),
        (t("AI agenti", "AI agents"), t("Odpovede hosťom, prístupové kódy, dohľad nad systémom", "Guest replies, access codes, system monitoring"), "2026", t("V prevádzke", "Live")),
        (t("Prístupové terminály", "Access terminals"), t("Vlastná elektronika, firmvér a kryty", "In-house electronics, firmware and enclosures"), "2026", t("Nasadzujeme", "Rolling out")),
        (t("Ovládanie klimatizácie cez cloud", "Cloud air-conditioning control"), "ESP32, AWS IoT", "2026", t("V prevádzke", "Live")),
        (t("Inteligentná budova", "Smart building"), t("Kúrenie, klimatizácia, brány, Home Assistant", "Heating, cooling, gates, Home Assistant"), "2022–", t("V prevádzke", "Live")),
        (t("Sieť UniFi", "UniFi network"), t("Wi-Fi pre hostí a zariadenia, dve nezávislé linky", "Wi-Fi for guests and devices, two independent uplinks"), "2026", t("V prevádzke", "Live")),
        ("Dispatcher", t("iPhone, Apple Watch a CarPlay, plánovanie hlasom", "iPhone, Apple Watch and CarPlay, planning by voice"), "2026", t("Vo vývoji", "In development")),
        ("Winko", t("AI pomocník pre Mac", "AI helper for Mac"), "2026", t("Vo vývoji", "In development")),
        (t("Rezervačná platforma", "Booking platform"), t("Kalendár, platby, faktúry, poukazy", "Calendar, payments, invoices, vouchers"), "2026", t("Vo vývoji", "In development")),
    ]
    tr = "".join(
        f'<tr><th scope="row">{n}</th><td>{d}</td><td class="y">{y}</td><td class="s">'
        + (f'<a href="{s[0]}" {new} aria-label="{n}: {s[1]}">{s[1]}</a>' if isinstance(s, tuple) else s) + "</td></tr>\n"
        for n, d, y, s in rows)

    cal = "bh.b..h" ".bb.h.b" "h..bb.." "b.h..bb" ".bb.b.h"
    cells = "".join(f'<i{" class=" + c if c in "bh" else ""}></i>' for c in cal)
    title = t("appFun – referencie: aplikácie, weby a systémy", "appFun – selected work: apps, websites and systems")
    desc = t("Mobilné aplikácie, weby, hardvér a automatizácia, ktoré sme navrhli a postavili. GhostHost, ClimaPilot, FoldGuess, Math Race Kids, TaxDrive a ďalšie.",
             "Mobile apps, websites, hardware and automation we designed and built. GhostHost, ClimaPilot, FoldGuess, Math Race Kids, TaxDrive and more.")

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f3f5f6">
<link rel="canonical" href="{BASE}{'' if sk else 'en/'}">
<link rel="alternate" hreflang="sk" href="{BASE}">
<link rel="alternate" hreflang="en" href="{BASE}en/">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{'' if sk else 'en/'}">
<meta property="og:image" content="{BASE}assets/og-{lang}.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{A}inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<a class="skip" href="#main">{t("Preskočiť na obsah", "Skip to content")}</a>
<header>
<a class="logo" href="#main">appFun</a>
<nav aria-label="{t("Sekcie", "Sections")}"><a href="#ghosthost">GhostHost</a><a href="#apps">{t("Aplikácie", "Apps")}</a><a href="#web">{t("Weby", "Websites")}</a><a href="#hardware">{t("Hardvér", "Hardware")}</a><a href="#all">{t("Všetky projekty", "All projects")}</a></nav>
<div class="lang">{'<span aria-current="true">SK</span><a href="en/" hreflang="en" lang="en" aria-label="English">EN</a>' if sk else '<a href="../" hreflang="sk" lang="sk" aria-label="Slovensky">SK</a><span aria-current="true">EN</span>'}</div>
<a class="btn cta" href="#contact">{t("Kontakt", "Contact")}</a>
</header>
<main id="main">
<div class="hero"><div class="in">
<h1>{t("Aplikácie, weby a systémy v&nbsp;ostrej prevádzke.", "Apps, websites and systems in daily use.")}</h1>
<p class="lead">{t("Navrhujeme ich, programujeme a sami prevádzkujeme. Od hry v App Store po hostel, ktorý funguje bez recepcie.", "We design them, build them and run them ourselves. From a game in the App Store to a hostel that works without a reception desk.")}</p>
</div>
<div class="shelf" aria-hidden="true"><div class="track"><ul>{shelf()}</ul><ul>{shelf()}</ul></div></div>
</div>
<dl class="facts">
<div><dt>{t("aplikácií v App Store", "apps in the App Store")}</dt><dd>5</dd></div>
<div><dt>{t("rezervácií ročne cez GhostHost", "reservations a year through GhostHost")}</dt><dd>{t("4 000+", "4,000+")}</dd></div>
<div><dt>{t("jazykov pre hostí", "languages for guests")}</dt><dd>16</dd></div>
<div><dt>{t("odvtedy hostel funguje bez recepcie", "our hostel has run without a reception desk since")}</dt><dd>2019</dd></div>
</dl>

<section id="ghosthost">
<div class="case gh"><div class="top"><div><h2>GhostHost</h2></div><div>
<p>{t("Systém, ktorý riadi Schöndorf Hostel v Bratislave. Rezervácia, check-in v mobile, jeden kód na bránu, izbu aj skrinku, platby a upratovanie.", "The system that runs Schöndorf Hostel in Bratislava. Booking, check-in on the phone, one code for the gate, room and locker, payments and cleaning.")}</p>
<div class="acts"><a class="btn light" href="{GH}" {new}>{t("Ako to funguje", "How it works")}</a><a class="btn line" href="{MAP}" {new}>{t("Otvoriť 3D mapu", "Open the 3D map")}</a></div></div></div>
<div class="map"><picture><source media="(max-width:760px)" srcset="{A}map3d-crop.webp"><img src="{A}map3d.webp" width="2200" height="1375" alt="{t("Interaktívna 3D mapa hostela s budovami, dvorom a kaviarňou", "Interactive 3D map of the hostel with its buildings, courtyard and café")}"></picture></div></div>
<div class="trio">
<div class="tile"><div class="tx"><h3>{t("Jeden kód na všetko", "One code for everything")}</h3><p>{t("Platí len počas pobytu a po odchode sám zanikne.", "Valid only for the stay, gone after check-out.")}</p></div><div class="im"><img class="cover" src="{A}lock.webp" alt="{t("Kódový zámok na dverách izby", "Keypad lock on a room door")}" loading="lazy"></div></div>
<div class="tile ai"><div class="tx"><h3>{t("AI agenti odpovedajú hosťom", "AI agents answer guests")}</h3><p>{t("Nonstop a na siedmich kanáloch.", "Around the clock, on seven channels.")}</p></div><div class="big"><b>82&nbsp;%</b><span>{t("správ odchádza bez zásahu človeka. Polovica odpovedí na chate príde do 20 sekúnd. Merané 23. 8. – 11. 11. 2026.", "of messages go out without a human. The median reply on chat takes 20 seconds. Measured 23 Aug – 11 Nov 2026.")}</span></div></div>
<div class="tile"><div class="tx"><h3>{t("Kiosk pre hostí", "Guest kiosk")}</h3><p>{t("Dotyková obrazovka s informáciami a cestou k posteli.", "A touchscreen with information and the way to your bed.")}</p></div><div class="im"><img class="scr" src="{A}kiosk.webp" alt="{t("Úvodná obrazovka kiosku", "Kiosk home screen")}" loading="lazy"></div></div>
</div>
</section>

<section id="apps">
<div class="sec"><h2>{t("Mobilné aplikácie", "Mobile apps")}</h2></div>
<div class="case cp"><div class="l"><img class="ic" src="{A}icon-climapilot.webp" alt="" width="76" height="76"><h2>ClimaPilot</h2>
<p>{t("Pomocník pre technikov chladenia, klimatizácií a tepelných čerpadiel. Evidencia zariadení, kontroly únikov, PDF protokoly a tlač štítkov.", "A field companion for refrigeration, air-conditioning and heat pump technicians. Equipment records, leak checks, PDF reports and label printing.")}</p>
<ul><li><b>17</b> {t("výpočtov", "calculators")}</li><li><b>10</b> {t("jazykov", "languages")}</li><li>iPhone, iPad</li></ul>
<div class="acts"><a class="btn light" href="{AS}6846401039" {new}>App Store</a><a class="btn line" href="https://maddog.sk/climapilot/{'sk/' if sk else ''}" {new}>{t("Web aplikácie", "App website")}</a></div></div>
<div class="phones"><img class="ph" src="{A}clima-01-installations.webp" alt="{t("Zoznam inštalácií v ClimaPilot", "Installation list in ClimaPilot")}" loading="lazy" width="620" height="1347"><img class="ph" src="{A}clima-03-labels.webp" alt="{t("Návrh a tlač servisného štítku", "Designing and printing a service label")}" loading="lazy" width="620" height="1347"></div></div>
<div class="apps" style="margin-top:clamp(28px,3vw,48px)">
{app("foldguess", "foldguess", "FoldGuess", t("Párty hra so slovami pre skladací iPhone.", "A party word game for foldable iPhone."), "6832191535")}
{app("mathrace", "mathrace", "Math Race Kids", t("Násobilka ako pretek, sám alebo vo dvojici.", "Times tables as a race, solo or in pairs."), "6757974592")}
{app("taxdrive", "taxdrive", "TaxDrive", t("Kniha jázd, ktorá sa zapisuje sama.", "A mileage log that fills itself in."), "6756425455", True)}
{app("foldfail", "foldfail", "FoldFail", t("Neškodný žart s prasknutým displejom.", "A harmless cracked-screen prank."), "6831820307")}
</div>
</section>

<section id="web">
<div class="sec"><h2>{t("Weby", "Websites")}</h2></div>
<div class="webs">
<a class="web" href="https://schoendorf.sk/" {new}><div class="im"><img src="{A}web-hostel.webp" alt="" loading="lazy"></div><div class="tx"><h3>Schöndorf Hostel</h3><p>{t("Priama rezervácia, platba, online check-in, blog aj menu kaviarne na jednom webe.", "Direct booking, payment, online check-in, blog and café menu on one website.")}</p><span class="go">schoendorf.sk</span></div></a>
<a class="web" href="https://maddog.sk/climapilot/{'sk/' if sk else ''}" {new}><div class="im"><img src="{A}web-climapilot.webp" alt="" loading="lazy"></div><div class="tx"><h3>ClimaPilot</h3><p>{t("Produktová stránka aplikácie v 10 jazykoch.", "The app’s product page in 10 languages.")}</p><span class="go">maddog.sk/climapilot</span></div></a>
</div>
</section>

<section id="hardware">
<div class="sec"><h2>{t("Hardvér a automatizácia", "Hardware and automation")}</h2></div>
<div class="hw">{"".join(f'<img src="{A}hw{i}.webp" width="700" height="800" loading="lazy" alt="{a}">' for i, a in ((1, t("Vizualizácia krytu terminálu na bránu", "Render of the gate terminal enclosure")), (2, t("Vizualizácia krytu terminálu na skrinky", "Render of the locker terminal enclosure")), (3, t("Vizualizácia krytu QR čítačky", "Render of the QR reader enclosure")), (4, t("Vizualizácia krytu menšieho terminálu", "Render of the compact terminal enclosure"))))}</div>
<div class="three">
<div><h3>{t("Prístupové terminály", "Access terminals")}</h3><p>{t("Kód, karta alebo QR. Elektronika, firmvér aj 3D tlačené kryty sú naše a fungujú aj bez internetu.", "Code, card or QR. The electronics, firmware and 3D-printed enclosures are ours, and they work without internet.")}</p></div>
<div><h3>{t("Klimatizácia a kúrenie", "Cooling and heating")}</h3><p>{t("Vlastné moduly ESP32 pripájajú klimatizácie Samsung a Daikin aj plynový kotol k diaľkovému ovládaniu.", "Our ESP32 modules connect Samsung and Daikin air conditioners and a gas boiler to remote control.")}</p></div>
<div><h3>{t("Budova a sieť", "Building and network")}</h3><p>{t("Home Assistant, izbové panely, brány a Wi-Fi sieť UniFi s dvomi nezávislými linkami.", "Home Assistant, room panels, gates and a UniFi Wi-Fi network with two independent uplinks.")}</p></div>
</div>
</section>

<section id="lab">
<div class="sec"><h2>{t("Na čom pracujeme", "In the works")}</h2></div>
<div class="trio lab" style="margin-top:0">
<div class="tile disp"><div class="tx"><h3>Dispatcher</h3><p>{t("Nadiktujete úlohy a aplikácia ich rozloží do voľného času v kalendári. iPhone, Apple Watch a CarPlay.", "Dictate your tasks and the app fits them into free time in your calendar. iPhone, Apple Watch and CarPlay.")}</p></div><div class="im"><img class="ph" src="{A}dispatcher.webp" alt="{t("Plán dňa v aplikácii Dispatcher", "Day plan in Dispatcher")}" loading="lazy"><img class="wt" src="{A}dispatcher-watch.webp" alt="{t("Dispatcher na Apple Watch", "Dispatcher on Apple Watch")}" loading="lazy"></div></div>
<div class="tile wk"><div class="tx"><h3>Winko</h3><p>{t("AI pomocník pre Mac. Navrhne odpoveď, preloží označený text a hľadá vo vašich dokumentoch.", "An AI helper for Mac. It drafts replies, translates selected text and searches your documents.")}</p></div><div class="im"><img src="{A}winko.webp" alt="{t("Winko píše návrh odpovede na e-mail", "Winko drafting an e-mail reply")}" loading="lazy"></div></div>
<div class="tile rez"><div class="tx"><h3>{t("Rezervačná platforma", "Booking platform")}</h3><p>{t("Prenájom objektov na noc, deň alebo hodinu. Platby, faktúry, darčekové poukazy a administrácia.", "Rentals by the night, day or hour. Payments, invoices, gift vouchers and an admin panel.")}</p></div><div class="im" aria-hidden="true"><div class="cal">{cells}</div></div></div>
</div>
</section>

<section id="all">
<div class="sec"><h2>{t("Všetky projekty", "All projects")}</h2></div>
<table><thead><tr><th scope="col">{t("Projekt", "Project")}</th><th scope="col">{t("Čo to je", "What it is")}</th><th scope="col">{t("Rok", "Year")}</th><th scope="col" style="text-align:right;padding-right:0">{t("Stav", "Status")}</th></tr></thead><tbody>
{tr}</tbody></table>
</section>
</main>

<footer class="end" id="contact">
<h2>{t("Máte projekt? Napíšte nám.", "Have a project? Write to us.")}</h2>
<a class="mail" href="mailto:{MAIL}">{MAIL}</a>
<div class="fine"><span>appFun</span><a href="https://joztoz.github.io/">{t("Podpora a ochrana súkromia aplikácií", "App support and privacy policies")}</a></div>
</footer>
</body>
</html>
'''


(ROOT / "index.html").write_text(page("sk"), encoding="utf-8")
(ROOT / "en").mkdir(exist_ok=True)
(ROOT / "en/index.html").write_text(page("en"), encoding="utf-8")
(ROOT / ".nojekyll").touch()
(ROOT / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#0f1214"/><text x="32" y="45" text-anchor="middle" font-family="Inter,Helvetica,Arial,sans-serif" font-weight="800" font-size="38" letter-spacing="-2" fill="#fff">aF</text></svg>')
