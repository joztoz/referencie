#!/usr/bin/env python3
"""Builds index.html (Slovak) and en/index.html (English). Run: python3 build.py"""
from pathlib import Path

import ghstats

ROOT = Path(__file__).parent
BASE = "https://joztoz.github.io/referencie/"
AS = "https://apps.apple.com/app/id"
GH = "https://schoendorf.sk/ghosthost"
MAP = "https://schoendorf.sk/map-viewer/20260920-01/"
TD = "https://maddog.sk/taxdrive/"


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

    def web(img, url, name, text, go):
        return f'''<a class="web" href="{url}" {new}><div class="im"><img src="{A}web-{img}.webp" alt="" loading="lazy"></div><div class="tx"><h3>{name}</h3><p>{text}</p><span class="go">{go}</span></div></a>'''

    def shelf():
        items = [("dev cf", "cafe-wallet-" + t("sk", "en")), ("", "web-acmont"), ("dev", "clima-02-detail"), ("", "foldguess"), ("", "panel-pv"), ("", "web-hostel"),
                 ("obj", "hw2"), ("", "mathrace"), ("", "web-taxdrive"), ("dev ac", "ac-home"), ("", "foldfail"), ("obj", "hw1")]
        return "".join(f'<li class="{c}"><img src="{A}{i}.webp" alt=""></li>' for c, i in items)

    def sol(items):
        return "".join(f'<li><h3>{n}</h3><p>{d}</p></li>' for n, d in items)

    cafe = [
        (t("Objednávka vopred", "Ordering ahead"), t("Hosť si raňajky vyberie a zaplatí v mobile. Pri pulte ukáže QR kód a objednávka je v pokladni.", "Guests pick and pay for breakfast on their phone. They show a QR code at the counter and the order is in the till.")),
        (t("Stanica pri pulte", "Counter station"), t("Dotykový displej so skenerom. Priradí zákazníka k účtu a uplatní zľavu, nápoj zdarma alebo kredit.", "A touchscreen with a scanner. It links the customer to the bill and applies a discount, free drink or credit.")),
        (t("Kredit v telefóne", "Credit on the phone"), t("Zákazník platí predplateným kreditom. Kartu má v Apple alebo Google Wallet.", "Customers pay with prepaid credit. The card lives in Apple or Google Wallet.")),
        (t("Jedno menu všade", "One menu everywhere"), t("Vlastný editor pripraví menu na tlač, web aj kiosk a stráži, či ceny sedia s pokladňou.", "Our editor prepares the menu for print, web and kiosk, and checks prices against the till.")),
        (t("Káva v číslach", "Coffee in numbers"), t("Údaje z mlynčekov a kávovaru sa porovnávajú s predajom a kvalitou extrakcie.", "Grinder and espresso machine data is compared with sales and shot quality.")),
        (t("Prehľady pre majiteľa", "Reports for the owner"), t("Predaj, kredity, bonusy a dochádzka na jednom mieste.", "Sales, credit, bonuses and attendance in one place.")),
    ]
    home = [
        (t("Nabíjanie elektromobilov", "EV charging"), t("Viac áut naraz a čo najviac zo slnka. Systém stráži hlavný istič a využíva nízku tarifu.", "Several cars at once, using as much solar as possible. The system protects the main breaker and uses the low tariff.")),
        (t("Vírivka MSpa", "MSpa hot tub"), t("Vlastný modul a úplná integrácia. Ohrev, filter, bubliny a UV z mobilu, ohrev aj z prebytkov solárov.", "Our own module and full integration. Heating, filter, bubbles and UV from the phone, heated with surplus solar.")),
        (t("Kúrenie v byte", "Apartment heating"), t("Podľa teploty v izbách vyberá medzi radiátorom a úspornejšou klimatizáciou.", "Chooses between the radiator and the cheaper air conditioner based on room temperatures.")),
        (t("Kúrenie v hosteli", "Hostel heating"), t("Nástenné panely NSPanel v izbách ovládajú svetlo, kúrenie aj klimatizáciu.", "NSPanel wall panels in the rooms control lights, heating and air conditioning.")),
        (t("Elektrický bojler", "Electric water heater"), t("Teplota, režim a ohrev v nízkej tarife v jednom prehľade.", "Temperature, mode and low-tariff heating in one view.")),
        (t("Brána", "Gate"), t("Otvorenie z mobilu aj z panelu. Snímač ukáže, či je naozaj zatvorená.", "Opens from the phone or a panel. A sensor shows whether it is really closed.")),
        (t("Polievanie záhrady", "Garden watering"), t("Návrh aj zapojenie. Ranný a večerný program, pauza pri daždi, poistka proti zabudnutiu a spotreba vody.", "Design and installation. Morning and evening programmes, a rain pause, a safety cut-off and water usage.")),
        (t("Voda a zaplavenie", "Water and leaks"), t("Snímače zaplavenia a hlavný uzáver vody, aj pre dom na diaľku.", "Leak sensors and the main water valve, also for a house far away.")),
    ]

    rows = [
        ("GhostHost", t("Systém na prevádzku hostela bez recepcie", "System for running a hostel with no reception"), "Schöndorf Hostel", "2019–", (GH, t("Pozrieť", "View"))),
        ("ClimaPilot", t("iPhone a iPad, servis chladenia a tepelných čerpadiel", "iPhone and iPad, HVAC and heat pump service"), t("Vlastný produkt", "Own product"), "2026", (AS + "6846401039", "App Store")),
        ("FoldGuess", t("iPhone, párty hra", "iPhone, party game"), t("Vlastný produkt", "Own product"), "2026", (AS + "6832191535", "App Store")),
        ("FoldFail", t("iPhone, zábava", "iPhone, entertainment"), t("Vlastný produkt", "Own product"), "2026", (AS + "6831820307", "App Store")),
        ("Math Race Kids", t("iPhone, iPad a Apple Watch, vzdelávanie", "iPhone, iPad and Apple Watch, education"), t("Vlastný produkt", "Own product"), "2026", (AS + "6757974592", "App Store")),
        ("TaxDrive", t("iPhone a CarPlay, kniha jázd", "iPhone and CarPlay, mileage log"), t("Vlastný produkt", "Own product"), "2025", (AS + "6756425455", "App Store")),
        ("TaxDrive Cloud", t("Kniha jázd v prehliadači, mapy trás, export do PDF a CSV", "Mileage log in the browser, route maps, PDF and CSV export"), t("Vlastný produkt", "Own product"), "2025", (TD, t("Pozrieť", "View"))),
        ("ShiftNest", t("Webová aplikácia na plánovanie zmien", "Web app for staff shift planning"), t("Vlastný produkt", "Own product"), "2025–2026", ("https://shiftnest.eu/", t("Pozrieť", "View"))),
        ("ACmont.sk", t("Web montážnej firmy, klimatizácie a tepelné čerpadlá", "Website of an air-conditioning and heat pump installer"), "ACmont", "2026", ("https://acmont.sk/", t("Pozrieť", "View"))),
        ("Schöndorf Hostel", t("Web s rezerváciou, platbou a online check-inom", "Website with booking, payment and online check-in"), "Schöndorf Hostel", "2026", ("https://schoendorf.sk/", t("Pozrieť", "View"))),
        (t("Web ClimaPilot", "ClimaPilot website"), t("Produktová stránka v 10 jazykoch", "Product page in 10 languages"), t("Vlastný produkt", "Own product"), "2026", ("https://maddog.sk/climapilot/" + ("sk/" if sk else ""), t("Pozrieť", "View"))),
        (t("3D mapa a kiosk", "3D map and kiosk"), t("Navigácia hostí po budove", "Guest wayfinding inside the building"), "Schöndorf Hostel", "2026", (MAP, t("Pozrieť", "View"))),
        (t("Systém kaviarne", "Café system"), t("Pokladňa, objednávky vopred, kredit, menu a prehľady", "Till, ordering ahead, credit, menu and reports"), "Schöndorf Café", "2026", t("V prevádzke", "Live")),
        (t("Karty do Apple a Google Wallet", "Apple and Google Wallet passes"), t("Vstup a zľavy jedným QR kódom", "Access and discounts with one QR code"), "Schöndorf Hostel", "2026", t("V prevádzke", "Live")),
        (t("AI agenti", "AI agents"), t("Odpovede hosťom, prístupové kódy, dohľad nad systémom", "Guest replies, access codes, system monitoring"), "Schöndorf Hostel", "2026", t("V prevádzke", "Live")),
        (t("Prístupové terminály", "Access terminals"), t("Vlastná elektronika, firmvér a kryty", "In-house electronics, firmware and enclosures"), "Schöndorf Hostel", "2026", t("Nasadzujeme", "Rolling out")),
        (t("Ovládanie klimatizácií Samsung", "Samsung air-conditioning control"), t("Vlastný modul a portál pre mobil aj počítač", "Our own module and a portal for phone and desktop"), t("Domácnosti", "Homes"), "2026", t("V prevádzke", "Live")),
        (t("Bezdrôtový S-NET", "Wireless S-NET"), t("Servisná diagnostika Samsung cez Wi-Fi", "Samsung service diagnostics over Wi-Fi"), t("Servisní technici", "Service technicians"), "2026", t("Funkčné", "Working")),
        (t("Solárna elektráreň Krasňany", "Krasňany solar plant"), t("Riadenie a záznam ostrovného systému", "Control and logging for an off-grid system"), t("Horáreň Krasňany", "Krasňany forester’s lodge"), "2026", t("V prevádzke", "Live")),
        (t("Sčítanie žiab", "Frog count"), t("Mobilný web pre dobrovoľníkov v teréne", "Mobile web app for volunteers in the field"), t("Ochrana prírody", "Nature conservation"), "2026", t("Hotové", "Done")),
        (t("Inteligentná budova", "Smart building"), t("Panely v izbách, kúrenie, klimatizácia, brány", "Room panels, heating, cooling, gates"), "Schöndorf Hostel", "2022–", t("V prevádzke", "Live")),
        (t("Dom so solárom", "Solar-powered house"), t("Nabíjanie áut, vírivka, bojler, brána, dotykový panel", "Car charging, hot tub, water heater, gate, touch panel"), t("Rodinný dom", "Family house"), "2026", t("V prevádzke", "Live")),
        (t("Úsporné kúrenie", "Efficient heating"), t("Automatický výber medzi radiátorom a klimatizáciou", "Automatic choice between radiator and air conditioner"), t("Byt", "Apartment"), "2026", t("V prevádzke", "Live")),
        (t("Polievanie záhrady", "Garden watering"), t("Automatika podľa času a počasia", "Automation by time and weather"), t("Rodinný dom", "Family house"), "2026", t("V prevádzke", "Live")),
        (t("Teplotný monitor", "Temperature monitor"), t("Až 20 nezávislých sond, grafy, záznam a upozornenia", "Up to 20 independent probes, charts, logging and alerts"), t("Prevádzky", "Venues"), "2026", t("Funkčné", "Working")),
        (t("Sieť UniFi", "UniFi network"), t("Wi-Fi pre hostí a zariadenia, dve nezávislé linky", "Wi-Fi for guests and devices, two independent uplinks"), "Schöndorf Hostel", "2026", t("V prevádzke", "Live")),
        ("Dispatcher", t("iPhone, Apple Watch a CarPlay, plánovanie hlasom", "iPhone, Apple Watch and CarPlay, planning by voice"), t("Vlastný produkt", "Own product"), "2026", t("Vo vývoji", "In development")),
        ("Winko", t("AI pomocník pre Mac", "AI helper for Mac"), t("Vlastný produkt", "Own product"), "2026", t("Vo vývoji", "In development")),
        (t("Rezervačná platforma", "Booking platform"), t("Kalendár, platby, faktúry, poukazy", "Calendar, payments, invoices, vouchers"), t("Súkromný klient", "Private client"), "2026", t("Vo vývoji", "In development")),
    ]
    tr = "".join(
        f'<tr><th scope="row">{n}</th><td>{d}</td><td class="w">{w}</td><td class="y">{y}</td><td class="s">'
        + (f'<a href="{s[0]}" {new} aria-label="{n}: {s[1]}">{s[1]}</a>' if isinstance(s, tuple) else s) + "</td></tr>\n"
        for n, d, w, y, s in rows)

    minis = [
        (t("Ping pong počítadlo", "Ping pong counter"), "2023", t("Jeden iPhone ovláda skóre, druhé zariadenie ho ukazuje ako tabuľa.", "One iPhone keeps the score, a second device shows it as a scoreboard.")),
        (t("Ovládanie showroomu", "Showroom control"), "2018", t("iPad na svetlá, tienenie a scény, s údajmi o teplote, CO₂ a hluku.", "iPad control for lights, shading and scenes, with temperature, CO₂ and noise readings.")),
        (t("Hodnotenie hviezdičkami", "Star rating"), "2019", t("Aplikácia pre návštevníkov showroomu, slovensky a anglicky.", "A feedback app for showroom visitors, in Slovak and English.")),
        (t("Darček", "Gift"), "2026", t("Virtuálny darček, ktorý sa rozbalí otvorením skladacieho iPhonu.", "A virtual gift you unwrap by opening a foldable iPhone.")),
        (t("Generátor textov", "Text generator"), "2017", t("Nadiktované slová premieša do nového textu. Aj ako klávesnica a v iMessage.", "Shuffles dictated words into a new text. Also a keyboard and iMessage extension.")),
        (t("SMS na platbu", "SMS to payment"), "2017", t("Z platobnej SMS vytiahne IBAN.", "Pulls the IBAN out of a payment text message.")),
        (t("Klimatizácia z iPhonu", "Air conditioner from iPhone"), "2018", t("Prvý pokus o ovládanie klimatizácie, ešte cez infračervený signál.", "Our first try at controlling an air conditioner, over infrared.")),
        (t("Počasie s mapou", "Weather with a map"), "2022", t("Predpoveď pre vybrané miesto, vyhľadávanie a mapa.", "Forecast for a chosen place, with search and a map.")),
        (t("Rozpoznávanie tvárí", "Face recognition"), "2023", t("Python a snímky z bezpečnostnej kamery.", "Python and snapshots from a security camera.")),
        (t("eBUS adaptér", "eBUS adapter"), "2026", t("Modul ESP32 pripojený na zbernicu kotla, číta stav a nastavuje teplotu.", "An ESP32 module on the boiler’s bus that reads its status and sets the temperature.")),
        (t("Kamery na monitore", "Cameras on a monitor"), "2026", t("Raspberry Pi ukáže po zapnutí obraz z viacerých kamier naraz.", "A Raspberry Pi that shows several cameras at once as soon as it is switched on.")),
        (t("Videá zo scenára", "Videos from a script"), "2026", t("Z textu vznikne komentár, animácie, titulky a hotové video.", "Turns text into narration, animation, subtitles and a finished video.")),
    ]
    mini = "".join(f'<li><h3>{n}</h3><span>{y}</span><p>{d}</p></li>' for n, y, d in minis)

    cal = "bh.b..h" ".bb.h.b" "h..bb.." "b.h..bb" ".bb.b.h"
    cells = "".join(f'<i{" class=" + c if c in "bh" else ""}></i>' for c in cal)
    title = t("appFun – referencie: aplikácie, weby a systémy", "appFun – selected work: apps, websites and systems")
    desc = t("Aplikácie, weby, inteligentné budovy a elektronika na mieru pre firmy, prevádzky a domácnosti. Ukážky projektov, ktoré sú v prevádzke.",
             "Apps, websites, smart buildings and custom electronics for companies, venues and homes. A selection of projects in daily use.")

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
<nav aria-label="{t("Sekcie", "Sections")}"><a href="#ghosthost">GhostHost</a><a href="#cafe">{t("Kaviareň", "Café")}</a><a href="#home">{t("Inteligentné domy", "Smart homes")}</a><a href="#apps">{t("Aplikácie", "Apps")}</a><a href="#web">{t("Weby", "Websites")}</a><a href="#hardware">{t("Hardvér", "Hardware")}</a><a href="#all">{t("Prehľad", "Overview")}</a></nav>
<div class="lang">{'<span aria-current="true">SK</span><a href="en/" hreflang="en" lang="en" aria-label="English">EN</a>' if sk else '<a href="../" hreflang="sk" lang="sk" aria-label="Slovensky">SK</a><span aria-current="true">EN</span>'}</div>
</header>
<main id="main">
<div class="hero"><div class="in">
<h1>{t("Aplikácie, weby a systémy v&nbsp;ostrej prevádzke.", "Apps, websites and systems in daily use.")}</h1>
<p class="lead">{t("Navrhujeme ich a staviame na mieru pre firmy, prevádzky aj domácnosti. Od webu cez vlastnú elektroniku po hostel, ktorý funguje bez recepcie.", "We design and build them to order for companies, venues and homes. From a website to custom electronics to a hostel that works without a reception desk.")}</p>
</div>
<div class="shelf" aria-hidden="true"><div class="track"><ul>{shelf()}</ul><ul>{shelf()}</ul></div></div>
</div>
<dl class="facts">
<div><dt>{t("aplikácií v App Store", "apps in the App Store")}</dt><dd>5</dd></div>
<div><dt>{t("rezervácií ročne cez GhostHost", "reservations a year through GhostHost")}</dt><dd>{t("4 000+", "4,000+")}</dd></div>
<div><dt>{t("jazykov pre hostí", "languages for guests")}</dt><dd>16</dd></div>
<div><dt>{t("odvtedy hostel funguje bez recepcie", "the hostel has run without a reception desk since")}</dt><dd>2019</dd></div>
</dl>

