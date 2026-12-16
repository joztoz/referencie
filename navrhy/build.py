"""Generate both static versions with Python 3.9+. No server required for preview."""
from html import escape as esc
from pathlib import Path
import hybrid
from posixpath import relpath
from content import catalogue, EMAIL, FEATURED
import ghstats

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://joztoz.github.io/referencie'
MARK = '<svg viewBox="0 0 40 40" fill="#ec4c1d" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">' + ''.join(
    f'<path transform="rotate({a} 20 20)" d="M17 1h6v13l-3 6-3-6Z"/>' for a in range(0,360,36)) + '<circle cx="20" cy="20" r="7"/></svg>'
ARROWS = {'up':'M5 12l7-7 7 7M12 5v15','down':'M5 12l7 7 7-7M12 19V4','right':'M12 5l7 7-7 7M19 12H4','left':'M12 5l-7 7 7 7M5 12h15',
          'go':'M5 19 19 5M6 5h13v13','close':'M5 5l14 14M5 19 19 5','plus':'M5 12h14M12 5v14','menu':'M2 8h20M2 16h20',
          'zoom':'M9 3H3v6M3 3l7 7m5 11h6v-6m0 6-7-7'}
def icon(name):
    return f'<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="{ARROWS[name]}"/></svg>'

def graphic(k):
    shapes = {
        'network':'M4 35Q50-6 96 35 M16 49Q50 18 84 49 M28 63Q50 42 72 63 M42 78Q50 70 58 78 M50 89v.2',
        'building':'M7 86h86M15 86V31L54 9v77M54 32h29v54M29 36v5m12-11v5M29 53v5m12-11v5M29 70v5m12-11v5M68 46v5m0 13v5',
        'garden':'M50 92V50Q50 23 10 23Q10 66 50 66 M50 50Q47 11 90 9Q90 50 50 50 M50 66 29 44 M50 50l20-20',
        'heat':'M60 18a10 10 0 0 0-20 0v41a18 18 0 1 0 20 0ZM50 37v39m23-55h11M73 33h6M73 45h11',
        'booking':'M12 23q0-5 5-5h66q5 0 5 5v60q0 5-5 5H17q-5 0-5-5ZM12 39h76M32 9v18m36-18v18M32 62l12 11 24-22',
        'wallet':'M14 31 71 9q6-2 6 6v14M6 40Q6 29 17 29h64q8 0 8 8v12M89 71v9q0 8-8 8H17Q6 88 6 77ZM94 49H70a11 11 0 1 0 0 22h24ZM72 60h1'
    }
    return f'<svg viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="5.5"><path d="{shapes[k]}"/></svg>'

