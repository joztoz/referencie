"""Sections unique to the combined design."""
from html import escape

FEATURED = ['terminals','acmont','home','taxdrive','shiftnest','samsung']

def opening(t, go, img, art, icon, lookup):
    headline = t('Aplikácie, weby<br>a systémy <em>na mieru.</em>',
                 'Custom apps,<br>websites <em>and systems.</em>')
    intro = t('Navrhujeme softvér aj elektroniku. V bratislavskom hosteli si vďaka nim hosť jedným kódom otvorí bránu, izbu aj skrinku.',
              'We build software and electronics. At a hostel in Bratislava, our system lets guests open the gate, room and locker with one code.')
    cases = [
      ('ghosthost', t('Hostel bez recepcie od roku 2019', 'No front desk since 2019')),
      ('climapilot', t('Servis klimatizácií v mobile', 'HVAC service on the go')),
      ('cafe', t('Objednávky s jedným QR kódom', 'Orders with a single QR code'))
    ]
    gallery = ''
    for key, sub in cases:
        project = lookup[key]
        title = project['name']
        if key == 'climapilot':
            scene = f'<span class="art phones climapilot" aria-hidden="true">{img("clima-02-detail",eager=True)}{img("clima-03-labels",eager=True)}</span>'
        else:
            scene = art(project, True)
        gallery += f'''<a href="{go(key)}" class="spot case-{key}">
{scene}
<div class="place"><div><h2>{title}</h2><p>{sub}</p></div><span class="round">{icon("go")}</span></div>
</a>'''
    numbers = [
        (go('ghosthost'), t('4 000+', '4,000+'), t('rezervácií ročne cez GhostHost', 'bookings a year via GhostHost')),
        (go('ghosthost'), '16', t('jazykov pre hostí hostela', 'languages for hostel guests')),
        ('#apps', '5', t('aplikácií v App Store', 'apps in the App Store')),
        (go('probes'), '20', t('teplotných sond v jednom monitore', 'temperature probes on one monitor'))
    ]
    facts = ''.join(f'<li><a href="{dest}"><strong>{val}</strong>{label}</a></li>' for dest,val,label in numbers)
    return f'''
<section class="opening">
<h1>{headline}</h1>
<div><p>{intro}</p>
<a class="primary" data-all href="#all">{t('Všetky projekty','All projects')} ({len(lookup)}) <span>{icon("down")}</span></a></div>
</section>
<section id="featured" aria-label="{t("Vybrané realizácie", "Featured work")}">
<div class="stages">{gallery}</div>
<ul class="figures">{facts}</ul>
</section>'''

def view_selector(t):
    grid = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor"><path d="M2 2h8v8H2zm12 0h8v8h-8zM2 14h8v8H2zm12 0h8v8h-8z"/></svg>'
    rows = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M2 5h20M2 12h20M2 19h20"/></svg>'
    return f'''<div class="views" role="group" aria-label="{t("Zobrazenie projektov","Project view")}">
<button type="button" data-layout="grid" aria-pressed="true" aria-label="{t("Karty","Cards")}" title="{t("Karty","Cards")}">{grid}</button>
<button type="button" data-layout="list" aria-pressed="false" aria-label="{t("Tabuľka","Table")}" title="{t("Tabuľka","Table")}">{rows}</button>
</div>'''

def headings(t):
    names = t(['Projekt','Zadanie','Pre koho','Rok','Stav'], ['Project','Scope','Client','Year','Status'])
    return '<div class="columns" aria-hidden="true">'+''.join(f'<span>{n}</span>' for n in names)+'</div>'

def cell_details(p, t):
    return ''.join(f'<span class="cell {k}"><span class="sr">{label} </span>{escape(p[k])}</span>'
                   for k,label in [('owner',t('Pre koho','Client')),('year',t('Rok','Year')),('state',t('Stav','Status'))])
