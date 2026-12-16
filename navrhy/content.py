"""Bilingual project catalogue. Each entry supplies both the tile and its detail page."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ghstats

EMAIL = "apps@maddog.sk"
FEATURED = ["climapilot", "cafe", "terminals", "acmont", "home", "taxdrive"]
ORDER = ["ghosthost", *FEATURED, "shiftnest", "samsung", "map", "foldguess", "snet",
         "messages", "hostel", "mathrace", "taxdrive-web", "solar", "frogs",
         "climapilot-web", "wallet", "foldfail", "probes", "building", "heat",
         "garden", "network", "dispatcher", "winko", "booking"]

def catalogue(lang):
    sk = lang == 'sk'
    def t(a, b):
        return a if sk else b
    own = t('Vlastný produkt', 'In-house product')
    hostel = 'Schöndorf Hostel'
    live = t('V prevádzke', 'Live')
    lab = t('Vo vývoji', 'In development')
    app = 'https://apps.apple.com/app/id'
    climate = 'https://maddog.sk/climapilot/' + ('sk/' if sk else '')
    mapurl = 'https://schoendorf.sk/map-viewer/20260920-01/'
    mileage = 'https://maddog.sk/taxdrive/'
    website = t('Otvoriť web', 'Visit website')
    maptext = t('Otvoriť 3D mapu', 'Explore the 3D map')
    apps = t('Aplikácie', 'Apps')
    sites = t('Weby', 'Websites')
    systems = t('Systémy', 'Systems')
    hw = t('Hardvér', 'Hardware')
    categories = dict(apps=apps, web=sites, systems=systems, hardware=hw)
    data = {}

    def add(key, category, name, subtitle, owner, text, visual, images=(), *,
            year="2026", state=live, links=(), facts=(), notes=(), related=None):
        data[key] = dict(key=key, category=category, name=name, subtitle=subtitle, owner=owner, text=text,
                         visual=visual, images=images, year=year, state=state, links=links,
                         facts=facts, notes=notes, related=related)

    add('ghosthost', 'systems', 'GhostHost',
        t('Hostel bez recepcie v Bratislave', 'A Bratislava hostel without a front desk'),
        hostel,
        t('Ako ubytovať hosťa aj uprostred noci bez toho, aby naňho niekto čakal s kľúčmi? Pre Schöndorf Hostel sme prepojili rezervácie, platby, online check-in a elektronické zámky do jedného systému.',
          'How do you welcome someone at midnight without keeping a person on duty to hand over the keys? For Schöndorf Hostel, we connected bookings, payments, mobile check-in and electronic locks in a single system.'),
        'chart', ('kiosk', 'lock'), year=t('Od roku 2019', 'Since 2019'),
        links=((t('Ako funguje GhostHost', 'How GhostHost works'), 'https://schoendorf.sk/ghosthost'),),
        facts=((t('4 000+', '4,000+'), t('rezervácií ročne', 'bookings a year')),
               ('16', t('jazykov pre hostí', 'guest languages')),
               (t('82 %', '82%'), t('správ bez zásahu človeka¹', 'of messages sent automatically¹'))),
        notes=[
            (t('Pred príchodom', 'Before arrival'), t('Hosť zaplatí a vyplní údaje v mobile. Dostane osobný kód, ktorý platí len počas jeho pobytu.', 'Guests pay and check in on their phones. Each guest gets a personal code that works only during their stay.')),
            (t('Od brány až k posteli', 'From the gate to the bed'), t('Jediný kód otvorí bránu, izbu aj skrinku. Ak sa hosť potrebuje zorientovať, na kiosku si otvorí 3D mapu budovy.', 'One code opens the gate, room and locker. A kiosk with a 3D map helps guests find their way through the building.')),
            (t('Počas pobytu', 'During the stay'), t('AI agenti odpovedajú cez sedem kanálov. Polovica odpovedí v chate príde do 20 sekúnd.¹', 'AI agents reply across seven channels. Half of chat replies arrive within 20 seconds.¹')),
            (t('Večer a v noci', 'Evenings and nights'), t(f'Medzi 20:00 a 8:00 pripadá {ghstats.share(True)} otvorení dverí z mobilu. Na hostí pritom v noci nikto nečaká.²', f'Between 20:00 and 8:00 the hostel sees {ghstats.share(False)} of all phone door openings, with nobody on a night shift.²')),
            (t('Na pozadí', 'Behind the scenes'), t('Približne 240 prístupových kódov systém každých 15 minút porovná so zámkami. Platby páruje s rezerváciami každých 10 minút.', 'Around 240 access codes are compared with the locks every 15 minutes. Payments are matched to bookings every 10 minutes.')),
            (t('Po odchode', 'After check-out'), t('Prístupový kód prestane platiť a personál má v systéme plán upratovania.', 'The code expires automatically and staff can see the cleaning schedule in the same system.')),
            ('', t('¹ Údaje o komunikácii s hosťami sme merali od 23. augusta do 11. novembra 2026.', '¹ Guest messaging figures cover 23 August to 11 November 2026.')),
            ('', t(f'² Spolu {ghstats.total(True)} otvorení za 29 dní, od 17. novembra do 15. decembra 2026.', f'² {ghstats.total(False)} openings in 29 days, 17 November to 15 December 2026.'))
        ], related='terminals')

    add('climapilot', 'apps', 'ClimaPilot',
        t('Servis klimatizácií priamo v teréne', 'An HVAC service kit for the field'), own,
        t('Technik si pri zariadení otvorí servisnú históriu, zaznamená kontrolu úniku a vytlačí štítok priamo z mobilu. Z tých istých údajov pripraví pre zákazníka protokol v PDF.',
          'At the unit, technicians can review its service history, record a leak check and print a label from their phone. The same records generate a PDF report for the customer.'),
        'phones', ('clima-01-installations','clima-02-detail','clima-03-labels'),
        links=(('App Store', app+'6846401039'), (t('Web aplikácie','Product website'), climate)),
        facts=(('17', t('odborných výpočtov', 'calculators')), ('10', t('jazykov', 'languages'))),
        notes=[(t('Jedna evidencia', 'A single equipment log'), t('Aplikácia pre iPhone a iPad spája záznamy o chladení, klimatizáciách aj tepelných čerpadlách.', 'The iPhone and iPad app keeps records for refrigeration units, air conditioners and heat pumps together.'))],
        related='climapilot-web')

    add('cafe', 'systems', 'Schöndorf Café',
        t('Raňajky, kredit a zľavy na jeden QR kód', 'Breakfast, credit and discounts with one QR code'), 'Schöndorf Café',
        t('Hosť si vyberie a zaplatí raňajky v mobile. Pri pulte ukáže QR kód a obsluha vidí objednávku v pokladni. Prepojili sme web, pokladňu Dotykačka a vlastnú stanicu so skenerom.',
          'Guests order and pay for breakfast on their phones. At the counter, a QR scan brings the order up on the till. We linked the website, the Dotykačka point of sale and a custom scanning station.'),
        'phones', ('cafe-credit-'+lang,'cafe-wallet-'+lang,'cafe'),
        notes=[
            (t('Platba pri pulte','At the counter'), t('Dotyková stanica priradí zákazníka k účtu a uplatní zľavu, nápoj zdarma alebo predplatený kredit. Kartu má zákazník v Apple Wallet alebo Google Wallet.', 'The touchscreen links customers to their bill and applies a discount, a free drink or prepaid credit. The card lives in Apple Wallet or Google Wallet.')),
            (t('Jeden zdroj pre každé menu', 'One menu editor'), t('Z jedného editora vzniká jedálny lístok na tlač, web aj kiosk. Systém porovná ceny s pokladňou.', 'The same editor produces the printed menu, website and kiosk versions and checks prices against the till.')),
            (t('Čo vidí majiteľ', 'Behind the counter'), t('Majiteľ vidí predaj, kredity, bonusy a dochádzku na jednom mieste. Údaje z mlynčekov a kávovaru môže porovnať s predajom aj kvalitou extrakcie.', 'The owner can review sales, credit, rewards and attendance together, and compare grinder and espresso machine data with sales and shot quality.'))
        ], related='wallet')

    add('terminals','hardware',t('Prístupové terminály','Access terminals'),
        t('Zámky, ktoré fungujú aj bez internetu', 'Access that works even offline'), hostel,
        t('Pre vstup do hostela a skrinky sme navrhli vlastnú elektroniku, napísali firmvér a pripravili kryty na 3D tlač. Terminály vedia overiť vstup aj pri výpadku internetu.',
          'For hostel entry and lockers, we designed the electronics, wrote the firmware and developed 3D-printed enclosures. The terminals can verify access even when the internet connection drops.'),
        'units', ('hw1','hw2','hw3','hw4'), state=t('Nasadzujeme','Rolling out'),
        notes=[(t('Tri spôsoby vstupu','Three ways in'), t('Podľa typu terminálu stačí kód, karta alebo QR kód. Na obrázkoch sú vizualizácie krytov vrátane čítačky QR kódov.', 'Depending on the terminal, guests can enter with a code, a card or a QR code. The images show enclosure renders, including the QR reader.'))], related='ghosthost')

    add('acmont','web','ACmont', t('Web pre montáž a servis klimatizácií','A website for an HVAC installer'), 'ACmont',
        t('Návštevník si pozrie služby v oblasti klimatizácií a tepelných čerpadiel, zistí, kde firma pôsobí, a môže priamo z úvodnej stránky poslať dopyt.',
          'Visitors can explore air conditioning and heat pump services, see which areas the team covers and send an enquiry straight from the homepage.'),
        'browser', ('web-acmont',), links=(('acmont.sk','https://acmont.sk/'),),related='climapilot')

    add('home','systems',t('Dom so solárom','Solar-powered home'),
        t('Nabíjanie áut a ohrev vody podľa výroby', 'EV charging and water heating powered by the sun'), t('Rodinný dom','Private home'),
        t('Keď panely vyrábajú viac elektriny, než dom potrebuje, prebytky sa dajú využiť na nabíjanie áut alebo ohrev vírivky. Pre Home Assistant sme vytvorili vlastné dotykové panely a automatizácie.',
          'When the panels produce more electricity than the house needs, the surplus can charge cars or heat the hot tub. We built custom touch panels and automations for Home Assistant.'),
        'panels', ('panel-pv','panel-home','panel-spa'),
        notes=[
            (t('Viac áut naraz','Several cars at once'), t('Systém pri nabíjaní sleduje zaťaženie hlavného ističa, výrobu zo slnka aj nízku tarifu.', 'Charging takes the main breaker limit, solar generation and off-peak rates into account.')),
            (t('Vírivka a bojler','Hot tub and water heater'), t('Vlastný modul pre MSpa ovláda ohrev, filter, bubliny aj UV. Pri bojleri možno nastaviť režim a ohrev v nízkej tarife.', 'A custom MSpa module controls heating, filtration, bubbles and UV. The water heater can run on a selected mode during off-peak hours.')),
            (t('Brána a prívod vody','Gate and water supply'),t('Snímač potvrdí, či sa brána po otvorení z mobilu zavrela. V prehľade sú aj snímače zaplavenia a hlavný uzáver vody.', 'A sensor confirms the gate has closed after remote access. The panel also includes leak sensors and the main water shut-off.'))
        ], related='solar')

    add('taxdrive','apps','TaxDrive',t('Kniha jázd, ktorá sa zapisuje sama','Automatic mileage tracking'), own,
        t('Aplikácia pre iPhone a CarPlay zaznamenáva jazdy automaticky. Vodič si skontroluje trasu v mobile a podklady pre účtovníctvo nájde aj vo webovej aplikácii.',
          'The iPhone and CarPlay app records trips automatically. Drivers can review routes on their phones and use the web app to prepare mileage reports for accounting.'),
        'drive', ('taxdrive','web-taxdrive'), year='2025', links=(('App Store',app+'6756425455'),('TaxDrive Cloud',mileage)),related='taxdrive-web')

    add('taxdrive-web','web','TaxDrive Cloud',t('Trasy a exporty pre účtovníctvo','Trip maps and mileage reports'),own,
        t('Vo webovej časti knihy jázd sú trasy na mape, vozidlá aj vodiči. Pre účtovníctvo sa údaje exportujú do PDF alebo CSV.', 'The browser companion brings route maps, vehicles and drivers together. Trip records can be exported to PDF or CSV for accounting.'),
        'browser', ('web-taxdrive',), year='2025', links=((website,mileage),),related='taxdrive')
    add('shiftnest','web','ShiftNest',t('Plánovanie pracovných zmien','Staff scheduling'),own,
        t('Členovia tímu označia, kedy môžu prísť do práce. Vedúci z ich dostupnosti poskladá rozpis v spoločnom kalendári.', 'Team members mark when they can work. Their manager builds the rota from that availability in a shared calendar.'),
        'browser', ('web-shiftnest',), year='2025–2026', links=(('shiftnest.eu','https://shiftnest.eu/'),),related='cafe')
    add('hostel','web',hostel,t('Od priamej rezervácie po online check-in','Direct bookings and online check-in'),hostel,
        t('Hostia si na webe rezervujú pobyt, zaplatia a vybavia online check-in. Na rovnakom mieste nájdu blog aj kaviareň.', 'Guests book, pay and check in on the website. The same site hosts the blog and the café.'),
        'browser', ('web-hostel',), links=(('schoendorf.sk','https://schoendorf.sk/'),),related='ghosthost')
    add('climapilot-web','web',t('Web ClimaPilot','ClimaPilot website'), t('Produktová stránka v desiatich jazykoch','A product website in ten languages'),own,
        t('Servisní technici si pred stiahnutím aplikácie môžu pozrieť pracovné postupy a obrazovky ClimaPilotu vo svojom jazyku.', 'Before downloading the app, technicians can explore ClimaPilot workflows and screens in their own language.'),
        'browser', ('web-climapilot',), links=((website,climate),),related='climapilot')
    add('map','systems',t('3D mapa a kiosk','3D map and kiosk'),t('Navigácia od vstupu až k posteli','Directions from the entrance to the bed'),hostel,
        t('Hosť si na dotykovom kiosku pozrie, kde je jeho izba a ako sa k nej dostane. V interaktívnej mape môže prechádzať medzi budovami a poschodiami.', 'A guest can find their room and the route to it on a touchscreen kiosk. The interactive map lets them switch between buildings and floors.'),
        'browser', ('map3d','kiosk'),links=((maptext,mapurl),),related='ghosthost')
    add('wallet','systems',t('Karty vo Wallet','Wallet passes'),t('Jeden QR kód na vstup aj zľavy','One QR code for entry and discounts'),hostel,
        t('Hosť si uloží kartu do Apple Wallet alebo Google Wallet. Rovnaký QR kód slúži na vstup aj na uplatnenie zľavy v kaviarni.', 'Guests save their pass to Apple Wallet or Google Wallet. The same QR code grants access and applies a discount at the café.'),
        'graphic',related='cafe')
    add('messages','systems',t('AI pre hostí','Guest messaging AI'),t('Odpovede hosťom na siedmich kanáloch','Guest support across seven channels'),hostel,
        t('AI agenti odpovedajú hosťom nonstop, pracujú s prístupovými kódmi a dohliadajú na systém. Od 23. augusta do 11. novembra 2026 odišlo 82 % správ bez zásahu človeka. Polovica odpovedí v chate prišla do 20 sekúnd.',
          'AI agents answer guests around the clock, handle access codes and monitor the system. From 23 August to 11 November 2026, 82% of messages went out without human intervention. Half of chat replies arrived within 20 seconds.'),
        'stat',related='ghosthost')
    add('samsung','hardware',t('Klimatizácie Samsung','Samsung air conditioning'), t('Vlastný modul a diaľkové ovládanie','A custom module for remote control'), t('Domácnosti','Homes'),
        t('Modul priamo v jednotke komunikuje s vlastným portálom. Používateľ z mobilu aj z počítača nastaví teplotu, režim WindFree a automatizácie alebo si pozrie spotrebu.', 'A module inside the unit connects to a custom portal. From a phone or computer, users can set the temperature, switch on WindFree, define automations and check energy use.'),
        'phones',('ac-home','ac-auto'),related='snet')
    add('snet','hardware',t('Bezdrôtový S-NET','Wireless S-NET'),t('Diagnostika klimatizácie cez Wi-Fi','Air conditioning diagnostics over Wi-Fi'),t('Servisní technici','Service technicians'),
        t('Náš modul ESP32 prepojí zbernicu F1/F2 s programom S-NET Pro cez Wi-Fi. Keď technik nemá poruke počítač s Windows, modul sám zaznamená udalosti. Teploty, stav kompresora, ventily aj chyby si technik pozrie v mobile.', 'Our ESP32 module connects the F1/F2 bus to S-NET Pro over Wi-Fi. When a technician has no Windows computer handy, the module logs events on its own. Temperatures, compressor status, valves and faults are available on a phone.'),
        'phones',('snet-values','snet-log'),state=t('Funkčné','Operational'),related='samsung')
    add('solar','hardware',t('Solárna elektráreň Krasňany','Krasňany solar plant'), t('Riadenie elektrárne mimo siete','Off-grid solar control'),t('Horáreň Krasňany','Krasňany forester’s lodge'),
        t('Pri horárni sme pre ostrovnú elektráreň vytvorili riadiacu jednotku. Sleduje batériu, spína menič podľa rozvrhu a zaznamenáva priebeh prevádzky.', 'We built a controller for an off-grid solar installation at a forester’s lodge. It monitors the battery, switches the inverter on a schedule and logs operating data.'),
        'photo',('solar',),related='home')
    add('frogs','web',t('Sčítanie žiab','Frog count'), t('Zber údajov v teréne aj bez signálu','Field observations without a signal'),t('Ochrana prírody','Nature conservation'),
        t('Dobrovoľníci zapisujú počty ropúch a skokanov priamo pri stanovišti v mobilnom webe. Ak v teréne chýba signál, záznamy sa odošlú po obnovení pripojenia.', 'Volunteers log toads and frogs at each station using a mobile web app. If the area has no coverage, their records sync once the connection returns.'),
        'single', ('frog',),state=t('Hotové','Completed'),related='shiftnest')
    add('building','systems',t('Inteligentná budova','Smart building'),t('Svetlá, kúrenie a klimatizácia na jednom paneli','One panel for lights, heating and cooling'),hostel,
        t('V izbách hostela sme prepojili nástenné panely NSPanel s osvetlením, kúrením a klimatizáciou. Do automatizácie budovy sme zapojili aj brány.', 'NSPanel wall controls let hostel guests adjust the lights, heating and cooling in their rooms. The building automation system also covers the gates.'),
        'graphic',year=t('Od roku 2022','Since 2022'),related='home')
    add('heat','systems',t('Úsporné kúrenie','Efficient heating'),t('Voľba zdroja tepla podľa teploty','Room temperature guides the choice of heat source'),t('Byt','Apartment'),
        t('Podľa teploty v miestnostiach automatika vyberie radiátor alebo úspornejšiu klimatizáciu. Pri ďalších inštaláciách sme cez moduly ESP32 pripojili k diaľkovému ovládaniu aj klimatizácie Daikin a kotol.', 'Room temperature determines when to use a radiator or the more efficient air conditioner. In other installations, our ESP32 modules also bring Daikin units and a boiler under remote control.'),
        'graphic',related='samsung')
    add('garden','systems',t('Polievanie záhrady','Garden irrigation'),t('Automatické zavlažovanie s pauzou pri daždi','Automatic watering that pauses in the rain'),t('Rodinný dom','Private home'),
        t('Navrhli a zapojili sme ranné a večerné polievanie s prestávkou pri daždi. Systém sleduje spotrebu vody a zastaví aj zabudnuté polievanie.', 'We designed and wired a morning and evening watering schedule that pauses in the rain. The system tracks water use and stops watering if someone leaves it on.'),
        'graphic',related='home')
    add('probes','hardware',t('Teplotný monitor','Temperature monitor'), t('Až 20 nezávislých sond naraz','Up to 20 independent probes at once'),t('Prevádzky','Business premises'),
        t('Teploty z dvadsiatich miest vidí obsluha v grafoch naživo. Systém zaznamenáva celý priebeh merania a posiela upozornenia do mobilu.', 'Operators see live graphs for up to twenty temperature probes. The system logs the entire measurement history and sends alerts to a phone.'),
        'browser',('probes',),state=t('Funkčné','Operational'),related='solar')
    add('network','hardware',t('Sieť UniFi','UniFi network'), t('Wi-Fi s dvomi nezávislými prípojkami','Wi-Fi with two independent internet connections'),hostel,
        t('Sieť UniFi v budove slúži hosťom aj zariadeniam hostela. Má dve nezávislé pripojenia k internetu.', 'The building’s UniFi network serves both guests and hostel devices. It has two independent internet connections.'),
        'graphic',related='building')
    add('foldguess','apps','FoldGuess',t('Slovná hra na skladacom iPhone','A word game for a foldable iPhone'),own,
        t('Párty hra využíva skladací displej iPhonu. Hráči si ho postavia na stôl ako stojan so slovami na hádanie.', 'A party game built around a foldable iPhone. Players can prop it up on a table to display words for the guessing game.'),
        'game',('foldguess',),links=(('App Store',app+'6832191535'),),related='foldfail')
    add('mathrace','apps','Math Race Kids',t('Násobilka ako preteky','A times tables race'),own,
        t('Deti si precvičia násobilku samy alebo vo dvojici. Hra funguje na iPhone, iPade aj Apple Watch.', 'Children practise their times tables on their own or race against a second player. The game runs on iPhone, iPad and Apple Watch.'),
        'game',('mathrace',),links=(('App Store',app+'6757974592'),),related='foldguess')
    add('foldfail','apps','FoldFail',t('Žart s prasknutým displejom','A cracked-screen prank'),own,
        t('Aplikácia na iPhone vytvára ilúziu prasknutého displeja. Celý žart sa odohrá na obrazovke.', 'The iPhone app simulates a crack in the display. The prank takes place entirely on screen.'),
        'game',('foldfail',),links=(('App Store',app+'6831820307'),),related='foldguess')
    add('dispatcher','apps','Dispatcher',t('Plánovanie dňa hlasom','Voice-based day planning'),own,
        t('Nadiktované úlohy aplikácia rozloží do voľných okien v kalendári. Pripravujeme ju pre iPhone, Apple Watch a CarPlay.', 'The app schedules dictated tasks in free slots in the calendar. We are developing it for iPhone, Apple Watch and CarPlay.'),
        'watch',('dispatcher','dispatcher-watch'),state=lab,related='winko')
    add('winko','apps','Winko',t('AI pomocník pre Mac','An AI assistant for Mac'),own,
        t('Winko navrhne odpoveď na e-mail, preloží označený text alebo pomôže nájsť informácie v dokumentoch na Macu.', 'Winko drafts email replies, translates selected text and helps find information in documents on a Mac.'),
        'browser',('winko',),state=lab,related='dispatcher')
    add('booking','web',t('Rezervačná platforma','Booking platform'),t('Prenájom na hodiny, dni aj noci','Rentals by the hour, day or night'),t('Súkromný klient','Private client'),
        t('Pripravujeme rezervačný kalendár, v ktorom sa dajú objekty prenajať na rôzne dlhý čas. Súčasťou sú platby, faktúry, darčekové poukazy aj administrácia.', 'We are building a booking calendar for properties rented for different lengths of time. The platform includes payments, invoicing, gift vouchers and an admin panel.'),
        'graphic',state=lab,related='ghosthost')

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
    assert set(ORDER) == data.keys() and len(ORDER) == len(data)
    return categories, [data[key] for key in ORDER], sorted(minis, key=lambda x:x[1], reverse=True)