def generate(lang, version):
    combined = version == 'c'
    picks = hybrid.FEATURED if combined else FEATURED
    base = SITE + '/' + version
    out = ROOT/version
    sk = lang == 'sk'
    categories, items, minis = catalogue(lang)
    lookup = {p['key']:p for p in items}
    def t(a,b):
        return a if sk else b
    def path(language, key=''):
        folder = '' if language == 'sk' else 'en/'
        projects = 'projekty' if language == 'sk' else 'projects'
        return folder + (f'{projects}/{key}.html' if key else 'index.html')

    def page(project=None):
        detail = bool(project)
        key = project['key'] if detail else ''
        target = Path(path(lang,key))
        def link(dest):
            if dest.startswith('assets/'):
                dest = '../' + dest
            if dest in ('style.css','app.js','hybrid.css','favicon.svg'):
                dest = '../navrhy/' + dest
            return relpath(dest,str(target.parent))
        def go(k):
            return link(path(lang,k))
        home = go('') if detail else ''
        def img(name, alt='', eager=False):
            url = link('assets/'+name+'.webp')
            assert (ROOT/'assets'/(name+'.webp')).exists()
            mode = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
            return f'<img src="{url}" alt="{esc(alt)}" {mode}>'
        def art(p, first=False):
            k, kind, pictures = p['key'], p['visual'], p['images']
            if kind == 'graphic':
                inside = graphic(k)
            elif kind == 'stat':
                inside = '<b>'+t('82 %','82%')+'</b>'
            elif kind == 'chart':
                note = t('otvorení dverí z mobilu je medzi 20:00 a 8:00','of phone door openings happen between 20:00 and 8:00')
                inside = f'<b>{ghstats.share(sk)}</b><em>{note}</em>' + ghstats.bars(sk).replace('<div','<span').replace('</div>','</span>')
            else:
                count = 2 if kind in ('phones','units','watch','panels') else 1
                inside = ''.join(img(i,eager=first) for i in pictures[:count])
            return f'<span class="art {kind} {k}" aria-hidden="true">{inside}</span>'

        def tile(p):
            k, cat = p['key'],p['category']
            tag = t('Vo vývoji','In development') if k in ('dispatcher','winko','booking') else categories[cat]
            if k == 'terminals':
                tag += t(' · Nasadzujeme',' · Rolling out')
            return f'''<li data-category="{cat}" data-key="{k}" class="{'pick' if k in picks else 'more'}">
<a class="tile" href="{go(k)}">{art(p)}<div class="tiletitle"><h3>{p["name"]}</h3>{icon("go")}</div>
<p>{p["subtitle"]}</p><small>{tag}</small>{hybrid.cell_details(p,t) if combined else ''}</a></li>'''

        if detail:
            title = f'{project["name"]} – {project["subtitle"]} | appFun'
            desc = project['text']
        else:
            title = t("appFun – Aplikácie, weby a elektronika na mieru","appFun – Custom apps, websites and electronics")
            desc = t('Od servisnej aplikácie pre technikov až po hostel bez recepcie. Pozrite si projekty appFun pre firmy, prevádzky a domácnosti.',
                     'From an app for field technicians to a hostel without a front desk. Explore the software and hardware we build for businesses and homes.')
        meta = f'''<meta name="robots" content="noindex">
<link rel="canonical" href="{base}/{target}">
<link rel="alternate" hreflang="sk" href="{base}/{path('sk',key)}">
<link rel="alternate" hreflang="en" href="{base}/{path('en',key)}">
<meta property="og:url" content="{base}/{target}">
<meta property="og:image" content="{base}/og-{lang}.png">'''
        logo = f'<a class="brand" href="{home}#top" aria-label="appFun">{MARK}appFun</a>'
        nav = [('work',t('Projekty','Projects')), ('small',t('Experimenty','Experiments')), ('about',t('O nás','About'))]
        if combined:
            nav = [('featured',t('Realizácie','Featured')), ('work',t('Projekty','Projects')), ('about',t('O nás','About'))]
        anchors = ''.join(f'<a href="{home}#{i}">{n}</a>' for i,n in nav)
        swap = 'en' if sk else 'sk'
        other = f'<a href="{link(path(swap,key))}" lang="{swap}" hreflang="{swap}" aria-label="{t("English","Slovensky")}" data-lang>{swap.upper()}</a>'
        current = f'<strong aria-current="true">{lang.upper()}</strong>'
        langs = (current if sk else other)+'<span>/</span>'+(other if sk else current)
        preload = f'''<link rel="preload" href="{link('assets/inter-latin.woff2')}" as="font" type="font/woff2" crossorigin>'''
        extra = f'<link rel="stylesheet" href="{link("hybrid.css")}">' if combined else ''
        prefix = f'''<!doctype html>
<html lang="{lang}" id="top">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#fcfbf8">
{meta}
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{link('favicon.svg')}" type="image/svg+xml">
{preload}
<link rel="stylesheet" href="{link('style.css')}">
{extra}
<script>document.documentElement.classList.add('js')</script>
<script defer src="{link('app.js')}"></script>
</head>
<body class="{'detail' if detail else 'index'}">
<a class="skip" href="#main">{t("Preskočiť na obsah","Skip to content")}</a>
<header><div class="wrap bar">
{logo}
<nav id="links" aria-label="{t('Navigácia','Navigation')}">{anchors}<a class="small-contact" href="#contact">{t('Kontakt','Contact')}</a></nav>
<div class="actions"><div class="langs">{langs}</div>
<a class="button topbutton" href="#contact">{t('Kontakt','Contact')}{icon('go')}</a>
<button id="menu" aria-controls="links" aria-expanded="false">Menu {icon('menu')}{icon('close')}</button></div>
</div></header>
<main id="main" class="wrap">'''
        contact_text = t('Čo môžeme vytvoriť pre vás?', 'What can we build for you?')
        mail = f'mailto:{EMAIL}'
        footer = f'''</main>
<footer id="contact"><div class="wrap">
<div class="contact"><h2>{contact_text}</h2><a href="{mail}">{EMAIL}{icon("go")}</a></div>
<div class="base">{logo}<a class="backtop" href="#top">{t('Späť hore','Back to top')} {icon('up')}</a></div>
</div></footer>
</body></html>'''
        if not detail:
            h1 = t('Aplikácie, weby<br>a elektronika<br><em>na mieru.</em>', '<em>Custom</em> apps,<br>websites and<br>electronics.')
            lead = t('V kaviarni sme prepojili objednávky s pokladňou, v hosteli rezervácie so zámkami a v rodinnom dome solárne panely s nabíjaním auta.',
                     'We connected café orders to the till, hostel bookings to door locks and rooftop solar panels to a home EV charger.')
            options = [('selected',t('Výber','Selected')), *categories.items(), ('all', t('Všetky','All') + f' <sup>{len(items)}</sup>')]
            filters = ''.join(f'<a class="filter" href="#{i}" data-filter="{i}">{name}</a>' for i,name in options)
            cards = ''.join(tile(p) for p in items)
            experiments = ''.join(f'<li><h3>{n}</h3><span>{y}</span><p>{d}</p></li>' for n,y,d in minis)
            about = t('V appFun navrhujeme aplikácie, weby a elektroniku. Keď projekt potrebuje aj vlastné zariadenie, postaráme sa o návrh obvodu, firmvér aj kryt na 3D tlač.',
                      'At appFun we design apps, websites and electronics. When a project calls for a device of its own, we design the circuit, write the firmware and build a 3D-printed enclosure.')
            about2 = t('V App Store máme päť vlastných aplikácií. Pre firmy a domácnosti prepájame softvér s tým, čo už používajú, od pokladne v kaviarni až po solárne panely na streche.',
                       'We have five apps in the App Store. For businesses and homeowners we connect software to equipment they already use, from a café till to rooftop solar panels.')
            opening = hybrid.opening(t,go,img,art,icon,lookup) if combined else f'''
<section class="hero">
<div class="intro">
<h1>{h1}</h1>
<p>{lead}</p>
<a class="button primary" href="#work">{t("Pozrieť projekty","Explore projects")} {icon("down")}</a>
</div>
<a class="feature" href="{go('ghosthost')}">
{art(lookup['ghosthost'],True)}
<span class="flag"><i></i>{t("V prevádzke od roku 2019","In operation since 2019")}</span>
<span class="caption"><span><strong>GhostHost</strong><span>{t("4 000+ rezervácií ročne v hosteli bez recepcie","4,000+ bookings a year without a front desk")}</span></span><span class="round">{icon("go")}</span></span>
</a>
</section>
'''
            body = opening + f'''
<section id="work" aria-labelledby="heading">
<div class="toolbar"><h2 id="heading">{t('Projekty','Projects')}</h2>
<nav class="filters" aria-label="{t('Filtrovať projekty','Filter projects')}">{filters}</nav>{hybrid.view_selector(t) if combined else ''}</div>
{hybrid.headings(t) if combined else ''}
<p class="sr" id="results" role="status"></p>
<ul class="grid" id="cards">{cards}</ul>
<div class="allbutton"><a class="button outline" href="#all">{t("Všetky projekty","All projects")} ({len(items)}) {icon('right')}</a></div>
</section>
<details id="small">
<summary><h2>{t("Menšie projekty a experimenty","Small projects and experiments")} <sup>{len(minis)}</sup></h2><span class="round">{icon('plus')}</span></summary>
<ul class="minis">{experiments}</ul></details>
<section id="about"><h2>{t('O appFun','About appFun')}</h2><div><p>{about}</p><p>{about2}</p></div></section>'''
        else:
            p = project
            links = ''.join(f'<a class="button {"outline" if j else ""}" href="{url}" target="_blank" rel="noopener">{txt}{icon("go")}</a>' for j,(txt,url) in enumerate(p['links']))
            labels = t(('Pre koho','Rok','Stav'), ('Client','Year','Status'))
            meta_items = ''.join(f'<div><dt>{lab}</dt><dd>{val}</dd></div>' for lab,val in zip(labels,(p['owner'],p['year'],p['state'])))
            facts = ''.join(f'<div><strong>{value}</strong><span>{lab}</span></div>' for value,lab in p['facts'])
            notes = ''.join(f'<div><h3>{n}</h3><p>{d}</p></div>' if n else f'<small>{d}</small>' for n,d in p['notes'])
            cover = art(p,True)
            gallery = ''
            if p['images']:
                zoom = t('Zväčšiť ukážku', 'Enlarge preview')
                if p['visual'] != 'chart':
                    cover = f'<a class="zoom cover" aria-label="{zoom} · {alt(p["images"][0],lang,p["name"])}" href="{link("assets/"+p["images"][0]+".webp")}">{cover}<span class="round">{icon("zoom")}</span></a>'
                pictures = ''
                for fn in p['images']:
                    caption = alt(fn,lang,p['name'])
                    pictures += f'<a class="zoom" href="{link("assets/"+fn+".webp")}">{img(fn,caption)}<span class="round">{icon("zoom")}</span></a>'
                if len(p['images']) > 1:
                    gallery = f'<section class="gallery"><h2>{t("Ukážky","Gallery")}</h2><div class="shots">{pictures}</div></section>'
                gallery += f'''<dialog aria-label="{t('Zväčšená ukážka','Full-size preview')}"><button class="round" aria-label="{t('Zavrieť','Close')}">{icon('close')}</button><img alt=""></dialog>'''
            related = lookup[p['related']]
            body = f'''
<a class="back" href="{home}#work" data-back>{icon('left')} {t('Späť na projekty','Back to projects')}</a>
<article class="story">
<div class="overview">
<div class="storyintro"><p class="type">{categories[p['category']]}</p>
<h1>{p['name']}</h1><p class="dek">{p['subtitle']}</p><p class="copy">{p['text']}</p>
{f'<div class="external">{links}</div>' if links else ''}</div>
{cover}</div>
<dl class="meta">{meta_items}</dl>
{f'<div class="metrics">{facts}</div>' if facts else ''}
{f'<div class="notes">{notes}</div>' if notes else ''}
{gallery}
</article>
<a class="related" href="{go(related['key'])}"><span>{t("Súvisiaci projekt","Related project")}</span><strong>{related["name"]} {icon('right')}</strong></a>'''
        result = out/target
        result.parent.mkdir(exist_ok=True,parents=True)
        result.write_text(prefix+body+footer,encoding='utf-8')
    page()
    for item in items:
        page(item)

