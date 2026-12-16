#!/usr/bin/env python3
"""Builds index.html (Slovak) and en/index.html (English) for the alternative portfolio concept.
Run: python3 build.py
"""
from html import escape
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ghstats

ROOT = Path(__file__).parent
SITE_BASE = "https://joztoz.github.io/referencie/"
BASE = SITE_BASE + "navrh/"
AS = "https://apps.apple.com/app/id"
GH = "https://schoendorf.sk/ghosthost"
MAP = "https://schoendorf.sk/map-viewer/20260920-01/"
TD = "https://maddog.sk/taxdrive/"
# Optional contact CTA in footer (leave empty to hide, matching main branch)
CONTACT_EMAIL = ""

SVG_ARROW_NE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
SVG_ARROW_DOWN = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M5 12l7 7 7-7"/></svg>'
SVG_ARROW_UP = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>'
SVG_ZOOM = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg>'
SVG_MENU = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
SVG_PLUS = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'
SVG_SEARCH = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
SVG_CLOSE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'
SVG_LEFT = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg>'
SVG_RIGHT = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>'


def page(lang: str) -> str:
    sk = lang == "sk"
    t = lambda a, b: a if sk else b
    up = "" if sk else "../"
    A = up + "../assets/"
    ext = 'target="_blank" rel="noopener"'

    def zoom_overlay(src: str, cap: str) -> str:
        return f'<span class="zoom-badge" aria-hidden="true">{SVG_ZOOM}</span>'

    # Ribbon showcase items (all clickable -> jump directly to section)
    ribbon_items = [
        ("#systems", "", "kiosk", t("Kiosk pre hostí", "Guest kiosk")),
        ("#apps", "phone-thumb", "clima-01-installations", "ClimaPilot"),
        ("#web", "", "web-acmont", "ACmont.sk"),
        ("#systems", "", "cafe", "Schöndorf Café"),
        ("#systems", "", "panel-home", t("Dom so solárom", "Solar home")),
        ("#web", "", "web-hostel", "Schöndorf Hostel"),
        ("#hardware", "contain", "hw1", t("Prístupové terminály", "Access terminals")),
        ("#apps", "", "foldguess", "FoldGuess"),
        ("#web", "", "web-taxdrive", "TaxDrive Cloud"),
        ("#hardware", "phone-thumb", "ac-home", "Samsung AC"),
        ("#web", "", "web-shiftnest", "ShiftNest"),
        ("#hardware", "", "probes", t("20 teplotných sond", "20 temp probes")),
    ]

    def ribbon_group() -> str:
        return "".join(
            f'<a class="ribbon-item {cls}" href="{href}">'
            f'<img src="{A}{img}.webp" alt="{escape(label)}">'
            f'<span class="ribbon-cap">{escape(label)}</span></a>'
            for href, cls, img, label in ribbon_items
        )

    cafe_feats = [
        ("01", t("Objednávka vopred", "Ordering ahead"), t("Hosť si raňajky vyberie a zaplatí v mobile. Pri pulte ukáže QR kód a objednávka je rovno v pokladni.", "Guests pick and pay for breakfast on their phone. A QR code at the counter sends the order straight to the till.")),
        ("02", t("Stanica pri pulte", "Counter station"), t("Dotykový displej so skenerom priradí zákazníka k účtu a uplatní zľavu, nápoj zdarma alebo kredit.", "A touchscreen with a scanner links the customer to the bill and applies a discount, free drink or credit.")),
        ("03", t("Kredit vo Wallet", "Wallet credit"), t("Zákazník platí predplateným kreditom. Kartu má uloženú priamo v Apple Wallet alebo Google Wallet.", "Customers pay with prepaid credit using a pass stored in Apple Wallet or Google Wallet.")),
        ("04", t("Jedno menu všade", "One menu everywhere"), t("Vlastný editor generuje menu na tlač, web aj kiosk a automaticky kontroluje zhodu cien s pokladňou.", "Our editor builds print, web and kiosk menus from one source and checks prices against the till.")),
        ("05", t("Káva v číslach", "Coffee telemetry"), t("Údaje z mlynčekov a kávovaru sa porovnávajú s predajom aj kvalitou každej extrakcie.", "Grinder and espresso machine data is compared with sales and shot extraction quality.")),
        ("06", t("Prehľady majiteľa", "Owner reports"), t("Predaj, kredity, bonusy a dochádzka personálu sú dostupné na jednom mieste.", "Sales, credit balances, rewards and staff attendance brought together in one view.")),
    ]

    home_feats = [
        (t("Nabíjanie elektromobilov", "EV charging"), t("Viac áut naraz a čo najviac zo slnka. Systém stráži hlavný istič aj nízku tarifu.", "Several cars at once using surplus solar while protecting the main breaker and using off-peak tariffs.")),
        (t("Vírivka MSpa", "MSpa hot tub"), t("Vlastný modul a úplná integrácia: ohrev, filter, bubliny, UV z mobilu aj z prebytkov solárov.", "Custom module and full control of heating, filter, bubbles and UV from phone or surplus solar.")),
        (t("Kúrenie v byte", "Apartment heating"), t("Podľa teploty v miestnostiach automaticky volí medzi radiátorom a úspornejšou klimatizáciou.", "Automatically picks between radiator and more efficient air conditioning based on room temperatures.")),
        (t("Kúrenie v hosteli", "Hostel rooms"), t("Nástenné panely NSPanel v izbách ovládajú osvetlenie, kúrenie aj klimatizáciu.", "NSPanel wall controls in rooms manage lights, heating and air conditioning.")),
        (t("Elektrický bojler", "Water heater"), t("Teplota, prevádzkový režim a ohrev v nízkej tarife prehľadne na jednej obrazovke.", "Temperature, operating mode and off-peak heating in a single view.")),
        (t("Brána so snímačom", "Smart gate"), t("Otvorenie z mobilu aj panelu so spätnou väzbou, či sa brána skutočne zatvorila.", "Remote opening from phone or wall panel with sensor confirmation that the gate actually closed.")),
        (t("Polievanie záhrady", "Garden irrigation"), t("Ranný a večerný program, pauza pri daždi, poistka proti zabudnutiu a meranie spotreby.", "Morning and evening schedules, rain pause, safety cut-off and water consumption tracking.")),
        (t("Voda a zaplavenie", "Leak protection"), t("Snímače zaplavenia prepojené na hlavný uzáver vody, aj pre nehnuteľnosť na diaľku.", "Leak sensors linked to the main water shut-off valve, including remote properties.")),
    ]

    apps_other = [
        ("taxdrive", "taxdrive", "TaxDrive", "iPhone · CarPlay", t("Kniha jázd, ktorá sa zapisuje sama. Prehľad trás v mobile aj exporty pre účtovníctvo.", "A mileage log that records trips automatically, with mobile review and accounting exports."), "6756425455", True),
        ("foldguess", "foldguess", "FoldGuess", "Foldable iPhone", t("Párty slovná hra navrhnutá pre skladací displej iPhonu postavený ako stojan na stole.", "A party word game designed for a foldable iPhone propped up on a table."), "6832191535", False),
        ("mathrace", "mathrace", "Math Race Kids", "iPhone · iPad · Watch", t("Násobilka ako napínavé preteky, pre jedno dieťa alebo súboj vo dvojici.", "Times tables as a lively race, solo or head-to-head in pairs."), "6757974592", False),
        ("foldfail", "foldfail", "FoldFail", "iPhone", t("Neškodný vizuálny žart s realistickou ilúziou prasknutého displeja.", "A harmless visual prank simulating a realistic cracked display."), "6831820307", False),
    ]

    # Catalogue rows: (cat_key, state_key, name, desc, client, year, status_or_link)
    cat_labels = {
        "systems": t("Systémy", "Systems"),
        "apps": t("Aplikácie", "Apps"),
        "web": t("Weby", "Websites"),
        "hardware": t("Hardvér", "Hardware"),
    }

    rows = [
        ("systems", "live", "GhostHost", t("Systém na prevádzku hostela bez recepcie", "System for running a hostel with no reception"), "Schöndorf Hostel", "2019–", (GH, t("Pozrieť", "View"))),
        ("apps", "live", "ClimaPilot", t("iPhone a iPad, servis chladenia a tepelných čerpadiel", "iPhone and iPad, HVAC and heat pump service"), t("Vlastný produkt", "In-house"), "2026", (AS + "6846401039", "App Store")),
        ("apps", "live", "FoldGuess", t("iPhone, párty hra pre skladací displej", "iPhone, foldable party word game"), t("Vlastný produkt", "In-house"), "2026", (AS + "6832191535", "App Store")),
        ("apps", "live", "FoldFail", t("iPhone, zábava", "iPhone, entertainment"), t("Vlastný produkt", "In-house"), "2026", (AS + "6831820307", "App Store")),
        ("apps", "live", "Math Race Kids", t("iPhone, iPad a Apple Watch, vzdelávanie", "iPhone, iPad and Apple Watch, education"), t("Vlastný produkt", "In-house"), "2026", (AS + "6757974592", "App Store")),
        ("apps", "live", "TaxDrive", t("iPhone a CarPlay, automatická kniha jázd", "iPhone and CarPlay, automatic mileage log"), t("Vlastný produkt", "In-house"), "2025", (AS + "6756425455", "App Store")),
        ("web", "live", "TaxDrive Cloud", t("Kniha jázd v prehliadači, mapy trás, export do PDF a CSV", "Mileage log in the browser, route maps, PDF and CSV export"), t("Vlastný produkt", "In-house"), "2025", (TD, t("Otvoriť", "Open"))),
        ("web", "live", "ShiftNest", t("Webová aplikácia na plánovanie pracovných zmien", "Web app for staff shift scheduling"), t("Vlastný produkt", "In-house"), "2025–2026", ("https://shiftnest.eu/", t("Otvoriť", "Open"))),
        ("web", "live", "ACmont.sk", t("Web montážnej firmy, klimatizácie a tepelné čerpadlá", "Website of an HVAC and heat pump installer"), "ACmont", "2026", ("https://acmont.sk/", t("Otvoriť", "Open"))),
        ("web", "live", "Schöndorf Hostel", t("Web s priamou rezerváciou, platbou a online check-inom", "Website with direct booking, payment and online check-in"), "Schöndorf Hostel", "2026", ("https://schoendorf.sk/", t("Otvoriť", "Open"))),
        ("web", "live", t("Web ClimaPilot", "ClimaPilot website"), t("Produktová stránka aplikácie v 10 jazykoch", "Product website in 10 languages"), t("Vlastný produkt", "In-house"), "2026", ("https://maddog.sk/climapilot/" + ("sk/" if sk else ""), t("Otvoriť", "Open"))),
        ("systems", "live", t("3D mapa a kiosk", "3D map and kiosk"), t("Interaktívna navigácia hostí po budove", "Interactive guest wayfinding inside the building"), "Schöndorf Hostel", "2026", (MAP, t("Otvoriť", "Open"))),
        ("systems", "live", t("Systém kaviarne", "Café system"), t("Pokladňa Dotykačka, objednávky vopred, kredit, menu a prehľady", "Dotykačka POS, ordering ahead, credit, menu and reports"), "Schöndorf Café", "2026", t("V prevádzke", "Live")),
        ("systems", "live", t("Karty do Apple a Google Wallet", "Apple & Google Wallet passes"), t("Vstup do budovy aj zľavy v kaviarni na jeden QR kód", "Building entry and café discounts with one QR code"), "Schöndorf Hostel", "2026", t("V prevádzke", "Live")),
        ("systems", "live", t("AI agenti pre hostí", "Guest AI agents"), t("Nonstop odpovede cez 7 kanálov, kódy a dohľad nad systémom", "24/7 replies across 7 channels, access codes and monitoring"), "Schöndorf Hostel", "2026", t("V prevádzke", "Live")),
        ("hardware", "dev", t("Prístupové terminály", "Access terminals"), t("Vlastné PCB, firmvér a 3D tlačené kryty s offline overením", "In-house PCB, firmware and 3D-printed enclosures with offline auth"), "Schöndorf Hostel", "2026", t("Nasadzujeme", "Rolling out")),
        ("hardware", "live", t("Klimatizácie Samsung", "Samsung AC control"), t("Vlastný modul v jednotke a webový portál pre mobil aj desktop", "Custom module inside the unit and portal for phone and desktop"), t("Domácnosti", "Homes"), "2026", t("V prevádzke", "Live")),
        ("hardware", "live", t("Bezdrôtový S-NET", "Wireless S-NET"), t("ESP32 servisná diagnostika Samsung cez Wi-Fi so záznamníkom", "ESP32 Samsung service diagnostics over Wi-Fi with standalone logger"), t("Servisní technici", "Service technicians"), "2026", t("Funkčné", "Operational")),
        ("hardware", "live", t("Solárna elektráreň Krasňany", "Krasňany solar plant"), t("Riadiaca jednotka a záznam ostrovného solárneho systému", "Controller and data logger for an off-grid solar system"), t("Horáreň Krasňany", "Forester’s lodge"), "2026", t("V prevádzke", "Live")),
        ("web", "live", t("Sčítanie žiab", "Frog count"), t("Offline-first mobilný web pre dobrovoľníkov v teréne", "Offline-first mobile web app for conservation volunteers"), t("Ochrana prírody", "Nature conservation"), "2026", t("Hotové", "Completed")),
        ("systems", "live", t("Inteligentná budova", "Smart building"), t("NSPanel v izbách, kúrenie, klimatizácia a brány", "Room NSPanels, heating, cooling and automated gates"), "Schöndorf Hostel", "2022–", t("V prevádzke", "Live")),
        ("systems", "live", t("Dom so solárom", "Solar-powered home"), t("Nabíjanie áut, vírivka, bojler, brána a vlastné dotykové panely", "EV charging, hot tub, water heater, gate and custom touch panels"), t("Rodinný dom", "Private home"), "2026", t("V prevádzke", "Live")),
        ("systems", "live", t("Úsporné kúrenie", "Efficient heating"), t("Automatická voľba medzi radiátorom a klimatizáciou podľa teploty", "Automatic selection between radiator and AC based on room temp"), t("Byt", "Apartment"), "2026", t("V prevádzke", "Live")),
        ("systems", "live", t("Polievanie záhrady", "Garden irrigation"), t("Automatické zavlažovanie s pauzou pri daždi a meraním spotreby", "Scheduled watering with rain pause and water usage monitoring"), t("Rodinný dom", "Private home"), "2026", t("V prevádzke", "Live")),
        ("hardware", "live", t("Teplotný monitor", "Temperature monitor"), t("Až 20 nezávislých sond naraz, grafy naživo, záznam a alarmy", "Up to 20 independent probes, live charts, full log and alerts"), t("Prevádzky", "Venues"), "2026", t("Funkčné", "Operational")),
        ("hardware", "live", t("Sieť UniFi", "UniFi network"), t("Wi-Fi sieť pre hostí aj zariadenia s dvomi nezávislými prípojkami", "Wi-Fi for guests and devices with dual independent WAN uplinks"), "Schöndorf Hostel", "2026", t("V prevádzke", "Live")),
        ("apps", "dev", "Dispatcher", t("iPhone, Apple Watch a CarPlay — plánovanie dňa hlasom", "iPhone, Apple Watch and CarPlay — voice day planning"), t("Vlastný produkt", "In-house"), "2026", t("Vo vývoji", "In development")),
        ("apps", "dev", "Winko", t("AI pomocník pre Mac na e-maily, preklady a dokumenty", "AI helper for Mac for email replies, translations and docs"), t("Vlastný produkt", "In-house"), "2026", t("Vo vývoji", "In development")),
        ("web", "dev", t("Rezervačná platforma", "Booking platform"), t("Prenájom objektov na hodiny, dni aj noci, platby a faktúry", "Property rentals by hour, day or night with payments and invoicing"), t("Súkromný klient", "Private client"), "2026", t("Vo vývoji", "In development")),
    ]

    counts = {
        "all": len(rows),
        "systems": sum(1 for r in rows if r[0] == "systems"),
        "apps": sum(1 for r in rows if r[0] == "apps"),
        "web": sum(1 for r in rows if r[0] == "web"),
        "hardware": sum(1 for r in rows if r[0] == "hardware"),
        "dev": sum(1 for r in rows if r[1] == "dev"),
    }

    def render_rows() -> str:
        out = []
        for cat, state, name, desc, client, year, status in rows:
            if isinstance(status, tuple):
                st_html = f'<a href="{status[0]}" {ext}>{status[1]} {SVG_ARROW_NE}</a>'
            else:
                dot_cls = "amber" if state == "dev" else ""
                st_html = f'<span class="state-label"><i class="dot {dot_cls}"></i>{status}</span>'
            out.append(
                f'<tr data-cat="{cat}" data-state="{state}">'
                f'<th scope="row">{name}</th>'
                f'<td>{desc}</td>'
                f'<td><span class="cat-tag">{cat_labels[cat]}</span></td>'
                f'<td>{client}</td>'
                f'<td class="cat-year">{year}</td>'
                f'<td class="cat-status">{st_html}</td>'
                f'</tr>'
            )
        return "\n".join(out)

    minis = [
        (t("Darček", "Gift"), "2026", t("Virtuálny darček, ktorý sa rozbalí otvorením skladacieho iPhonu.", "A virtual gift unwrapped by opening a foldable iPhone.")),
        (t("eBUS adaptér", "eBUS adapter"), "2026", t("Modul ESP32 pripojený na zbernicu kotla, číta stav a nastavuje teplotu.", "An ESP32 module on the boiler’s bus that reads status and sets temperature.")),
        (t("Kamery na monitore", "Cameras on a monitor"), "2026", t("Raspberry Pi ukáže po zapnutí obraz z viacerých kamier naraz.", "A Raspberry Pi displaying multiple security cameras immediately on boot.")),
        (t("Videá zo scenára", "Videos from a script"), "2026", t("Z textu vznikne komentár, animácie, titulky a hotové video.", "Turns a script into voiceover, animations, subtitles and a finished video.")),
        (t("Ping pong počítadlo", "Ping pong counter"), "2023", t("Jeden iPhone ovláda skóre, druhé zariadenie ho zobrazuje ako tabuľa.", "One iPhone controls the score while a second device displays the scoreboard.")),
        (t("Rozpoznávanie tvárí", "Face recognition"), "2023", t("Python a snímky z bezpečnostnej kamery.", "Python pipeline on security camera snapshots.")),
        (t("Počasie s mapou", "Weather with a map"), "2022", t("Predpoveď pre vybrané miesto, vyhľadávanie a interaktívna mapa.", "Forecast for a chosen location with search and map.")),
        (t("Hodnotenie hviezdičkami", "Star rating"), "2019", t("Spätná väzba pre návštevníkov showroomu, slovensky a anglicky.", "Bilingual feedback kiosk app for showroom visitors.")),
        (t("Ovládanie showroomu", "Showroom control"), "2018", t("iPad na svetlá, tienenie a scény s údajmi o teplote, CO₂ a hluku.", "iPad control for lights, shading and scenes with temperature, CO₂ and noise data.")),
        (t("Klimatizácia z iPhonu", "AC from iPhone"), "2018", t("Prvý pokus o ovládanie klimatizácie, ešte cez infračervený signál.", "Our first prototype for controlling an air conditioner over infrared.")),
        (t("Generátor textov", "Text generator"), "2017", t("Nadiktované slová premieša do nového textu. Aj ako klávesnica a v iMessage.", "Shuffles dictated words into new text, including keyboard and iMessage extensions.")),
        (t("SMS na platbu", "SMS to payment"), "2017", t("Z platobnej SMS automaticky vytiahne IBAN.", "Extracts the IBAN straight out of a payment text message.")),
    ]

    cal_pattern = "bh.b..h" ".bb.h.b" "h..bb.." "b.h..bb" ".bb.b.h"
    cal_cells = "".join(f'<i{" class=" + c if c in "bh" else ""}></i>' for c in cal_pattern)

    title = t("appFun – Portfólio: aplikácie, weby, systémy a elektronika", "appFun – Portfolio: apps, websites, systems & electronics")
    desc = t(
        "Portfólio projektov appFun v ostrej prevádzke: hostel bez recepcie, iOS aplikácie v App Store, webové platformy, inteligentné domy a vlastná elektronika.",
        "Selected work by appFun in daily operation: automated hostel systems, App Store apps, web platforms, smart homes and custom electronics.",
    )

    nav_items = [
        ("#systems", "01", t("Systémy", "Systems")),
        ("#apps", "02", t("Aplikácie", "Apps")),
        ("#web", "03", t("Weby", "Websites")),
        ("#hardware", "04", t("Hardvér", "Hardware")),
        ("#lab", "05", t("V príprave", "Lab")),
        ("#catalogue", "06", t("Katalóg", "Index")),
    ]

    footer_cta = (
        f'<a class="footer-cta" href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>'
        if CONTACT_EMAIL
        else ""
    )

    return f'''<!DOCTYPE html>
<html lang="{lang}" id="top">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#f6f5f0">
<meta name="robots" content="noindex">
<link rel="canonical" href="{BASE}{"" if sk else "en/"}">
<link rel="alternate" hreflang="sk" href="{BASE}">
<link rel="alternate" hreflang="en" href="{BASE}en/">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE_BASE}assets/og-{lang}.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{A}inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}style.css">
<script defer src="{up}app.js"></script>
</head>
<body>
<a class="skip" href="#main">{t("Preskočiť na obsah", "Skip to content")}</a>

<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="#top"><span class="brand-mark" aria-hidden="true">aF</span>appFun</a>
    <nav class="nav-links" aria-label="{t("Hlavná navigácia", "Main navigation")}">
      {"".join(f'<a href="{href}">{label}</a>' for href, _, label in nav_items)}
    </nav>
    <div class="header-right">
      <div class="lang-switch" aria-label="{t("Jazyk", "Language")}">
        {'<span aria-current="true">SK</span><a href="en/" hreflang="en" lang="en">EN</a>' if sk else '<a href="../" hreflang="sk" lang="sk">SK</a><span aria-current="true">EN</span>'}
      </div>
      <button class="nav-toggle" id="navToggle" aria-expanded="false" aria-controls="mobileDrawer" aria-label="{t("Otvoriť menu", "Open menu")}">{SVG_MENU}</button>
    </div>
  </div>
</header>

<nav class="mobile-drawer" id="mobileDrawer" aria-label="{t("Mobilná navigácia", "Mobile navigation")}">
  {"".join(f'<a href="{href}">{label}<span>{num}</span></a>' for href, num, label in nav_items)}
</nav>

<main id="main">
  <!-- HERO -->
  <section class="hero">
    <div class="wrap">
      <div class="hero-grid">
        <div>
          <div class="hero-badge"><i class="dot"></i>{t("Portfólio projektov v ostrej prevádzke · 2017–2026", "Portfolio of projects in daily operation · 2017–2026")}</div>
          <h1>{t("Softvér a&nbsp;elektronika, ktoré <em>denne pracujú.</em>", "Software &amp;&nbsp;electronics built for <em>daily use.</em>")}</h1>
          <p class="hero-lead">{t("Navrhujeme a staviame aplikácie, weby, automatizáciu budov aj vlastný hardvér na mieru. Od iOS aplikácií v App Store cez ESP32 moduly až po hostel, ktorý funguje úplne bez recepcie.", "We design and build custom apps, websites, building automation and in-house hardware. From App Store apps and ESP32 modules to a hostel running completely without a front desk.")}</p>
          <div class="hero-pills">
            <a class="pill-link" href="#systems"><i></i>{t("Systémy & AI", "Systems & AI")}</a>
            <a class="pill-link" href="#apps"><i></i>{t("iOS & macOS", "iOS & macOS")}</a>
            <a class="pill-link" href="#web"><i></i>{t("Weby & Cloud", "Web & Cloud")}</a>
            <a class="pill-link" href="#hardware"><i></i>{t("Vlastný hardvér", "Custom Hardware")}</a>
          </div>
          <div class="hero-actions">
            <a class="btn btn-dark" href="#systems">{t("Vybrané projekty", "Selected work")} {SVG_ARROW_DOWN}</a>
            <a class="btn btn-outline" href="#catalogue">{t("Kompletný katalóg", "Full index")} ({len(rows)})</a>
          </div>
        </div>

        <div class="hero-bento">
          <a class="hb-card tall data" href="#systems">
            <div class="hb-data"><b>{ghstats.share(sk)}</b><p>{t("otvorení dverí z mobilu je medzi 20:00 a 8:00", "of phone door openings happen between 20:00 and 8:00")}</p>{ghstats.bars(sk)}</div>
            <div class="hb-overlay">
              <span class="hb-tag">{t("Systém · Od 2019", "System · Since 2019")}</span>
              <span class="hb-title">GhostHost {SVG_ARROW_NE}</span>
            </div>
          </a>
          <a class="hb-card phone-bg" href="#apps">
            <img class="hb-img" src="{A}clima-01-installations.webp" alt="ClimaPilot">
            <div class="hb-overlay">
              <span class="hb-tag">iOS · iPadOS</span>
              <span class="hb-title">ClimaPilot {SVG_ARROW_NE}</span>
            </div>
          </a>
          <a class="hb-card hw-bg" href="#hardware">
            <img class="hb-img" src="{A}hw1.webp" alt="{t("Prístupové terminály", "Access terminals")}">
            <div class="hb-overlay">
              <span class="hb-tag">PCB · 3D · ESP32</span>
              <span class="hb-title">{t("Elektronika", "Hardware")} {SVG_ARROW_NE}</span>
            </div>
          </a>
        </div>
      </div>

      <dl class="proof">
        <div class="proof-item"><strong>5</strong><span>{t("aplikácií v App Store", "apps in the App Store")}</span></div>
        <div class="proof-item"><strong>{t("4 000+", "4,000+")}</strong><span>{t("rezervácií ročne cez GhostHost", "yearly bookings via GhostHost")}</span></div>
        <div class="proof-item"><strong>82&nbsp;%</strong><span>{t("správ hostí vyriešených AI bez zásahu", "guest messages handled by AI alone")}</span></div>
        <div class="proof-item"><strong>16</strong><span>{t("jazykov komunikácie pre hostí", "supported guest languages")}</span></div>
        <div class="proof-item"><strong>{len(rows)}</strong><span>{t("projektov v prevádzke a vývoji", "projects live & in development")}</span></div>
      </dl>
    </div>

    <div class="ribbon-wrap" aria-label="{t("Rýchly prehľad ukážok", "Quick visual showcase")}">
      <div class="ribbon-track">
        <div class="ribbon-group">{ribbon_group()}</div>
        <div class="ribbon-group" aria-hidden="true">{ribbon_group()}</div>
      </div>
    </div>
  </section>

  <!-- 01 SYSTEMS -->
  <section class="section" id="systems">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="eyebrow"><span class="num">01</span> / {t("Vlajkové systémy", "Flagship systems")}</span>
          <h2>{t("Prepojené prevádzky bez zbytočnej ručnej práce.", "Connected operations built to run themselves.")}</h2>
        </div>
        <p>{t("Komplexné riešenia, kde web, pokladňa, prístupové zámky, dotykové panely aj AI agenti fungujú ako jeden celok.", "End-to-end systems where websites, POS tills, smart locks, wall panels and AI agents work as one cohesive platform.")}</p>
      </div>

      <!-- GhostHost -->
      <article class="case-dark reveal">
        <div class="case-pad">
          <div class="gh-head">
            <div>
              <span class="eyebrow" style="color:var(--dark-muted)"><i class="dot"></i>Schöndorf Hostel · {t("V prevádzke od 2019", "Live since 2019")}</span>
              <h3>GhostHost</h3>
            </div>
            <div>
              <p>{t("Kompletný systém pre hostel v Bratislave bez klasickej recepcie. Rezervácia, online check-in v mobile, jediný kód na bránu, izbu aj skrinku, platby a plán upratovania.", "A complete system for a Bratislava hostel with no front desk. Direct booking, mobile check-in, one code for the gate, room and locker, payments and housekeeping.")}</p>
              <div class="gh-actions">
                <a class="btn btn-light" href="{GH}" {ext}>{t("Ako funguje GhostHost", "How GhostHost works")} {SVG_ARROW_NE}</a>
              </div>
            </div>
          </div>

          <div class="stage-bar">
            <div class="tab-group" role="tablist" aria-label="{t("Ukážky GhostHost", "GhostHost previews")}">
              <button class="tab-btn" role="tab" aria-selected="true" data-stage-tab="data">{t("Čísla z prevádzky", "Usage data")}</button>
              <button class="tab-btn" role="tab" aria-selected="false" data-stage-tab="kiosk">{t("Dotykový kiosk", "Touchscreen kiosk")}</button>
              <button class="tab-btn" role="tab" aria-selected="false" data-stage-tab="lock">{t("Kódový zámok", "Smart door lock")}</button>
            </div>
            
          </div>

          <div class="gh-stage">
            <div class="gh-panel gh-data" data-stage-panel="data">
              <div class="ghd-main">
                <p class="ghd-head"><b>{ghstats.share(sk)}</b><span>{t("otvorení dverí z mobilu je medzi 20:00 a 8:00. Vtedy, keď by recepcia potrebovala večernú a nočnú zmenu.", "of phone door openings happen between 20:00 and 8:00, when a reception desk would need evening and night shifts.")}</span></p>
                {ghstats.bars(sk)}
                <p class="ghd-src"><i></i>{t("večer a noc", "evening and night")}<i></i>{t("deň", "day")}<span>{t(f"{ghstats.total(sk)} otvorení za 29 dní, 17. 11. – 15. 12. 2026", f"{ghstats.total(sk)} openings in 29 days, 17 Nov – 15 Dec 2026")}</span></p>
              </div>
              <ul class="ghd-side">
                <li><b>0</b>{t("nočných zmien. Hosť sa ubytuje aj o druhej ráno.", "night shifts. Guests check in even at 2 a.m.")}</li>
                <li><b>~240</b>{t("prístupových kódov systém každých 15 minút porovná so zámkami.", "access codes are compared with the locks every 15 minutes.")}</li>
                <li><b>10&nbsp;min</b>{t("je interval, v ktorom sa platby párujú s rezerváciami.", "is how often payments are matched to bookings.")}</li>
              </ul>
            </div>
            <div class="gh-panel fit-kiosk" data-stage-panel="kiosk" hidden>
              <button class="zoom-btn" style="height:100%" data-zoom-src="{A}kiosk.webp" data-zoom-cap="{escape(t("GhostHost – dotykový kiosk s informáciami a navigáciou k posteli", "GhostHost – touchscreen kiosk with info and wayfinding"))}">
                <img src="{A}kiosk.webp" alt="{t("Úvodná obrazovka kiosku", "Kiosk home screen")}" loading="lazy">
                {zoom_overlay("kiosk", "")}
              </button>
            </div>
            <div class="gh-panel fit-lock" data-stage-panel="lock" hidden>
              <button class="zoom-btn" style="height:100%" data-zoom-src="{A}lock.webp" data-zoom-cap="{escape(t("GhostHost – kódový zámok na dverách izby", "GhostHost – keypad lock on a room door"))}">
                <img src="{A}lock.webp" alt="{t("Kódový zámok na dverách", "Keypad door lock")}" loading="lazy">
                {zoom_overlay("lock", "")}
              </button>
            </div>
          </div>

          <div class="gh-flow">
            <div class="flow-card">
              <span class="flow-step">01 · {t("Pred príchodom", "Before arrival")}</span>
              <h4>{t("Online check-in v mobile", "Mobile check-in")}</h4>
              <p>{t("Hosť zaplatí a vyplní údaje z domu. Systém vygeneruje osobný kód platný presne na čas pobytu.", "Guests pay and check in from their phone. A personal code is generated for the exact stay window.")}</p>
            </div>
            <div class="flow-card">
              <span class="flow-step">02 · {t("Prístup a navigácia", "Access & wayfinding")}</span>
              <h4>{t("Jeden kód na všetko", "One code for all")}</h4>
              <p>{t("Ten istý kód otvorí bránu, izbu aj skrinku. Kiosk s 3D mapou ukáže presnú cestu k posteli.", "The same code opens the gate, room and locker. A 3D map kiosk guides guests straight to their bed.")}</p>
            </div>
            <div class="flow-card highlight">
              <span class="flow-step">03 · {t("AI agenti · 7 kanálov", "AI agents · 7 channels")}</span>
              <div class="flow-stat">82&nbsp;%</div>
              <p>{t("správ odchádza bez zásahu človeka. Medián odpovede na chate je 20 sekúnd (merané 23. 8. – 11. 11. 2026).", "of guest messages handled without human intervention. Median chat reply: 20 s (measured 23 Aug – 11 Nov 2026).")}</p>
            </div>
            <div class="flow-card">
              <span class="flow-step">04 · {t("Po odchode", "After check-out")}</span>
              <h4>{t("Expirácia a upratovanie", "Auto-expire & cleaning")}</h4>
              <p>{t("Prístupový kód automaticky zanikne a personál vidí aktuálny plán upratovania priamo v systéme.", "The code expires automatically and staff see the live housekeeping schedule in the same system.")}</p>
            </div>
          </div>
        </div>
      </article>

      <div class="flagship-stack">
        <!-- Café -->
        <article class="cafe-card reveal">
          <div class="cafe-photo">
            <img src="{A}cafe.webp" alt="{t("Interiér kaviarne Schöndorf", "Schöndorf Café interior")}" loading="lazy">
            <div class="cafe-phones">
              <button class="phone-shot zoom-btn" data-zoom-src="{A}cafe-credit-{t("sk", "en")}.webp" data-zoom-cap="{escape(t("Schöndorf Café – kredit s platobným QR kódom, ukážkové údaje", "Schöndorf Café – credit with a payment QR code, sample data"))}">
                <img src="{A}cafe-credit-{t("sk", "en")}.webp" alt="{t("Kredit v kaviarni v mobile", "Café credit on the phone")}" loading="lazy">{zoom_overlay("cafe-credit", "")}
              </button>
              <button class="phone-shot zoom-btn" data-zoom-src="{A}cafe-wallet-{t("sk", "en")}.webp" data-zoom-cap="{escape(t("Schöndorf Café – karta v Apple Wallet, ukážkové údaje", "Schöndorf Café – card in Apple Wallet, sample data"))}">
                <img src="{A}cafe-wallet-{t("sk", "en")}.webp" alt="{t("Karta kaviarne v Apple Wallet", "Café card in Apple Wallet")}" loading="lazy">{zoom_overlay("cafe-wallet", "")}
              </button>
            </div>
          </div>
          <div class="cafe-body">
            <span class="eyebrow"><i class="dot"></i>Schöndorf Café · {t("Ekosystém prevádzky", "Venue ecosystem")}</span>
            <h3>{t("Kaviareň na jeden QR kód", "A café powered by one QR code")}</h3>
            <p class="intro">{t("Prepojili sme web, pokladňu Dotykačka, Apple/Google Wallet zákazníka, dotykovú stanicu pri pulte aj telemetriu kávovaru.", "We connected the website, Dotykačka till, customer Wallet passes, a custom counter station and espresso machine telemetry.")}</p>
            <ul class="mini-grid">
              {"".join(f'<li><h4><i>{n}</i>{h}</h4><p>{p}</p></li>' for n, h, p in cafe_feats)}
            </ul>
          </div>
        </article>

        <!-- Smart Homes -->
        <article class="home-card reveal">
          <div class="home-top">
            <div>
              <span class="eyebrow" style="color:#9ebdb8"><i class="dot"></i>Home Assistant · {t("Energetika a budovy", "Energy & buildings")}</span>
              <h3>{t("Inteligentné domy a budovy", "Smart homes & buildings")}</h3>
            </div>
            <p>{t("Vlastné dotykové panely a automatizácie, ktoré sa rozhodujú samy — podľa výroby fotovoltiky, nízkej tarify, počasia aj teploty v izbách.", "Custom touch panels and autonomous automations driven by solar production, off-peak tariffs, weather and room temperatures.")}</p>
          </div>

          <div class="ha-panels">
            <figure class="ha-bezel">
              <button class="zoom-btn" data-zoom-src="{A}panel-home.webp" data-zoom-cap="{escape(t("Dom so solárom – hlavný dotykový panel (vírivka, nabíjanie, FVE)", "Solar home – main touch panel (hot tub, EV charging, PV)"))}">
                <img src="{A}panel-home.webp" alt="{t("Hlavný panel domu", "Home control panel")}" loading="lazy">
                {zoom_overlay("panel-home", "")}
              </button>
              <figcaption>{t("Hlavný prehľad domu", "Main home dashboard")}</figcaption>
            </figure>
            <figure class="ha-bezel">
              <button class="zoom-btn" data-zoom-src="{A}panel-pv.webp" data-zoom-cap="{escape(t("Dom so solárom – denná výroba a spotreba fotovoltiky", "Solar home – daily PV production and consumption"))}">
                <img src="{A}panel-pv.webp" alt="{t("Graf solárnej výroby", "Solar generation graph")}" loading="lazy">
                {zoom_overlay("panel-pv", "")}
              </button>
              <figcaption>{t("Výroba a toky energie", "Solar production & flows")}</figcaption>
            </figure>
            <figure class="ha-bezel">
              <button class="zoom-btn" data-zoom-src="{A}panel-spa.webp" data-zoom-cap="{escape(t("Dom so solárom – vlastný modul pre ovládanie vírivky MSpa", "Solar home – custom MSpa hot tub control module"))}">
                <img src="{A}panel-spa.webp" alt="{t("Ovládanie vírivky MSpa", "MSpa hot tub controls")}" loading="lazy">
                {zoom_overlay("panel-spa", "")}
              </button>
              <figcaption>{t("Vírivka MSpa na mieru", "Custom MSpa integration")}</figcaption>
            </figure>
          </div>

          <div class="home-grid">
            {"".join(f'<div class="home-feat"><h4>{h}</h4><p>{p}</p></div>' for h, p in home_feats)}
          </div>
        </article>
      </div>
    </div>
  </section>

  <!-- 02 MOBILE APPS -->
  <section class="section" id="apps">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="eyebrow"><span class="num">02</span> / {t("Mobilné aplikácie", "Mobile apps")}</span>
          <h2>{t("Päť vlastných aplikácií priamo v App Store.", "Five in-house apps live on the App Store.")}</h2>
        </div>
        <p>{t("Od špecializovaného nástroja pre servisných technikov v teréne cez automatickú knihu jázd pre CarPlay až po hry pre rodiny a skladací iPhone.", "From a specialist tool for field HVAC technicians and automatic CarPlay mileage tracking to family and foldable-iPhone games.")}</p>
      </div>

      <!-- ClimaPilot Flagship (all 3 screens!) -->
      <article class="clima-card reveal">
        <div class="clima-info">
          <div class="app-head-row">
            <img src="{A}icon-climapilot.webp" alt="ClimaPilot icon" width="64" height="64" loading="lazy">
            <div>
              <span class="eyebrow"><i class="dot"></i>{t("Vlastný produkt · 2026", "In-house product · 2026")}</span>
              <h3>ClimaPilot</h3>
            </div>
          </div>
          <p>{t("Pomocník do terénu pre technikov chladenia, klimatizácií a tepelných čerpadiel. Kompletná evidencia inštalácií, kontroly únikov F-plynov, export PDF protokolov a priama tlač servisných štítkov z mobilu.", "A field companion for refrigeration, air-conditioning and heat pump technicians. Full equipment records, F-gas leak checks, PDF customer reports and direct service label printing from a phone.")}</p>
          <div class="spec-pills">
            <span class="spec-pill"><b>17</b> {t("odborných výpočtov", "calculators")}</span>
            <span class="spec-pill"><b>10</b> {t("jazykov", "languages")}</span>
            <span class="spec-pill">iPhone &amp; iPad</span>
            <span class="spec-pill">PDF + {t("tlač štítkov", "label print")}</span>
          </div>
          <div class="gh-actions">
            <a class="btn btn-dark" href="{AS}6846401039" {ext}>App Store {SVG_ARROW_NE}</a>
            <a class="btn btn-outline" href="https://maddog.sk/climapilot/{'sk/' if sk else ''}" {ext}>{t("Web aplikácie", "Product website")} {SVG_ARROW_NE}</a>
          </div>
        </div>
        <div class="clima-stage">
          <button class="phone-shot zoom-btn" data-zoom-src="{A}clima-01-installations.webp" data-zoom-cap="{escape(t("ClimaPilot – evidencia inštalácií a kontrol", "ClimaPilot – installation list and inspections"))}">
            <img src="{A}clima-01-installations.webp" alt="{t("Zoznam inštalácií v ClimaPilot", "ClimaPilot installation list")}" loading="lazy">
          </button>
          <button class="phone-shot zoom-btn" data-zoom-src="{A}clima-02-detail.webp" data-zoom-cap="{escape(t("ClimaPilot – detail a servisná história zariadenia", "ClimaPilot – equipment detail and service history"))}">
            <img src="{A}clima-02-detail.webp" alt="{t("Detail zariadenia v ClimaPilot", "ClimaPilot equipment detail")}" loading="lazy">
          </button>
          <button class="phone-shot zoom-btn" data-zoom-src="{A}clima-03-labels.webp" data-zoom-cap="{escape(t("ClimaPilot – návrh a tlač servisných štítkov", "ClimaPilot – designing and printing service labels"))}">
            <img src="{A}clima-03-labels.webp" alt="{t("Tlač štítkov v ClimaPilot", "ClimaPilot label printing")}" loading="lazy">
          </button>
        </div>
      </article>

      <div class="apps-grid">
        {"".join(
            f'<a class="app-card reveal" href="{AS}{ident}" {ext}>'
            f'<div class="app-visual{" framed" if framed else ""}"><img src="{A}{img}.webp" alt="{escape(name)}" loading="lazy"></div>'
            f'<div class="app-body">'
            f'<div class="app-meta"><img src="{A}icon-{icon}.webp" alt="" width="44" height="44" loading="lazy"><div><h4>{name}</h4><span class="app-plat">{plat}</span></div></div>'
            f'<p>{txt}</p>'
            f'<span class="card-link">App Store {SVG_ARROW_NE}</span>'
            f'</div></a>'
            for img, icon, name, plat, txt, ident, framed in apps_other
        )}
      </div>
    </div>
  </section>

  <!-- 03 WEBSITES & WEB APPS -->
  <section class="section" id="web">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="eyebrow"><span class="num">03</span> / {t("Weby a webové aplikácie", "Websites & web apps")}</span>
          <h2>{t("Od prezentačných webov po pracovné nástroje v prehliadači.", "From conversion-focused websites to browser-based tools.")}</h2>
        </div>
        <p>{t("Rýchle weby pre firmy aj plnohodnotné webové aplikácie s mapami, plánovaním zmien a offline režimom.", "Fast business websites alongside full web applications featuring route maps, shift planning and offline support.")}</p>
      </div>

      <div class="webs-grid">
        <article class="web-card wide reveal">
          <div class="browser-top"><span class="dots"><i></i><i></i><i></i></span><span class="url-pill">acmont.sk</span></div>
          <div class="web-shot">
            <button class="zoom-btn" style="height:100%" data-zoom-src="{A}web-acmont.webp" data-zoom-cap="ACmont.sk – {escape(t('web pre montáž a servis klimatizácií a tepelných čerpadiel', 'website for an HVAC and heat pump installer'))}">
              <img src="{A}web-acmont.webp" alt="ACmont.sk" loading="lazy">
              {zoom_overlay("web-acmont", "")}
            </button>
          </div>
          <div class="web-body">
            <div class="web-body-top"><h3>ACmont</h3><a class="card-link" href="https://acmont.sk/" {ext}>acmont.sk {SVG_ARROW_NE}</a></div>
            <p>{t("Firemný web pre montáž a servis klimatizácií a tepelných čerpadiel s prehľadom služieb, pôsobnosti a priamym dopytom.", "Company website for air-conditioning and heat pump installation and servicing with clear coverage and direct enquiries.")}</p>
          </div>
        </article>

        <article class="web-card narrow reveal">
          <div class="browser-top"><span class="dots"><i></i><i></i><i></i></span><span class="url-pill">schoendorf.sk</span></div>
          <div class="web-shot">
            <button class="zoom-btn" style="height:100%" data-zoom-src="{A}web-hostel.webp" data-zoom-cap="Schöndorf Hostel – {escape(t('priama rezervácia, platba a online check-in', 'direct booking, payment and online check-in'))}">
              <img src="{A}web-hostel.webp" alt="Schöndorf Hostel" loading="lazy">
              {zoom_overlay("web-hostel", "")}
            </button>
          </div>
          <div class="web-body">
            <div class="web-body-top"><h3>Schöndorf Hostel</h3><a class="card-link" href="https://schoendorf.sk/" {ext}>schoendorf.sk {SVG_ARROW_NE}</a></div>
            <p>{t("Priama rezervácia bez provízií, platba, online check-in, blog aj kaviareň.", "Direct commission-free booking, payment, online check-in, blog and café.")}</p>
          </div>
        </article>

        <article class="web-card reveal">
          <div class="browser-top"><span class="dots"><i></i><i></i><i></i></span><span class="url-pill">shiftnest.eu</span></div>
          <div class="web-shot">
            <button class="zoom-btn" style="height:100%" data-zoom-src="{A}web-shiftnest.webp" data-zoom-cap="ShiftNest – {escape(t('plánovanie pracovných zmien pre tímy', 'team shift scheduling web app'))}">
              <img src="{A}web-shiftnest.webp" alt="ShiftNest" loading="lazy">
              {zoom_overlay("web-shiftnest", "")}
            </button>
          </div>
          <div class="web-body">
            <div class="web-body-top"><h3>ShiftNest</h3><a class="card-link" href="https://shiftnest.eu/" {ext}>shiftnest.eu {SVG_ARROW_NE}</a></div>
            <p>{t("Webová aplikácia na plánovanie zmien. Členovia tímu označia dostupnosť, vedúci poskladá rozpis v spoločnom kalendári.", "Staff shift planning web app. Team members mark availability and managers assemble the rota in one shared calendar.")}</p>
          </div>
        </article>

        <article class="web-card reveal">
          <div class="browser-top"><span class="dots"><i></i><i></i><i></i></span><span class="url-pill">maddog.sk/taxdrive</span></div>
          <div class="web-shot">
            <button class="zoom-btn" style="height:100%" data-zoom-src="{A}web-taxdrive.webp" data-zoom-cap="TaxDrive Cloud – {escape(t('trasy na mape a exporty knihy jázd do PDF a CSV', 'route maps and PDF/CSV mileage exports'))}">
              <img src="{A}web-taxdrive.webp" alt="TaxDrive Cloud" loading="lazy">
              {zoom_overlay("web-taxdrive", "")}
            </button>
          </div>
          <div class="web-body">
            <div class="web-body-top"><h3>TaxDrive Cloud</h3><a class="card-link" href="{TD}" {ext}>{t("Otvoriť web", "Visit app")} {SVG_ARROW_NE}</a></div>
            <p>{t("Webový spoločník pre iPhone aplikáciu TaxDrive. Trasy na mape, správa vozidiel a vodičov, exporty do PDF a CSV pre účtovníctvo.", "Browser companion to TaxDrive for iPhone. Route maps, vehicles, drivers and PDF/CSV exports for accounting.")}</p>
          </div>
        </article>

        <article class="web-card wide reveal">
          <div class="browser-top"><span class="dots"><i></i><i></i><i></i></span><span class="url-pill">maddog.sk/climapilot</span></div>
          <div class="web-shot">
            <button class="zoom-btn" style="height:100%" data-zoom-src="{A}web-climapilot.webp" data-zoom-cap="{escape(t('Web ClimaPilot – produktová stránka v 10 jazykoch', 'ClimaPilot website – product site in 10 languages'))}">
              <img src="{A}web-climapilot.webp" alt="ClimaPilot Web" loading="lazy">
              {zoom_overlay("web-climapilot", "")}
            </button>
          </div>
          <div class="web-body">
            <div class="web-body-top"><h3>{t("Web ClimaPilot", "ClimaPilot website")}</h3><a class="card-link" href="https://maddog.sk/climapilot/{'sk/' if sk else ''}" {ext}>{t("Otvoriť web", "Visit site")} {SVG_ARROW_NE}</a></div>
            <p>{t("Produktová stránka aplikácie v desiatich jazykoch, kde si technici pozrú pracovné postupy a ukážky ešte pred stiahnutím.", "Ten-language product site letting technicians preview ClimaPilot workflows and screens before downloading.")}</p>
          </div>
        </article>

        <article class="web-card narrow frog-card reveal">
          <div class="browser-top"><span class="dots"><i></i><i></i><i></i></span><span class="url-pill">offline-first PWA</span></div>
          <div class="web-shot">
            <button class="zoom-btn" style="display:flex;justify-content:center" data-zoom-src="{A}frog.webp" data-zoom-cap="{escape(t('Sčítanie žiab – offline mobilný web pre dobrovoľníkov', 'Frog count – offline-first mobile web app for volunteers'))}">
              <img src="{A}frog.webp" alt="{t("Sčítanie žiab", "Frog count")}" loading="lazy">
            </button>
          </div>
          <div class="web-body">
            <h3>{t("Sčítanie žiab", "Frog count")}</h3>
            <p>{t("Terénny mobilný web pre ochranu prírody. Funguje aj bez signálu a záznamy odošle po obnovení pripojenia.", "Field mobile web app for conservation volunteers. Works offline and syncs once coverage returns.")}</p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <!-- 04 CUSTOM ELECTRONICS & HARDWARE (DARK BAND) -->
  <section class="dark-band" id="hardware">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="eyebrow"><span class="num">04</span> / {t("Elektronika a hardvér na mieru", "Custom electronics & hardware")}</span>
          <h2>{t("Keď nestačí len softvér, navrhneme vlastné zariadenie.", "When software alone isn’t enough, we build the hardware too.")}</h2>
        </div>
        <p>{t("Návrh elektroniky, firmvér pre ESP32, reverzné prepojenie zberníc klimatizácií a kotlov aj vlastné 3D tlačené kryty.", "Circuit design, ESP32 firmware, air-conditioning and boiler bus interfaces, and 3D-printed enclosures.")}</p>
      </div>

      <div class="eng-split">
        <!-- Samsung AC -->
        <article class="eng-card reveal">
          <div>
            <span class="eyebrow"><i class="dot"></i>ESP32 · {t("Domácnosti", "Homes")}</span>
            <h3 style="margin-top:8px">{t("Klimatizácie Samsung v mobile", "Samsung AC on your phone")}</h3>
            <p style="margin-top:10px">{t("Vlastný modul priamo v jednotke a vlastný portál namiesto SmartThings. Teplota, režimy, WindFree, automatizácie aj meranie spotreby odkiaľkoľvek.", "A custom module inside the unit paired with our own portal instead of SmartThings. Control temperature, WindFree, automations and power use from anywhere.")}</p>
          </div>
          <div class="eng-phones">
            <button class="phone-shot zoom-btn" data-zoom-src="{A}ac-home.webp" data-zoom-cap="{escape(t('Samsung AC – ovládanie teploty a režimu WindFree', 'Samsung AC – temperature and WindFree control'))}">
              <img src="{A}ac-home.webp" alt="{t("Ovládanie klimatizácie", "AC control screen")}" loading="lazy">
            </button>
            <button class="phone-shot zoom-btn" data-zoom-src="{A}ac-auto.webp" data-zoom-cap="{escape(t('Samsung AC – automatizácie podľa času a teploty', 'Samsung AC – time and temperature automations'))}">
              <img src="{A}ac-auto.webp" alt="{t("Automatizácie klimatizácie", "AC automations")}" loading="lazy">
            </button>
          </div>
        </article>

        <!-- Wireless S-NET -->
        <article class="eng-card reveal">
          <div>
            <span class="eyebrow"><i class="dot"></i>F1/F2 · {t("Servisní technici", "Service technicians")}</span>
            <h3 style="margin-top:8px">{t("Bezdrôtový S-NET a záznamník", "Wireless S-NET & bus logger")}</h3>
            <p style="margin-top:10px">{t("Prepojí zbernicu F1/F2 so servisným programom S-NET Pro cez Wi-Fi bez kábla — a funguje aj samostatne ako záznamník pre mobil bez Windows notebooku.", "Bridges the F1/F2 bus to S-NET Pro over Wi-Fi with no cable — and doubles as a standalone logger viewable straight on a phone without a Windows laptop.")}</p>
          </div>
          <div class="bus-flow" aria-label="{t("Schéma prepojenia S-NET", "S-NET architecture")}">
            <div class="bus-node"><b>S-NET Pro</b><span>{t("alebo mobil", "or phone")}</span></div>
            <div class="bus-node mid"><b>Wi-Fi · ESP32</b><span>{t("náš modul + log", "custom module")}</span></div>
            <div class="bus-node"><b>F1 / F2</b><span>{t("zbernica jednotky", "AC bus")}</span></div>
          </div>
          <div class="eng-phones">
            <button class="phone-shot zoom-btn" data-zoom-src="{A}snet-values.webp" data-zoom-cap="{escape(t('Bezdrôtový S-NET – živé diagnostické hodnoty v mobile', 'Wireless S-NET – live diagnostic values on a phone'))}">
              <img src="{A}snet-values.webp" alt="{t("Namerané hodnoty S-NET", "S-NET readings")}" loading="lazy">
            </button>
            <button class="phone-shot zoom-btn" data-zoom-src="{A}snet-log.webp" data-zoom-cap="{escape(t('Bezdrôtový S-NET – záznam správ zo zbernice', 'Wireless S-NET – bus event log'))}">
              <img src="{A}snet-log.webp" alt="{t("Záznam správ S-NET", "S-NET log")}" loading="lazy">
            </button>
          </div>
        </article>
      </div>

      <!-- Access Terminals 3D Renders -->
      <article class="hw-shelf reveal">
        <div class="hw-shelf-head">
          <div>
            <span class="eyebrow"><i class="dot amber"></i>{t("Nasadzujeme · Vlastná elektronika & 3D tlač", "Rolling out · In-house PCB & 3D print")}</span>
            <h3>{t("Prístupové terminály", "Access terminals")}</h3>
          </div>
          <p>{t("Kód, karta alebo QR kód. Pre vstup do hostela aj skriniek sme navrhli vlastnú elektroniku, firmvér a kryty na 3D tlač. Overenie vstupu funguje spoľahlivo aj pri výpadku internetu.", "Code, card or QR. For hostel entrances and lockers we designed the electronics, firmware and 3D-printed enclosures. Access verification keeps working even when the internet is down.")}</p>
        </div>
        <div class="hw-renders">
          <figure class="hw-item">
            <button class="zoom-btn" data-zoom-src="{A}hw1.webp" data-zoom-cap="{escape(t('Kryt terminálu na bránu', 'Gate terminal enclosure'))}">
              <img src="{A}hw1.webp" alt="{t("Terminál na bránu", "Gate terminal")}" loading="lazy">
            </button>
            <figcaption>{t("Terminál na bránu", "Gate terminal")}</figcaption>
          </figure>
          <figure class="hw-item">
            <button class="zoom-btn" data-zoom-src="{A}hw2.webp" data-zoom-cap="{escape(t('Kryt terminálu na skrinky', 'Locker terminal enclosure'))}">
              <img src="{A}hw2.webp" alt="{t("Terminál na skrinky", "Locker terminal")}" loading="lazy">
            </button>
            <figcaption>{t("Terminál na skrinky", "Locker terminal")}</figcaption>
          </figure>
          <figure class="hw-item">
            <button class="zoom-btn" data-zoom-src="{A}hw3.webp" data-zoom-cap="{escape(t('Kryt čítačky QR kódov', 'QR reader enclosure'))}">
              <img src="{A}hw3.webp" alt="{t("QR čítačka", "QR reader")}" loading="lazy">
            </button>
            <figcaption>{t("QR čítačka", "QR reader")}</figcaption>
          </figure>
          <figure class="hw-item">
            <button class="zoom-btn" data-zoom-src="{A}hw4.webp" data-zoom-cap="{escape(t('Kompaktný prístupový terminál', 'Compact access terminal'))}">
              <img src="{A}hw4.webp" alt="{t("Kompaktný terminál", "Compact terminal")}" loading="lazy">
            </button>
            <figcaption>{t("Kompaktný terminál", "Compact terminal")}</figcaption>
          </figure>
        </div>
      </article>

      <!-- Solar & Probes -->
      <div class="hw-bottom">
        <article class="eng-card reveal">
          <div>
            <span class="eyebrow"><i class="dot"></i>{t("Horáreň Krasňany · Ostrovný systém", "Krasňany forester’s lodge · Off-grid")}</span>
            <h3 style="margin-top:8px">{t("Solárna elektráreň Krasňany", "Krasňany solar plant")}</h3>
            <p style="margin-top:10px">{t("Riadiaca jednotka pre ostrovnú elektráreň mimo siete. Stráži napätie batérie, spína menič podľa rozvrhu a všetko priebežne zaznamenáva.", "Custom controller for an off-grid solar installation. Guards battery voltage, schedules the inverter and logs operating telemetry.")}</p>
          </div>
          <div class="telemetry-img">
            <button class="zoom-btn" style="height:100%" data-zoom-src="{A}solar.webp" data-zoom-cap="{escape(t('Solárna elektráreň Krasňany – displej riadiacej jednotky', 'Krasňany solar plant – controller display'))}">
              <img src="{A}solar.webp" alt="{t("Displej solárnej riadiacej jednotky", "Solar controller display")}" loading="lazy">
              {zoom_overlay("solar", "")}
            </button>
          </div>
        </article>

        <article class="eng-card reveal">
          <div>
            <span class="eyebrow"><i class="dot"></i>{t("Prevádzky · Telemetria", "Venues · Telemetry")}</span>
            <h3 style="margin-top:8px">{t("Až 20 teplotných sond naraz", "Up to 20 temperature probes")}</h3>
            <p style="margin-top:10px">{t("Dvadsať nezávislých sond v reálnom čase, živé grafy priebehu, kompletný záznam meraní a upozornenia priamo do mobilu.", "Twenty independent live probes, real-time trend charts, complete measurement logging and instant phone alerts.")}</p>
          </div>
          <div class="telemetry-img">
            <button class="zoom-btn" style="height:100%" data-zoom-src="{A}probes.webp" data-zoom-cap="{escape(t('Teplotný monitor – 20 nezávislých sond a živý graf', 'Temperature monitor – 20 probes and live chart'))}">
              <img src="{A}probes.webp" alt="{t("Graf dvadsiatich teplotných sond", "Twenty temperature probes chart")}" loading="lazy">
              {zoom_overlay("probes", "")}
            </button>
          </div>
        </article>
      </div>

      <div class="hw-extras">
        <div class="extra-pill-card">
          <h4>{t("Daikin a vykurovanie cez ESP32", "Daikin & boiler control via ESP32")}</h4>
          <p>{t("Vlastné moduly ESP32 pripájajú na diaľkové ovládanie a automatizáciu aj klimatizácie Daikin a plynové či elektrické kotly.", "Custom ESP32 modules also bring Daikin air conditioners and boilers under remote control and automation.")}</p>
        </div>
        <div class="extra-pill-card">
          <h4>{t("Sieťová infraštruktúra UniFi", "UniFi building network")}</h4>
          <p>{t("Oddelená Wi-Fi sieť pre hostí aj prevádzkové zariadenia budovy s dvomi nezávislými internetovými prípojkami pre vysokú dostupnosť.", "Segmented UniFi Wi-Fi serving both guests and operational devices, backed by two independent internet uplinks.")}</p>
        </div>
      </div>
    </div>
  </section>

  <!-- 05 IN THE WORKS / LAB -->
  <section class="section" id="lab">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="eyebrow"><span class="num">05</span> / {t("Na čom pracujeme", "In the works")}</span>
          <h2>{t("Nové produkty v príprave.", "Next-generation products in development.")}</h2>
        </div>
        <p>{t("Aktuálne vyvíjané aplikácie a platformy na rok 2026 pre Apple ekosystém a prenájom priestorov.", "Active 2026 products currently being built for the Apple ecosystem and flexible property rentals.")}</p>
      </div>

      <div class="lab-grid">
        <article class="lab-card reveal">
          <div class="lab-stage disp-bg">
            <button class="zoom-btn" style="height:100%" data-zoom-src="{A}dispatcher.webp" data-zoom-cap="Dispatcher – {escape(t('plánovanie dňa hlasom pre iPhone, Apple Watch a CarPlay', 'voice-based day planning for iPhone, Watch & CarPlay'))}">
              <img class="ph-main" src="{A}dispatcher.webp" alt="Dispatcher iPhone" loading="lazy">
              <img class="ph-watch" src="{A}dispatcher-watch.webp" alt="Dispatcher Watch" loading="lazy">
              {zoom_overlay("dispatcher", "")}
            </button>
          </div>
          <div class="lab-body">
            <span class="status-chip"><i class="dot amber"></i>{t("Vo vývoji", "In development")}</span>
            <h3>Dispatcher</h3>
            <p>{t("Nadiktujete úlohy a aplikácia ich inteligentne rozloží do voľných okien v kalendári. Pripravujeme pre iPhone, Apple Watch a CarPlay.", "Dictate tasks and let the app fit them into free slots in your calendar. Coming for iPhone, Apple Watch and CarPlay.")}</p>
          </div>
        </article>

        <article class="lab-card reveal">
          <div class="lab-stage winko-bg">
            <button class="zoom-btn" style="height:100%;display:flex;align-items:center;justify-content:center" data-zoom-src="{A}winko.webp" data-zoom-cap="Winko – {escape(t('AI pomocník pre Mac na e-maily, preklady a dokumenty', 'AI helper for Mac for replies, translations & docs'))}">
              <img src="{A}winko.webp" alt="Winko macOS" loading="lazy">
              {zoom_overlay("winko", "")}
            </button>
          </div>
          <div class="lab-body">
            <span class="status-chip"><i class="dot amber"></i>{t("Vo vývoji", "In development")}</span>
            <h3>Winko</h3>
            <p>{t("Natívny AI pomocník pre Mac. Navrhne odpoveď na e-mail, preloží označený text a pomôže nájsť informácie vo vašich dokumentoch.", "A native AI assistant for Mac that drafts email replies, translates selected text and searches your local documents.")}</p>
          </div>
        </article>

        <article class="lab-card reveal">
          <div class="lab-stage cal-bg" aria-hidden="true">
            <div class="cal-grid">{cal_cells}</div>
          </div>
          <div class="lab-body">
            <span class="status-chip"><i class="dot amber"></i>{t("Vo vývoji", "In development")}</span>
            <h3>{t("Rezervačná platforma", "Booking platform")}</h3>
            <p>{t("Prenájom objektov na hodiny, dni aj noci s platbami, automatickými faktúrami, darčekovými poukazmi a administráciou.", "Flexible rentals by the hour, day or night with built-in payments, invoicing, gift vouchers and admin tools.")}</p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <!-- 06 FILTERABLE CATALOGUE + EXPERIMENTS -->
  <section class="section" id="catalogue">
    <div class="wrap">
      <div class="sec-head">
        <div>
          <span class="eyebrow"><span class="num">06</span> / {t("Kompletný prehľad", "Complete index")}</span>
          <h2>{t("Všetkých 29 projektov na jednom mieste.", "All 29 projects at a glance.")}</h2>
        </div>
        <p>{t("Filtrujte podľa oblasti alebo vyhľadajte konkrétny projekt, klienta či technológiu.", "Filter by discipline or search across projects, clients and technologies.")}</p>
      </div>

      <div class="cat-controls">
        <div class="filter-pills" role="group" aria-label="{t("Filtrovať projekty", "Filter projects")}">
          <button class="filter-btn" data-cat-filter="all" aria-pressed="true">{t("Všetky", "All")} <span class="cnt">{counts["all"]}</span></button>
          <button class="filter-btn" data-cat-filter="systems" aria-pressed="false">{t("Systémy", "Systems")} <span class="cnt">{counts["systems"]}</span></button>
          <button class="filter-btn" data-cat-filter="apps" aria-pressed="false">{t("Aplikácie", "Apps")} <span class="cnt">{counts["apps"]}</span></button>
          <button class="filter-btn" data-cat-filter="web" aria-pressed="false">{t("Weby", "Websites")} <span class="cnt">{counts["web"]}</span></button>
          <button class="filter-btn" data-cat-filter="hardware" aria-pressed="false">{t("Hardvér", "Hardware")} <span class="cnt">{counts["hardware"]}</span></button>
          <button class="filter-btn" data-cat-filter="dev" aria-pressed="false">{t("Vo vývoji", "In progress")} <span class="cnt">{counts["dev"]}</span></button>
        </div>
        <label class="search-box">
          {SVG_SEARCH}
          <input id="catSearch" type="search" placeholder="{t("Hľadať projekt…", "Search projects…")}" aria-label="{t("Hľadať v katalógu projektov", "Search project index")}">
        </label>
      </div>

      <div class="cat-table-wrap">
        <table class="cat-table">
          <thead>
            <tr>
              <th scope="col">{t("Projekt", "Project")}</th>
              <th scope="col">{t("Čo to je", "Description")}</th>
              <th scope="col">{t("Oblasť", "Category")}</th>
              <th scope="col">{t("Pre koho", "Client")}</th>
              <th scope="col">{t("Rok", "Year")}</th>
              <th scope="col" style="text-align:right">{t("Stav / Odkaz", "Status / Link")}</th>
            </tr>
          </thead>
          <tbody id="catalogueBody">
            {render_rows()}
          </tbody>
        </table>
        <p class="cat-empty" id="catEmpty" hidden>{t("Žiadny projekt nezodpovedá hľadaniu.", "No projects match your filter.")}</p>
      </div>

      <details class="exp-box">
        <summary>
          <div>
            <h3>{t("Menšie projekty a pokusy", "Smaller projects & experiments")} <span class="cnt-pill">{len(minis)}</span></h3>
            <p>{t("Prototypy, jednoúčelové nástroje a technické experimenty od roku 2017.", "Prototypes, single-purpose utilities and technical experiments since 2017.")}</p>
          </div>
          <span class="exp-plus" aria-hidden="true">{SVG_PLUS}</span>
        </summary>
        <ul class="exp-grid">
          {"".join(f'<li><h4>{n}</h4><span>{y}</span><p>{d}</p></li>' for n, y, d in minis)}
        </ul>
      </details>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="wrap footer-inner">
    <div class="footer-left">
      <a class="brand" href="#top"><span class="brand-mark" aria-hidden="true">aF</span>appFun</a>
      <p>{t("Aplikácie, weby, inteligentné budovy a elektronika na mieru.", "Custom apps, websites, smart buildings and electronics.")}</p>
    </div>
    <div class="footer-right">
      {footer_cta}
      <a class="back-top" href="#top">{t("Späť hore", "Back to top")} {SVG_ARROW_UP}</a>
    </div>
  </div>
</footer>

<dialog class="lightbox" id="lightbox" aria-label="{t("Zväčšený náhľad obrázka", "Full-size image preview")}">
  <div class="lb-shell">
    <img class="lb-img" alt="">
    <div class="lb-bar">
      <span class="lb-cap"></span>
      <div class="lb-controls">
        <button class="lb-btn" data-lb-prev aria-label="{t("Predchádzajúci", "Previous")}">{SVG_LEFT}</button>
        <button class="lb-btn" data-lb-next aria-label="{t("Ďalší", "Next")}">{SVG_RIGHT}</button>
        <button class="lb-btn" data-lb-close aria-label="{t("Zavrieť", "Close")}">{SVG_CLOSE}</button>
      </div>
    </div>
  </div>
</dialog>
</body>
</html>
'''


if __name__ == "__main__":
    (ROOT / "index.html").write_text(page("sk"), encoding="utf-8")
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en/index.html").write_text(page("en"), encoding="utf-8")
    (ROOT / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        '<rect width="64" height="64" rx="16" fill="#111315"/>'
        '<text x="29" y="45" text-anchor="middle" font-family="Inter,Helvetica,Arial,sans-serif" font-weight="800" font-size="34" letter-spacing="-2" fill="#fff">aF</text>'
        '<circle cx="51" cy="49" r="5" fill="#c84b24"/></svg>',
        encoding="utf-8",
    )
    print("Built index.html and en/index.html successfully.")