<section id="ghosthost">
<div class="case gh"><div class="top"><div><h2>GhostHost</h2></div><div>
<p>{t("Systém na mieru pre Schöndorf Hostel v Bratislave. Rezervácia, check-in v mobile, jeden kód na bránu, izbu aj skrinku, platby a upratovanie.", "A custom system for Schöndorf Hostel in Bratislava. Booking, check-in on the phone, one code for the gate, room and locker, payments and cleaning.")}</p>
<div class="acts"><a class="btn light" href="{GH}" {new}>{t("Ako to funguje", "How it works")}</a></div></div></div>
<div class="use"><figure><figcaption><b>{ghstats.share(sk)}</b><span>{t("otvorení dverí z mobilu je medzi 20:00 a 8:00. Vtedy, keď by recepcia potrebovala večernú a nočnú zmenu.", "of phone door openings happen between 20:00 and 8:00, when a reception desk would need evening and night shifts.")}</span></figcaption>
{ghstats.bars(sk)}
<p class="src"><i></i>{t("večer a noc", "evening and night")} <i></i>{t("deň", "day")}<span>{t(f"{ghstats.total(sk)} otvorení za 29 dní, 17. 11. – 15. 12. 2026", f"{ghstats.total(sk)} openings in 29 days, 17 Nov – 15 Dec 2026")}</span></p></figure>
<dl><div><dt>{t("nočných zmien. Hosť sa ubytuje aj o druhej ráno a nikto naňho nečaká.", "night shifts. Guests check in at 2 a.m. and nobody has to wait up for them.")}</dt><dd>0</dd></div>
<div><dt>{t("prístupových kódov systém každých 15 minút porovná so zámkami.", "access codes are compared with the locks every 15 minutes.")}</dt><dd>~240</dd></div>
<div><dt>{t("je interval, v ktorom sa platby párujú s rezerváciami. Nikto ich neprepisuje.", "is how often payments are matched to bookings. Nobody retypes them.")}</dt><dd>10&nbsp;min</dd></div></dl></div></div>
<div class="trio">
<div class="tile"><div class="tx"><h3>{t("Jeden kód na všetko", "One code for everything")}</h3><p>{t("Platí len počas pobytu a po odchode sám zanikne.", "Valid only for the stay, gone after check-out.")}</p></div><div class="im"><img class="cover" src="{A}lock.webp" alt="{t("Kódový zámok na dverách izby", "Keypad lock on a room door")}" loading="lazy"></div></div>
<div class="tile ai"><div class="tx"><h3>{t("AI agenti odpovedajú hosťom", "AI agents answer guests")}</h3><p>{t("Nonstop a na siedmich kanáloch.", "Around the clock, on seven channels.")}</p></div><div class="big"><b>82&nbsp;%</b><span>{t("správ odchádza bez zásahu človeka. Polovica odpovedí na chate príde do 20 sekúnd. Merané 23. 8. – 11. 11. 2026.", "of messages go out without a human. The median reply on chat takes 20 seconds. Measured 23 Aug – 11 Nov 2026.")}</span></div></div>
<div class="tile"><div class="tx"><h3>{t("Kiosk pre hostí", "Guest kiosk")}</h3><p>{t("Dotyková obrazovka s informáciami a cestou k posteli.", "A touchscreen with information and the way to your bed.")}</p></div><div class="im"><img class="scr" src="{A}kiosk.webp" alt="{t("Úvodná obrazovka kiosku", "Kiosk home screen")}" loading="lazy"></div></div>
</div>
</section>