def alt(name,lang,title):
    names = {
        'map3d':('3D mapa budov a nádvoria hostela','3D view of the hostel and courtyard'),
        'lock':('Kódový zámok na dverách','Keypad door lock'),
        'kiosk':('Ponuka dotykového kiosku','Touchscreen kiosk menu'),
        'cafe':('Interiér kaviarne Schöndorf','Inside Schöndorf Café'),
        'cafe-credit-sk':('Kredit v kaviarni s platobným QR kódom, ukážkové údaje','Café credit with a payment QR code, sample data'),
        'cafe-wallet-sk':('Karta kaviarne v Apple Wallet, ukážkové údaje','Café card in Apple Wallet, sample data'),
        'hw1':('Kryt terminálu na bránu','Gate terminal enclosure'),
        'hw2':('Kryt terminálu na skrinky','Locker terminal enclosure'),
        'hw3':('Kryt čítačky QR kódov','QR reader enclosure'),
        'hw4':('Menší prístupový terminál','Compact access terminal'),
        'clima-01-installations':('Zoznam inštalácií','Installation list'),
        'clima-02-detail':('Servisná história zariadenia','Equipment service history'),
        'clima-03-labels':('Tlač servisných štítkov','Service label printing'),
        'panel-home':('Dotykový panel domu','Home control panel'),
        'panel-pv':('Graf výroby elektriny','Solar generation graph'),
        'panel-spa':('Ovládanie vírivky','Hot tub controls'),
        'ac-home':('Nastavenie teploty','Temperature settings'),
        'ac-auto':('Pravidlá automatizácie','Automation rules'),
        'snet-log':('Udalosti zo zbernice','Bus log'),
        'snet-values':('Diagnostické hodnoty','Diagnostic readings'),
        'dispatcher-watch':('Úlohy na Apple Watch','Tasks on Apple Watch'),
        'web-taxdrive':('Jazdy vo webovej aplikácii','Trip history in the web app')
    }
    return names.get(name.replace('-en','-sk') if name.startswith('cafe-') else name,('Ukážka projektu '+title,title+' preview'))[lang=='en']

if __name__ == '__main__':
    (ROOT/'navrhy/favicon.svg').write_text(MARK, encoding='utf-8')
    for version in ('b', 'c'):
        for lang in ('sk','en'):
            generate(lang, version)