<section id="cafe">
<div class="case cafe"><div class="ph0"><img src="{A}cafe.webp" width="1024" height="683" alt="{t("Interiér kaviarne Schöndorf s barom", "Interior of the Schöndorf café with the bar")}" loading="lazy">
<img class="ph" src="{A}cafe-credit-{t("sk", "en")}.webp" width="780" height="1688" alt="{t("Kredit v kaviarni v mobile s platobným QR kódom, ukážkové údaje", "Café credit on the phone with a payment QR code, sample data")}" loading="lazy"><img class="ph" src="{A}cafe-wallet-{t("sk", "en")}.webp" width="780" height="1688" alt="{t("Karta kaviarne v Apple Wallet, ukážkové údaje", "Café card in Apple Wallet, sample data")}" loading="lazy"></div>
<div class="l"><h2>{t("Kaviareň na jeden QR kód", "A café on one QR code")}</h2>
<p>{t("Pre Schöndorf Café sme prepojili pokladňu Dotykačka, web, mobil zákazníka a stanicu pri pulte.", "For Schöndorf Café we connected the Dotykačka till, the website, the customer’s phone and a station at the counter.")}</p></div></div>
<ul class="sol">{sol(cafe)}</ul>
</section>

<section id="home">
<div class="case home"><div class="l"><h2>{t("Inteligentné domy a budovy", "Smart homes and buildings")}</h2>
<p>{t("Home Assistant s vlastnými dotykovými panelmi. Kúrenie, solár, nabíjanie áut, vírivka aj brána na jednej obrazovke a automatika, ktorá sa rozhoduje sama.", "Home Assistant with custom touch panels. Heating, solar, car charging, hot tub and gate on one screen, with automations that decide on their own.")}</p></div>
<div class="panels"><figure><img src="{A}panel-home.webp" width="480" height="480" loading="lazy" alt="{t("Úvodná obrazovka panelu s vírivkou, nabíjaním a solárom", "Panel home screen with hot tub, charging and solar")}"></figure><figure><img src="{A}panel-pv.webp" width="480" height="480" loading="lazy" alt="{t("Výroba solárnej elektrárne počas dňa", "Solar production during the day")}"></figure><figure><img src="{A}panel-spa.webp" width="480" height="480" loading="lazy" alt="{t("Ovládanie vírivky", "Hot tub controls")}"></figure></div></div>
<ul class="sol">{sol(home)}</ul>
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
<div class="sec"><h2>{t("Weby a webové aplikácie", "Websites and web apps")}</h2></div>
<div class="webs">
{web("acmont", "https://acmont.sk/", "ACmont", t("Web firmy, ktorá montuje a servisuje klimatizácie a tepelné čerpadlá.", "Website of a company that installs and services air conditioners and heat pumps."), "acmont.sk")}
{web("hostel", "https://schoendorf.sk/", "Schöndorf Hostel", t("Priama rezervácia, platba, online check-in, blog aj kaviareň.", "Direct booking, payment, online check-in, blog and café."), "schoendorf.sk")}
{web("shiftnest", "https://shiftnest.eu/", "ShiftNest", t("Plánovanie zmien. Tím označí, kedy môže, vedúci zostaví rozpis.", "Shift planning. The team marks when they can work, the manager builds the schedule."), "shiftnest.eu")}
{web("taxdrive", TD, "TaxDrive Cloud", t("Webová časť aplikácie TaxDrive. Jazdy na mape, vozidlá, vodiči a export pre účtovníctvo.", "The web side of the TaxDrive app. Trips on a map, vehicles, drivers and exports for accounting."), t("Otvoriť web", "Open the website"))}
{web("climapilot", "https://maddog.sk/climapilot/" + ("sk/" if sk else ""), "ClimaPilot", t("Produktová stránka aplikácie v 10 jazykoch.", "The app’s product page in 10 languages."), t("Otvoriť web", "Open the website"))}
<div class="web frog"><div class="tx"><h3>{t("Sčítanie žiab", "Frog count")}</h3><p>{t("Dobrovoľníci zapisujú žaby priamo pri stanovišti. Funguje aj bez signálu, záznamy sa odošlú neskôr.", "Volunteers log frogs right at the station. It works without a signal and sends the records later.")}</p></div><div class="im"><img class="ph" src="{A}frog.webp" alt="{t("Obrazovka na sčítanie ropúch a skokanov", "Screen for counting toads and frogs")}" loading="lazy"></div></div>
</div>
</section>

<section id="hardware">
<div class="sec"><h2>{t("Elektronika na mieru", "Custom electronics")}</h2></div>
<div class="case cp sam"><div class="l"><h2>{t("Klimatizácie Samsung v mobile", "Samsung air conditioning on your phone")}</h2>
<p>{t("Vlastný modul v jednotke a vlastný portál namiesto SmartThings. Teplota, režimy, WindFree, automatizácie aj spotreba, v mobile aj na počítači, odkiaľkoľvek.", "Our own module in the unit and our own portal instead of SmartThings. Temperature, modes, WindFree, automations and power use, on phone and desktop, from anywhere.")}</p></div>
<div class="phones"><img class="ph" src="{A}ac-home.webp" alt="{t("Ovládanie teploty a režimu klimatizácie", "Temperature and mode control")}" loading="lazy" width="620" height="1342"><img class="ph" src="{A}ac-auto.webp" alt="{t("Automatizácie podľa času a teploty", "Automations by time and temperature")}" loading="lazy" width="620" height="1342"></div></div>
<div class="snet"><div class="l"><h3>{t("Bezdrôtový S-NET a záznamník v jednom", "Wireless S-NET and a logger in one")}</h3><p>{t("Servisný program S-NET Pro sa k jednotke pripojí cez Wi-Fi, bez kábla. Je však len pre Windows.", "The S-NET Pro service software connects to the unit over Wi-Fi, with no cable. But it only runs on Windows.")}</p><p>{t("Náš modul preto funguje aj sám. Zaznamenáva väčšinu udalostí zo zbernice a technik vidí teploty, kompresor, ventily aj chyby priamo v mobile.", "So our module also works on its own. It logs most events on the bus, and the technician sees temperatures, compressor, valves and faults right on the phone.")}</p>
<ol><li><b>S-NET Pro</b><span>{t("alebo mobil", "or a phone")}</span></li><li><b>Wi-Fi</b><span>{t("náš modul ESP32", "our ESP32 module")}</span></li><li><b>F1/F2</b><span>{t("zbernica klimatizácie", "air-conditioning bus")}</span></li></ol></div>
<div class="two"><img class="ph" src="{A}snet-values.webp" width="620" height="1342" loading="lazy" alt="{t("Namerané hodnoty z klimatizácie v mobile", "Live air-conditioning readings on a phone")}"><img class="ph" src="{A}snet-log.webp" width="620" height="1342" loading="lazy" alt="{t("Záznam správ zo zbernice v mobile", "Bus message log on a phone")}"></div></div>
<div class="duo">
<div class="tile sun"><div class="tx"><h3>{t("Solárna elektráreň Krasňany", "Krasňany solar plant")}</h3><p>{t("Riadiaca jednotka pre ostrovný systém pri horárni. Stráži batériu, spína menič podľa rozvrhu a všetko zaznamenáva.", "A control unit for an off-grid system at a forester’s lodge. It guards the battery, runs the inverter on a schedule and logs everything.")}</p></div><div class="im"><img class="cover" src="{A}solar.webp" alt="{t("Displej riadiacej jednotky so stavom batérie a meniča", "Control unit display showing battery and inverter status")}" loading="lazy"></div></div>
<div class="tile prb"><div class="tx"><h3>{t("Až 20 teplotných sond naraz", "Up to 20 temperature probes at once")}</h3><p>{t("Nezávislé sondy, grafy naživo, záznam celého priebehu a upozornenia do mobilu.", "Independent probes, live charts, a full log and alerts to your phone.")}</p></div><div class="im"><img src="{A}probes.webp" alt="{t("Teploty dvadsiatich sond a graf priebehu", "Readings from twenty probes and a chart")}" loading="lazy"></div></div>
</div>
<div class="hw">{"".join(f'<img src="{A}hw{i}.webp" width="700" height="800" loading="lazy" alt="{a}">' for i, a in ((1, t("Vizualizácia krytu terminálu na bránu", "Render of the gate terminal enclosure")), (2, t("Vizualizácia krytu terminálu na skrinky", "Render of the locker terminal enclosure")), (3, t("Vizualizácia krytu QR čítačky", "Render of the QR reader enclosure")), (4, t("Vizualizácia krytu menšieho terminálu", "Render of the compact terminal enclosure"))))}</div>
<div class="three">
<div><h3>{t("Prístupové terminály", "Access terminals")}</h3><p>{t("Kód, karta alebo QR. Navrhli sme elektroniku, firmvér aj 3D tlačené kryty. Fungujú aj bez internetu.", "Code, card or QR. We designed the electronics, firmware and 3D-printed enclosures. They work without internet.")}</p></div>
<div><h3>{t("Daikin a kúrenie", "Daikin and heating")}</h3><p>{t("Moduly ESP32 pripájajú k diaľkovému ovládaniu aj klimatizácie Daikin a kotol.", "ESP32 modules also bring Daikin air conditioners and a boiler under remote control.")}</p></div>
<div><h3>{t("Sieť budovy", "Building network")}</h3><p>{t("Wi-Fi sieť UniFi pre hostí aj zariadenia, s dvomi nezávislými linkami na internet.", "A UniFi Wi-Fi network for guests and devices, with two independent internet uplinks.")}</p></div>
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
<div class="sec"><h2>{t("Prehľad projektov", "Project overview")}</h2></div>
<table><thead><tr><th scope="col">{t("Projekt", "Project")}</th><th scope="col">{t("Čo to je", "What it is")}</th><th scope="col">{t("Pre koho", "Client")}</th><th scope="col">{t("Rok", "Year")}</th><th scope="col" style="text-align:right;padding-right:0">{t("Stav", "Status")}</th></tr></thead><tbody>
{tr}</tbody></table>
</section>

<section id="small">
<div class="sec"><h2>{t("Menšie projekty a pokusy", "Smaller projects and experiments")}</h2><p>{t("Prototypy, jednoúčelové nástroje a nápady, ktoré sme si vyskúšali.", "Prototypes, single-purpose tools and ideas we tried out.")}</p></div>
<ul class="mini">{mini}</ul>
</section>
</main>

<footer class="end"><span class="logo">appFun</span><a href="#main">{t("Späť hore", "Back to top")}</a></footer>
</body>
</html>
'''


(ROOT / "index.html").write_text(page("sk"), encoding="utf-8")
(ROOT / "en").mkdir(exist_ok=True)
(ROOT / "en/index.html").write_text(page("en"), encoding="utf-8")
(ROOT / ".nojekyll").touch()
(ROOT / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#0f1214"/><text x="32" y="45" text-anchor="middle" font-family="Inter,Helvetica,Arial,sans-serif" font-weight="800" font-size="38" letter-spacing="-2" fill="#fff">aF</text></svg>')
