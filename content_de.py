import sys as _sys, os as _os
_sys.path.insert(0,_os.path.dirname(_os.path.abspath(__file__)))
from help_shots import shots_html, inline as help_inline, files as shot_files, IMAGES as HELP_IMAGES, article_pictures
from help_topics import help_anchor
from home_page import home as new_home
from pathlib import Path
import html, json
ROOT=Path(__file__).parent; D=ROOT/'dist'; A=D/'assets'; A.mkdir(parents=True,exist_ok=True)
GITHUB='https://github.com/happychriss/OnPath'
icons={
'route':'<circle cx="5" cy="18" r="2"/><circle cx="19" cy="6" r="2"/><path d="M7 18h7a4 4 0 0 0 0-8H9a4 4 0 0 1 0-8h5"/>',
'offline':'<path d="m3 3 18 18M2 8a16 16 0 0 1 3-2m4-1a16 16 0 0 1 13 3M5 12a11 11 0 0 1 4-2m4 0a11 11 0 0 1 6 2m-11 4a6 6 0 0 1 6-1"/><circle cx="12" cy="20" r="1"/>',
'check':'<path d="m5 12 4 4 10-10"/>',
'mountain':'<path d="m2 20 7-14 4 8 3-5 6 11ZM6 12l3 2 2-2"/>',
'bike':'<circle cx="5" cy="17" r="4"/><circle cx="19" cy="17" r="4"/><path d="m5 17 5-9 5 9H5m5-9h7l2 9M8 5h4m4-2h3l2 4"/>',
'shield':'<path d="M12 2 3 6v6c0 6 9 10 9 10s9-4 9-10V6ZM8 12l3 3 5-6"/>',
'pin':'<path d="M19 9c0 6-7 13-7 13S5 15 5 9a7 7 0 0 1 14 0Z"/><circle cx="12" cy="9" r="2"/>',
'file':'<path d="M14 2H5v20h14V7Zm0 0v5h5M8 12h8m-8 4h6"/>',
'arrow':'<path d="M4 12h16m-6-6 6 6-6 6"/>',
'search':'<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/>',
'phone':'<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M10 18h4"/>',
'computer':'<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 22h8m-4-5v5"/>',
'heart':'<path d="M12 21S2 15 2 8a5 5 0 0 1 10-2 5 5 0 0 1 10 2c0 7-10 13-10 13Z"/>'}
icons.update({'group':'<circle cx="9" cy="8" r="3"/><path d="M3 19c0-3.3 2.7-5 6-5s6 1.7 6 5"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14c2.8 0 5 1.4 5 4"/>','clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>','cable':'<path d="M3 4l18 4"/><path d="M12 6v4"/><rect x="6" y="10" width="12" height="9" rx="2"/><path d="M6 14h12"/>','vibrate':'<rect x="8" y="4" width="8" height="16" rx="2"/><path d="M4 9v6M20 9v6"/>','profile':'<path d="M3 18 8 11l4 3 4-7 5 6"/><path d="M3 21h18"/>','steps':'<rect x="3" y="4" width="7" height="6" rx="1.5"/><rect x="3" y="14" width="7" height="6" rx="1.5"/><path d="M14 6h7M14 9h4M14 16h7M14 19h4"/>'})
def icon(k):return '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">'+icons[k]+'</svg>'
brand='<a class="brand" href="/" aria-label="OnPath Startseite"><img src="/assets/brand.svg" alt="" width="44" height="44"><span>OnPath</span></a>'

PAGES={}
def page(path,title,desc,body,active=''):
 PAGES[path]=(title,desc,body,active)
def ph(eyebrow,title,desc,breadcrumb=''):
 return '<section class="page-hero"><div class="wrap">'+('<div class="breadcrumb"><a href="/">Start</a> <span>/</span> '+breadcrumb+'</div>' if breadcrumb else '')+'<p class="eyebrow">'+eyebrow+'</p><h1>'+title+'</h1><p class="lead">'+desc+'</p></div></section>'
def button(url,text,outline=False):return '<a class="button'+(' outline' if outline else '')+'" href="'+url+'">'+text+icon('arrow')+'</a>'
def notice(title,text):return '<aside class="notice"><b>'+title+'</b><p>'+text+'</p></aside>'
def cta():return '<section class="section"><div class="wrap"><div class="cta"><p class="eyebrow">Gemeinsam besser machen</p><h2>Kommst du eine Runde mit?</h2><p>OnPath ist noch jung. Gesucht werden Menschen, die draußen unterwegs sind und sagen, was im Alltag klappt – und was noch nicht.</p><div class="actions">'+button('/ausprobieren/','Testversion kennenlernen')+'</div><span class="fine">Für Android ab Version 8 · Geschlossener Test bei Google Play</span></div></div></section>'
DEMO={'de':dict(top='Eine Tour. Ein neuer Plan.',tag='So funktioniert’s',aria='Schematische Tour mit einem zusätzlichen Stopp',cafe='Pause am Café',start='Start',end='Ziel',ctl='Beispielablauf',b=['1. Planen','2. Ändern','3. Weiter'],t=['Du hast Start und Ziel gewählt. OnPath verbindet die Punkte über Wege.','Du möchtest zum Café? Ergänze den Ort als Stopp. OnPath passt den weiteren Weg an.','Weiter geht’s. Deine bisherige Tour bleibt aufgezeichnet, auch wenn du den Plan änderst.'],fine='Vereinfachte Darstellung, keine bedienbare App-Karte.'),'en':dict(top='One tour. A new plan.',tag='How it works',aria='Schematic tour with an added stop',cafe='Café stop',start='Start',end='Finish',ctl='Example steps',b=['1. Plan','2. Change','3. Go on'],t=['You chose a start and a destination. OnPath connects them along paths.','Fancy a café? Add it as a stop. OnPath adjusts the rest of the way.','On you go. Your recording keeps running, even though the plan changed.'],fine='Simplified illustration, not the app’s map.')}
def route_demo(lang='de'):
    D=DEMO[lang]
    buttons=''.join('<button data-demo="'+str(i)+'" data-text="'+D['t'][i]+'" aria-pressed="'+('true' if i==0 else 'false')+'">'+D['b'][i]+'</button>' for i in range(3))
    return '<div class="demo"><div class="demo-top"><span>'+D['top']+'</span><span class="tag">'+D['tag']+'</span></div><svg class="route-demo" viewBox="0 0 520 330" role="img" aria-label="'+D['aria']+'"><path class="terrain" d="M-40 220C90 80 100 330 280 100S500 40 570 160M-40 250C90 110 100 360 280 130S500 70 570 190M-40 280C90 140 100 390 280 160S500 100 570 220"/><path class="stream" d="M360-20C210 70 430 150 310 220S270 300 330 360"/><path class="way" d="M60 260 120 210 170 230 235 125 320 100 375 160 440 70M120 210 220 255 310 215 375 160"/><path id="old-route" d="M60 260 120 210 170 230 235 125 320 100 440 70"/><path id="demo-route" d="M60 260 120 210 170 230 235 125 320 100 440 70"/><circle class="start-point" cx="60" cy="260" r="9"/><circle class="end-point" cx="440" cy="70" r="9"/><g id="cafe-dot" opacity="0"><circle cx="310" cy="215" r="9"/><rect x="305" y="234" width="120" height="34" rx="5"/><text x="320" y="256">'+D['cafe']+'</text></g><text class="map-label" x="38" y="292">'+D['start']+'</text><text class="map-label" x="425" y="44">'+D['end']+'</text></svg><div class="demo-controls" aria-label="'+D['ctl']+'">'+buttons+'</div><p id="demo-text" aria-live="polite">'+D['t'][0]+'</p><span class="fine">'+D['fine']+'</span></div>'
MORE={'de': {'eye': 'Auf dem Rad und zu Fuß',
        'h': 'Mehr Natur genießen. Weniger aufs Handy schauen.',
        'lead': 'OnPath sagt dir, wann du ankommst, wo du abbiegst und was vor dir liegt – ohne dass du lange suchen '
                'musst.',
        'items': [('route',
                   'Wege passend zu deiner Aktivität.',
                   'Für jede Aktivität rechnet OnPath anders: mit dem Rad über Radwege und ruhige Nebenstraßen, mit '
                   'dem Gravelbike gern auf Schotter, mit dem Mountainbike auf Trails, zu Fuß auf Wegen bis zu deiner '
                   'Schwierigkeit. Hauptstraßen nur, wenn es nicht anders geht.'),
                  ('clock',
                   'Du weißt, wann du ankommst.',
                   'Nach etwa 15 Minuten richtet sich die Ankunftszeit nach deinem Tempo, getrennt für bergauf, flach '
                   'und bergab.'),
                  ('pin',
                   'Hat die Hütte offen?',
                   'Ein Tipp auf den Ort öffnet ihn in Google Maps, mit Öffnungszeiten und Bildern. Zurück in OnPath '
                   'nimmst du ihn als Stopp in die Route.'),
                  ('vibrate',
                   'Das Handy bleibt in der Tasche.',
                   'Wo du falsch abbiegen könntest, vibriert es: einmal für links, zweimal für rechts. Der '
                   'Sperrbildschirm zeigt die nächste Abzweigung und die Ankunftszeit.'),
                  ('profile',
                   'Die Strecke vorher einschätzen.',
                   'Vor dem Start siehst du Steigungen, Untergrund und Hinweise wie „120 m Schieben · 2 steile '
                   'Abschnitte“ oder „Fähre – Fahrzeiten prüfen“.'),
                  ('cable',
                   'Mit Seilbahn oder Bus? Die Tour stimmt trotzdem.',
                   'Fahrten werden erkannt und lassen sich am Ende einfach herausnehmen.')],
        'links': [('/radfahren/', 'Mehr zum Radfahren'), ('/wandern/', 'Mehr zum Wandern')]},
 'en': {'eye': 'On the bike and on foot',
        'h': 'Enjoy more nature. Look at your phone less.',
        'lead': 'OnPath tells you when you will arrive, where to turn and what lies ahead – without searching around '
                'in the app.',
        'items': [('route',
                   'Routing to suit your activity.',
                   'OnPath routes differently for each activity: by bike on cycleways and quiet side roads, by gravel '
                   'bike happily on gravel, by mountain bike on trails, on foot on paths up to your difficulty. Main '
                   'roads only when there is no other way.'),
                  ('clock',
                   'You know when you will arrive.',
                   'After about 15 minutes the arrival time follows your own pace, uphill, flat and downhill '
                   'separately.'),
                  ('pin',
                   'Is the hut open?',
                   'One tap opens the place in Google Maps, with opening hours and photos. Back in OnPath you add it '
                   'to your route as a stop.'),
                  ('vibrate',
                   'Your phone stays in your pocket.',
                   'Where you could take the wrong way it vibrates: once for left, twice for right. The lock screen '
                   'shows the next junction and your arrival time.'),
                  ('profile',
                   'Assess the route before setting off.',
                   'Before you start you see gradients, surfaces and notes like “120 m pushing · 2 steep sections” or '
                   '“Ferry – check times”.'),
                  ('cable',
                   'Cable car or bus? Your tour still adds up.',
                   'Rides are recognised and can simply be left out at the end.')],
        'links': [('/cycling/', 'More about cycling'), ('/hiking/', 'More about hiking')]}}
SHOTS={'de':dict(top='So sieht OnPath aus',tag='App-Bildschirme',ctl='Bildschirm wählen',items=[('plan-wandern','Wandern','Planung einer Wanderung von Vellau zur Leiteralm mit Karte, Zeit und Höhenprofil','Wandern T2: Zeit, Höhenprofil und steile Abschnitte.'),('plan-ebike','E-Bike','Dieselbe Strecke mit dem E-Bike geplant, mit Hinweis auf Schiebestrecke','E-Bike: Untergrund und Schiebestrecken vor dem Start erkennen.'),('ort-google-maps','Ort finden','Menü zum Gasthof Hochmuth mit „Als Ziel“, „Als Stopp“, „Merken“ und „Google Maps“','Gasthof Hochmuth gefunden: als Ziel oder Stopp übernehmen oder bei Google Maps nach den Öffnungszeiten schauen.')]),'en':dict(top='What OnPath looks like',tag='App screens',ctl='Choose a screen',items=[('plan-wandern','Hiking','A hike planned from Vellau to the Leiteralm with map, time and elevation profile','Hike T2: time, elevation profile and steep sections.'),('plan-ebike','E-bike','The same route planned by e-bike, with a note about pushing','E-bike: check surfaces and pushing sections before setting off.'),('ort-google-maps','Find a place','Menu for the Gasthof Hochmuth with “Set as destination”, “Set as stop”, “Add to favorites” and “Google Maps”','Found the Gasthof Hochmuth: add it as a destination or stop, or check the opening hours in Google Maps.')])}
def app_shots(lang='de'):
    S=SHOTS[lang]; first=S['items'][0]
    src=lambda k:'/assets/app/'+k+'-'+lang+'.webp'
    buttons=''.join('<button data-shot="'+src(k)+'" data-alt="'+alt+'" data-text="'+txt+'" aria-pressed="'+('true' if i==0 else 'false')+'">'+label+'</button>' for i,(k,label,alt,txt) in enumerate(S['items']))
    return '<div class="demo shots"><div class="demo-top"><span>'+S['top']+'</span><span class="tag">'+S['tag']+'</span></div><div class="shots-phone"><img id="shot-img" src="'+src(first[0])+'" alt="'+first[2]+'" width="600" height="1333" loading="lazy"></div><div class="demo-controls" aria-label="'+S['ctl']+'">'+buttons+'</div><p id="shot-text" aria-live="polite">'+first[3]+'</p></div>'
FEATURES={'de': {'rows': [('route',
                  'Schöne Wege, passend zu deiner Tour.',
                  'Sorgfältig abgestimmt: OnPath bevorzugt ausgewiesene Rad- und Wanderwege, meidet stark befahrene Straßen beim Radfahren und berücksichtigt deine gewählte Schwierigkeit beim Wandern.',
                  'plan-ebike'),
                 ('pin',
                  'Eine Einkehr, auf die du dich freust.',
                  'Fotos, Bewertungen und Öffnungszeiten in Google Maps ansehen – direkt aus OnPath. Gefällt dir die Einkehr? Plane sie als Stopp ein.',
                  'ort-google-maps')],
        'also': '<b>Außerdem:</b> Vibration an entscheidenden Abzweigungen · Ankunftszeit, die dein Tempo lernt · '
                'Seilbahn und Bus werden erkannt.'},
 'en': {'rows': [('route',
                  'Beautiful paths for your outing.',
                  'Carefully tuned: OnPath favours cycling and hiking paths, avoids busy roads when cycling and takes your hiking difficulty into account.',
                  'plan-ebike'),
                 ('pin',
                  'A stop to look forward to.',
                  'See photos, reviews and opening hours in Google Maps – straight from OnPath. Like the place? Add it as a stop.',
                  'ort-google-maps')],
        'also': '<b>Also:</b> a vibration at decision points · an arrival time that learns your pace · cable cars and '
                'buses recognised.'}}
WAYS={'de': {'eye': 'Am Computer vorbereiten',
        'h': 'Bequem am großen Bildschirm planen. Unterwegs auf dem Handy dabei.',
        'lead': 'Plane deine Tour am Computer und übertrage sie per QR-Code in die Android-App.',
        'cards': [('computer',
                   'Deine Tour vorbereiten',
                   ['Punkte mit der Maus setzen und verschieben.', 'Eine vorhandene GPX-Datei öffnen.']),
                  ('phone',
                   'Auf dem Handy weiter',
                   ['Den QR-Code mit der Handykamera scannen.',
                    'Oder Browser und Handy einmal verbinden: Geplante Touren sind dann auf beiden Geräten.'])],
        'note': 'Ohne Konto und Installation.',
        'open': 'Im Browser planen'},
 'en': {'eye': 'Prepare on your computer',
        'h': 'Plan comfortably on a big screen. Take it along on your phone.',
        'lead': 'Plan your route on the computer and transfer it to the Android app by QR code.',
        'cards': [('computer',
                   'Prepare your route',
                   ['Set and move points with the mouse.', 'Open an existing tour file (GPX).']),
                  ('phone',
                   'Continue on your phone',
                   ['Scan the QR code with your phone camera.',
                    'Or pair browser and phone once: your saved routes are then on both.'])],
        'note': 'No account or installation needed.',
        'open': 'Plan in your browser'}}
WEBSHOT={'de':dict(tabs=[('web-wandern','Planen','Der Planer im Browser: eine Wanderung von Vellau zur Leiteralm mit Zeit, Höhenprofil und Hinweisen','Große Karte, Höhenprofil und Hinweise wie „2 steile Abschnitte“ – wie in der App.'),('web-qr','Teilen','Der Dialog „Teilen“ mit QR-Code','QR-Code scannen und die Tour aufs Handy übernehmen.')],ctl='Planer-Bildschirm wählen'),
'en':dict(tabs=[('web-wandern','Plan','The browser planner: a hike from Vellau to the Leiteralm with time, elevation profile and notes','A big map, elevation profile and notes like “2 steep sections” – as in the app.'),('web-qr','Share','The “Share” dialog with a QR code','Scan the QR code and take your route along.')],ctl='Choose a planner screen')}
def web_shot(lang='de'):
    W=WEBSHOT[lang]; t0=W['tabs'][0]; src=lambda k:'/assets/app/'+k+'-de.webp'
    btns=''.join('<button data-web="'+src(k)+'" data-alt="'+alt+'" data-text="'+txt+'" aria-pressed="'+('true' if i==0 else 'false')+'">'+lab+'</button>' for i,(k,lab,alt,txt) in enumerate(W['tabs']))
    return '<figure class="web-shot"><div class="browser-bar" aria-hidden="true"><i></i><i></i><i></i><span>plan.onpath.earth</span></div><img id="web-img" src="'+src(t0[0])+'" alt="'+t0[2]+'" width="1440" height="900" loading="lazy"><figcaption><div class="web-tabs" role="group" aria-label="'+W['ctl']+'">'+btns+'</div><span id="web-text" aria-live="polite">'+t0[3]+'</span></figcaption></figure>'
def ways_section(lang='de'):
    de=lang=='de'; W=WAYS[lang]; screens=WEBSHOT[lang]['tabs']
    title='Bequem am großen Bildschirm planen.' if de else 'Plan comfortably on a big screen.'
    items=[('Deine Tour vorbereiten.','Setze und verschiebe Punkte mit der Maus oder öffne eine vorhandene GPX-Datei. Mit „3D“ siehst du die Strecke im Gelände.'),('Auf dem Handy weiter.','Scanne den QR-Code mit deiner Handykamera. Oder kopple Browser und Handy einmal – dann sind deine geplanten Touren auf beiden Geräten.')] if de else [('Prepare your route.','Set and move points with the mouse or open an existing GPX route.'),('Continue on your phone.','Scan the QR code with your phone camera. Or pair browser and phone once – your saved routes are then on both.')]
    rows=[]
    for i,((heading,text),(key,_,alt,caption)) in enumerate(zip(items,screens)):
        src='/assets/app/'+key+'-de.webp'
        image=screenshot_button(src,alt,lang,'inline-preview')
        rows.append('<article class="feature-entry'+(' feature-primary' if i==0 else '')+'"><button class="feature-row" data-shot="'+src+'" data-alt="'+html.escape(alt,quote=True)+'" data-text="'+html.escape(caption,quote=True)+'" aria-pressed="'+('true' if i==0 else 'false')+'"><span><b>'+heading+'</b>'+text+'</span></button><figure class="inline-shot planner-inline">'+image+'</figure></article>')
    visual='<figure class="group-preview planner-preview">'+screenshot_button('/assets/app/'+screens[0][0]+'-de.webp',screens[0][2],lang,'preview-enlarge',True)+'<figcaption data-preview-text aria-live="polite">'+('Punkte setzen und die Strecke prüfen.' if de else 'Set points and review your route.')+'</figcaption></figure>'
    actions='<div class="ways-cta">'+button('https://plan.onpath.earth/',W['open'])+'<span class="ways-note">'+W['note']+'</span>'+home_help(lang,'browser',0)+'</div>'
    return '<section class="benefit-band" id="'+('planen' if de else 'plan')+'"><div class="wrap benefit-group benefit-browser" aria-labelledby="browser-heading"><h2 id="browser-heading">'+title+'</h2>'+visual+'<div class="feature-rows">'+''.join(rows)+actions+'</div></div></section>'
EXTRA={'de': [('clock',
         'Wissen, wann du ankommst.',
         'OnPath passt deine Ankunftszeit an dein Tempo an – bergauf, eben und bergab. So kannst du deine nächste Pause besser einschätzen.'),
        ('vibrate',
         'Das Handy bleibt öfter in der Tasche.',
         'OnPath sagt dir die Richtung und beschreibt den nächsten Weg. Sprache und Vibrationen wählst du selbst – auch offline.'),
        ('cable',
         'Deine Leistung zählt.',
         'OnPath erkennt Abschnitte mit Seilbahn oder Bus. Du entscheidest, ob Strecke und Zeit mitzählen.')],
 'en': [('clock',
         'Know when you will arrive.',
         'OnPath adjusts your arrival time to your pace – uphill, on the flat and downhill. That makes it easier to plan your next break.'),
        ('vibrate',
         'Keep your phone in your pocket more often.',
         'Get directions at every turn by voice or by vibration – your choice, even offline.'),
        ('cable',
         'Your own effort counts.',
         'OnPath recognises cable car and bus sections. You decide whether their distance and time count.')]}
SMALL={'de': {'eye': 'Im Alltag durchdacht',
        'h': 'Damit du deine Tour entspannt genießen kannst.',
        'cols': [('Unterwegs',
                  [('Tour beenden. Speichern. Fertig.',
                    'Speichern und das Handy wegstecken. Ohne weitere Nachfragen zu Fotos, Teilen oder Bewertungen. <a href="/hilfe/navigation/#tour-beenden">Tour speichern →</a>')]),
                 ('Beim Planen',
                  [('Wanderwege, die zu dir passen.',
                    'Wähle deine Schwierigkeit nach der SAC-Wanderskala des Schweizer Alpen-Clubs. OnPath berücksichtigt sie und zeigt anspruchsvollere Abschnitte an. <a href="/hilfe/route-planen/#schwierigkeit">SAC-Stufen erklärt →</a>'),
                   ('Schneller eine schöne Tour planen.',
                    'Kleine Runde oder Fernweg? Hervorgehobene Rad- und Wanderrouten und erkennbare Wegarten helfen dir, eine passende Tour zu finden. <a href="/hilfe/route-planen/#kartenfarben">Kartenfarben und Routen →</a>'),
                   ('Dein Ziel finden – auch ohne Netz.',
                    'Kein Netz, kein Zugriff auf Google Maps? Adressen, Hütten und Gipfel findest du in der eigenen Datenbank, die OnPath automatisch mit den Karten herunterlädt. <a href="/hilfe/orte/#offline-suche">Offline suchen →</a>')])],
        'link': ('/hilfe/', 'Alles Deine erste Tour: die Anleitung')},
 'en': {'eye': 'Thoughtful in everyday use',
        'h': 'Enjoy your outing with peace of mind.',
        'cols': [('On the way',
                  [('End your outing. Save. Done.',
                    'Save and put your phone away. No extra questions about photos, sharing or ratings. <a href="/help/navigation/#finish">Save your outing →</a>')]),
                 ('When planning',
                  [('Hiking paths that suit you.',
                    'Choose your difficulty using the Swiss Alpine Club’s SAC hiking scale. OnPath takes it into account and highlights more demanding sections. <a href="/help/planning/#difficulty">SAC levels explained →</a>'),
                   ('Plan a beautiful outing more quickly.',
                    'Local loop or long-distance trail? Highlighted cycling and hiking routes and clear path types help you find a suitable outing. <a href="/help/planning/#map-colours">Map colours and routes →</a>'),
                   ('Find your destination – even without reception.',
                    'No signal, no access to Google Maps? Find addresses, huts and peaks in OnPath’s own database, downloaded automatically with your maps. <a href="/help/places/#offline-search">Offline search →</a>')])],
        'link': ('/help/', 'Everything step by step in the help')}}
OPEN={'de': {'eye': 'Unabhängig und offen',
        'h': 'Deine Touren gehören dir.',
        'pts': [('',
                 'Deine Touren bleiben auf deinem Handy und zusätzlich als frei zugängliche GPX-Dateien erhalten. Gib sie weiter, nutze sie in anderen Apps oder exportiere alle abgeschlossenen Touren als ZIP. <a href="/hilfe/gpx/#eigene-dateien">Tourdateien sichern und exportieren →</a>'),
                ('Offen für die Zukunft.',
                 'Der Quellcode ist öffentlich. Planen, navigieren und aufzeichnen bleiben kostenlos. Beiträge unterstützen Betrieb, Weiterentwicklung und gemeinnützige Zwecke.')],
        'founder': 'Ich wandere und fahre selbst gern Rad. Deshalb entwickle ich OnPath: einfach, verlässlich und offen – mit Unterstützung von KI.',
        'role': 'Wanderer, Radfahrer und Entwickler',
        'idea': ('/idee/', 'Über OnPath'),
        'funding': ('/ausblick/#abschnitt-5', 'Mehr zur Finanzierung'),
        'founder_title': 'Aus Freude am Draußensein entwickelt.'},
 'en': {'eye': 'Independent and open',
        'h': 'Your tours belong to you.',
        'pts': [('',
                 'Your tours stay on your phone and are also kept as accessible GPX files. Share them, use them in other apps or export all completed outings as a ZIP file. <a href="/help/gpx/#your-files">Back up and export tour files →</a>'),
                ('Open for the future.',
                 'The source code is public. Planning, navigation and recording stay free. Contributions support running costs, development and charitable causes.')],
        'founder': 'I love hiking and cycling. That’s why I’m building OnPath: simple, reliable and open – with the help of AI.',
        'role': 'Hiker, cyclist and developer',
        'idea': ('/about/', 'About OnPath'),
        'funding': ('/whats-next/#section-5', 'More on funding'),
        'founder_title': 'Built from a love of the outdoors.'}}
def open_section(lang='de'):
    O=OPEN[lang]
    points=''.join('<p>'+('<b>'+title+'</b>' if title else '')+text+'</p>' for title,text in O['pts'])
    author='<div class="story-author"><img src="/assets/christian.webp" alt="" width="400" height="400"><span><b>Christian Neuhaus</b>'+O['role']+'</span></div>'
    funding='<a class="text-link" href="'+O['funding'][0]+'">'+O['funding'][1]+' →</a>'
    idea='<a class="text-link" href="'+O['idea'][0]+'">'+O['idea'][1]+' →</a>'
    ownership='<section class="section soft ownership-section"><div class="wrap"><div class="section-heading"><p class="eyebrow">'+O['eye']+'</p><h2>'+O['h']+'</h2></div><div class="points trust-points">'+points+'</div>'+funding+'</div></section>'
    founder='<section class="section founder-section"><div class="wrap"><div class="founder-note"><h2>'+O['founder_title']+'</h2>'+author+'<p>'+O['founder']+'</p>'+idea+'</div></div></section>'
    return ownership+founder
FIRST_STEPS={'de': {'eye': 'So einfach geht’s',
        'h': 'Schnell geplant. Draußen flexibel.',
        'lead': 'So beginnt deine erste Tour mit OnPath.',
        'items': [('halten',
                   'Deine Route in wenigen Schritten.',
                   'Drücke etwas länger auf dein Ziel – das verhindert versehentliches Auswählen. OnPath plant den Weg '
                   'von deinem Standort dorthin, passend zum Wandern oder Radfahren.',
                   'OnPath beim Öffnen: die Karte, ein Punkt gedrückt gehalten'),
                  ('plan',
                   'Vor dem Start wissen, ob die Tour zu dir passt.',
                   'Du siehst, wie lange du unterwegs bist und wie viele Höhenmeter dich erwarten. Streckenhinweise '
                   'machen dich auf Besonderheiten wie steile Abschnitte, Schiebestrecken oder Fähren aufmerksam. '
                   'Passt alles, tippst du auf „Los geht’s“.',
                   'Die geplante Route mit Zeit, Höhenprofil und dem grünen Knopf „Los geht’s“'),
                  ('navi',
                   'Bleib spontan – auch ohne Empfang.',
                   'Ändere deine Route und zieh direkt weiter. OnPath lädt die Karten beim Planen automatisch herunter und berechnet den neuen Weg auf deinem Handy.',
                   'Navigation: nächste Abzweigung und Ankunft')],
        'prep': '',
        'help': ('/hilfe/offline/', 'Karten vorbereiten'),
        'more': ('/hilfe/erste-schritte/', 'Deine erste Tour: die Anleitung')},
 'en': {'eye': 'It’s that simple',
        'h': 'Quick to plan. Free to explore.',
        'lead': 'This is how your first outing with OnPath begins.',
        'items': [('halten',
                   'Your route in a few simple steps.',
                   'Press a little longer on your destination to avoid selecting it by accident. OnPath plans the way '
                   'from your location, suited to hiking or cycling.',
                   'OnPath when it opens: the map, a point held down'),
                  ('plan',
                   'Know whether the route suits you before you start.',
                   'See how long you will be out and how much climbing to expect. Route hints point out features such '
                   'as steep sections, pushing sections or ferries. Happy with the plan? Tap “Let’s go”.',
                   'The planned route with time, elevation profile and the green “Let’s go” button'),
                  ('navi',
                   'Stay spontaneous – even without reception.',
                   'Change your route. OnPath downloads maps automatically while you plan and calculates the new way on your phone.',
                   'Navigation: next turn and arrival')],
        'prep': '',
        'help': ('/help/offline/', 'Prepare your maps'),
        'more': ('/help/getting-started/', 'Step by step in the help')}}
HOME_HELP = {
 'de': {
  'steps': [('/hilfe/route-planen/#punkte', 'Punkte setzen'), ('/hilfe/route-planen/#streckenhinweise', 'Streckenhinweise'), ('/hilfe/unterwegs-aendern/#aendern', 'Unterwegs umplanen')],
  'features': [('/hilfe/route-planen/#aktivitaet', 'Aktivität wählen'), ('/hilfe/orte/#einkehr', 'Einkehr einplanen')],
  'extras': [('/hilfe/navigation/#ankunft', 'Ankunftszeit'), ('/hilfe/navigation/#abbiegen', 'Sprache und Vibration'), ('/hilfe/navigation/#fahrten', 'Fahrten prüfen')],
  'browser': [('/hilfe/route-planen/#browser', 'Tour aufs Handy übertragen')]
 },
 'en': {
  'steps': [('/help/planning/#points', 'Set points'), ('/help/planning/#route-hints', 'Route hints'), ('/help/change-route/#edit', 'Change your route')],
  'features': [('/help/planning/#activity', 'Choose an activity'), ('/help/places/#stop', 'Plan a stop')],
  'extras': [('/help/navigation/#arrival', 'Arrival time'), ('/help/navigation/#turns', 'Speech and vibration'), ('/help/navigation/#rides', 'Review rides')],
  'browser': [('/help/planning/#browser', 'Transfer to your phone')]
 }
}
def home_help(lang, group, index):
    url, label = HOME_HELP[lang][group][index]
    return '<a class="context-help" href="'+url+'">'+label+' →</a>'

STEP_COPY={
 'de':[('Ziel wählen.','Drücke etwas länger auf dein Ziel auf der Karte – deine Route entsteht.'),('Tour prüfen.','Sieh dir Dauer, Höhenmeter und Streckenhinweise an.'),('Losgehen. Flexibel bleiben.','Starte die Navigation und passe deinen Weg unterwegs bei Bedarf an.')],
 'en':[('Choose a destination.','Press a little longer on your destination on the map to create your route.'),('Check your route.','Review time, climbing and route hints.'),('Set off. Stay flexible.','Tap “Let’s go” and adjust your way along the journey when needed.')]
}
def first_steps(lang='de'):
    F=dict(FIRST_STEPS[lang]); F['items']=[(k,t,x,alt) for (k,_,_,alt),(t,x) in zip(F['items'],STEP_COPY[lang])]; anchor='entdecken' if lang=='de' else 'discover'
    cards=[]
    for i,(key,title,text,alt) in enumerate(F['items']):
        src='/assets/help/'+shot_files(key)[0 if lang=='de' else 1]
        label=('Screenshot zu Schritt '+str(i+1)+' vergrößern') if lang=='de' else ('Enlarge screenshot for step '+str(i+1))
        preview='<button type="button" class="step-preview step-preview-'+key+'" data-lightbox aria-haspopup="dialog" aria-label="'+label+'"><img class="step-thumb" src="'+src+'" alt="'+html.escape(alt,quote=True)+'" width="540" height="1200" loading="lazy"><span class="zoom-mark" aria-hidden="true">'+icon('search')+'</span></button>'
        cards.append('<article class="feature know"><div class="step-heading"><span class="step-number" aria-label="'+('Schritt ' if lang=='de' else 'Step ')+str(i+1)+'">'+str(i+1)+'</span><h3>'+title+'</h3></div><p>'+text+'</p>'+preview+home_help(lang,'steps',i)+'</article>')
    cards=''.join(cards)
    return '<section class="section steps-section" id="'+anchor+'"><div class="wrap"><div class="section-heading"><p class="eyebrow">'+F['eye']+'</p><h2>'+F['h']+'</h2></div><div class="feature-grid">'+cards+'</div><a class="text-link steps-help" href="'+F['more'][0]+'">'+F['more'][1]+' →</a></div></section>'
def home_cta(lang='de'):
    if lang=='de':
        eye='OnPath ausprobieren';title='Bereit für deine nächste Tour?'
        text='Plane eine kleine Wanderung oder Radtour und lerne OnPath unterwegs kennen. Deine Rückmeldung hilft mir, die App weiterzuentwickeln.'
        action=('/ausprobieren/','Android-App testen');help=('/hilfe/','Hilfe für die erste Tour')
        fine='Frühe Testversion · Android ab Version 8 · Geschlossener Test bei Google Play'
    else:
        eye='Try OnPath';title='Ready for your next outing?'
        text='Plan a short walk or ride and get to know OnPath along the way. Your feedback helps me improve the app.'
        action=('/try/','Test the Android app');help=('/help/','Help for your first outing')
        fine='Early test version · Android 8 or newer · Closed test on Google Play'
    return '<section class="section soft"><div class="wrap cta"><p class="eyebrow">'+eye+'</p><h2>'+title+'</h2><p>'+text+'</p><div class="actions">'+button(action[0],action[1])+'</div><span class="fine">'+fine+'</span><a class="text-link" href="'+help[0]+'">'+help[1]+' →</a></div></section>'
DETAIL_HIGHLIGHTS={'de': {'summary': 'Mehr durchdachte Details',
        'items': [('file',
                   'Deine Tour bleibt erhalten.',
                   'Automatisch gesichert: Auch nach einer Unterbrechung oder leerem Akku kannst du deine Tour fortsetzen. <a href="/hilfe/probleme/#tour-fortsetzen">Tour fortsetzen →</a>'),
                  ('pin',
                   'Zum Treffpunkt auf passenden Wegen.',
                   'Teile einen Ort aus Google Maps oder den Standort von Freunden mit OnPath. Die App führt dich hin. <a href="/hilfe/orte/#geteilte-treffpunkte">Geteilte Orte →</a>')]},
 'en': {'summary': 'More thoughtful details',
        'items': [('file',
                   'Your outing is kept.',
                   'Saved automatically: continue your outing even after an interruption or an empty battery. <a href="/help/troubleshooting/#resume">Resume your outing →</a>'),
                  ('pin',
                   'Reach your meeting point on suitable paths.',
                   'Share a place from Google Maps or a friend’s location with OnPath. The app guides you there. <a href="/help/places/#shared-meeting-points">Shared places →</a>')]}}
EXTRA_SHOT={'de':{'ankunft':('Navigation beim Wandern: 110 m Links, 1:40 h und 3,2 km bis zur Leiteralm, Ankunft 13:55','Abzweigung und Ankunft auf einen Blick.'),'ruheanzeige':('Ruheanzeige am Rad: schwarzer Bildschirm mit Pfeil, 2,3 km Links, 25 min und Ankunft 12:55','Am Lenker nur Pfeil, Entfernung und Ankunft. Die Karte kommt kurz vor der Abzweigung.'),'fahrt':('Tour beenden: OnPath hat eine Liftfahrt erkannt und fragt, was zählen soll','Mit dem Sessellift nach Vellau: OnPath erkennt die Fahrt und fragt, was zählen soll.')},
'en':{'ankunft':('Navigating on a hike: 60 m sharp right, 1:35 h and 3.1 km to the Leiteralm, arrival 13:50','Your next turn and arrival at a glance.'),'ruheanzeige':('Rest view on the bike: black screen with arrow, 600 m slight right, 35 min and arrival 11:05','On the handlebar only arrow, distance and arrival. The map returns shortly before the turn.'),'fahrt':('Ending a tour: OnPath recognised a chairlift ride and asks what should count','By chairlift to Vellau: OnPath recognises the ride and asks what should count.')}}
def screenshot_button(src,alt,lang,css='preview-enlarge',dynamic=False):
    label='Screenshot vergrößern' if lang=='de' else 'Enlarge screenshot'
    return '<button type="button" class="'+css+'" data-lightbox aria-haspopup="dialog" aria-label="'+label+'"><img '+('data-preview-img ' if dynamic else '')+'src="'+src+'" alt="'+html.escape(alt,quote=True)+'" loading="lazy"><span class="zoom-mark" aria-hidden="true">'+icon('search')+'</span></button>'
def more_section(lang='de'):
    de=lang=='de'
    screens={k:(alt,txt) for k,_,alt,txt in SHOTS[lang]['items']}
    def app(ic,title,text,key,help_link=''):
        alt,caption=screens.get(key,EXTRA_SHOT[lang].get(key,(title,title)))
        return (ic,title,text,'/assets/app/'+key+'-'+lang+'.webp',alt,caption,help_link)
    def help_item(item,key):
        ic,title,text=item
        caption=HELP_IMAGES[key][2 if de else 3]
        return (ic,title,text,'/assets/help/'+shot_files(key)[0 if de else 1],caption,caption,'')
    routes=FEATURES[lang]['rows'][0]
    inn=FEATURES[lang]['rows'][1]
    sac,colours,offline=SMALL[lang]['cols'][1][1]
    finish=SMALL[lang]['cols'][0][1][0]
    recovery,shared=DETAIL_HIGHLIGHTS[lang]['items']
    change=FIRST_STEPS[lang]['items'][2]
    sac_help='<a class="context-help" '+sac[1].partition(' <a ')[2]
    map_help='<a class="context-help" '+colours[1].partition(' <a ')[2]
    route_title='Routing passend zu deiner Aktivität.' if de else 'Routing to suit your activity.'
    route_text=('<span class="feature-detail">Sorgfältig abgestimmt: OnPath bevorzugt ausgewiesene Rad- und Wanderwege und meidet beim Radfahren stark befahrene Straßen.</span><span class="feature-detail"><strong>Beim Wandern:</strong> Wähle deine Schwierigkeit nach der SAC-Wanderskala des Schweizer Alpen-Clubs. OnPath berücksichtigt sie und zeigt anspruchsvollere Abschnitte an.</span>' if de else '<span class="feature-detail">Carefully tuned: OnPath favours designated cycling and hiking paths and avoids busy roads when cycling.</span><span class="feature-detail"><strong>When hiking:</strong> Choose your difficulty using the Swiss Alpine Club’s SAC hiking scale. OnPath takes it into account and highlights more demanding sections.</span>')
    discover_title='Tourenplanung: schöne Strecken und Einkehr.' if de else 'Route planning: scenic paths and inviting stops.'
    discover_text=('<span class="feature-detail"><strong>Für die Strecke:</strong> Erkennbare Wegarten und hervorgehobene Rad- und Wanderrouten helfen dir bei der Auswahl – von der kleinen Runde bis zum Fernweg.</span><span class="feature-detail"><strong>Für die Pause:</strong> Sieh dir Fotos, Bewertungen und Öffnungszeiten in Google Maps an, direkt aus OnPath. Deine Einkehr planst du als Stopp ein.</span>' if de else '<span class="feature-detail"><strong>For your route:</strong> Clear path types and highlighted cycling and hiking routes help you choose – from a local loop to a long-distance trail.</span><span class="feature-detail"><strong>For your break:</strong> Check photos, reviews and opening hours in Google Maps, straight from OnPath. Add your chosen place as a stop.</span>')
    groups=[
      ('Schöne Wege finden' if de else 'Find beautiful paths',[
        app('route',route_title,route_text,routes[3],'<div class="feature-help-links">'+home_help(lang,'features',0)+sac_help+'</div>'),
        app('pin',discover_title,discover_text,inn[3],'<div class="feature-help-links">'+map_help+home_help(lang,'features',1)+'</div>')]),
      ('Entspannt unterwegs' if de else 'Enjoy the journey',[
        app(*EXTRA[lang][1],'ankunft',home_help(lang,'extras',1)),
        app(*EXTRA[lang][0],'ankunft',home_help(lang,'extras',0)),
        help_item(recovery,'neustart'),
        help_item(('check',*finish),'beenden')]),
      ('Flexibel bleiben' if de else 'Stay flexible',[
        help_item(('route',change[1],change[2]+(' <a href="/hilfe/unterwegs-aendern/#aendern">Unterwegs umplanen →</a>' if de else ' <a href="/help/change-route/#edit">Change your route →</a>')),'neue-route'),
        help_item(shared,'g-uebernommen'),
        help_item(('search',*offline),'suche'),
        app(*EXTRA[lang][2],'fahrt',home_help(lang,'extras',2))])]
    sections=[]
    for gi,(title,entries) in enumerate(groups):
        preview_index=0
        first=entries[preview_index]
        visual='<figure class="group-preview">'+screenshot_button(first[3],first[4],lang,dynamic=True)+'<figcaption data-preview-text aria-live="polite">'+first[5]+'</figcaption></figure>'
        rows=[]
        for i,(ic,t,text,src,alt,caption,help_link) in enumerate(entries):
            text,sep,embedded=text.partition(' <a ')
            if sep: help_link='<a class="context-help" '+embedded
            selected='true' if i==preview_index else 'false'
            subview=''
            if gi==1 and i==0:
                dark_src='/assets/app/ruheanzeige-'+lang+'.webp'
                dark_alt,dark_caption=EXTRA_SHOT[lang]['ruheanzeige']
                dark_label='Fürs Rad: dunkle Lenkeransicht' if de else 'For cycling: a dark handlebar view'
                subview='<div class="feature-subview"><button type="button" class="feature-suboption" data-shot="'+dark_src+'" data-alt="'+html.escape(dark_alt,quote=True)+'" data-text="'+html.escape(dark_caption,quote=True)+'" aria-pressed="false">'+dark_label+'</button><figure class="inline-shot">'+screenshot_button(dark_src,dark_alt,lang,'inline-preview')+'</figure></div>'
            rows.append('<article class="feature-entry'+(' feature-primary' if i==0 else '')+'"><button class="feature-row" data-shot="'+src+'" data-alt="'+html.escape(alt,quote=True)+'" data-text="'+html.escape(caption,quote=True)+'" aria-pressed="'+selected+'">'+icon(ic)+'<span><b>'+t+'</b>'+text+'</span></button><figure class="inline-shot">'+screenshot_button(src,alt,lang,'inline-preview')+'</figure>'+help_link+subview+'</article>')
        hint='<p class="benefits-hint">'+('Wähle einen Vorteil, um das passende Bild zu sehen.' if de else 'Choose a benefit to see its screen.')+'</p>' if gi==0 else ''
        links=''.join('<a class="text-link" href="'+u+'">'+label+' →</a>' for u,label in MORE[lang]['links']) if gi==0 else ''
        sections.append('<section class="benefit-band'+(' soft' if gi%2==0 else '')+'"><div class="wrap benefit-group'+(' feature-pair' if gi==0 else '')+'" aria-labelledby="benefit-group-'+str(gi)+'"><h2 id="benefit-group-'+str(gi)+'">'+title+'</h2>'+visual+'<div class="feature-rows">'+''.join(rows)+'</div>'+('<div class="benefit-footer">'+hint+links+'</div>' if hint or links else '')+'</div></section>')
    return '<div class="benefits-section" id="'+('so-gehts' if de else 'how')+'">'+''.join(sections)+ways_section(lang)+'</div>'

def home_hero(lang='de'):
    if lang == 'de':
        eye='Für Wandern und Radfahren'; title='Deine Tour.<br><span>Einfach.</span>'
        lead='Plane schnell deinen Weg, lass dich führen und bleib unterwegs spontan – auch ohne Empfang.'
        together='Am Computer planen. Mit dem Handy losziehen.'
        app=('/ausprobieren/','Android-App testen'); browser='Im Browser planen'
        value='Planen, navigieren und aufzeichnen bleiben kostenlos.'
        note='Ohne Konto · Ohne Werbung<br>Android · Frühe Testversion im geschlossenen Test bei Google Play'
        photo='Ein Weg unter gelbem Herbstlaub bei Vellau'; web='OnPath im Browser: eine Wanderung von Vellau zur Leiteralm'
        phone='Dieselbe Wanderung in der Android-App'; caption='Am Computer planen. Auf dem Handy dabei.'
    else:
        eye='For hiking and cycling'; title='Your route.<br><span>Made simple.</span>'
        lead='Plan your way quickly, follow directions and stay spontaneous along the way – even without reception.'
        together='Plan on your computer. Head out with your phone.'
        app=('/try/','Test the Android app'); browser='Plan in your browser'
        value='Planning, navigation and recording stay free.'
        note='No account · No ads<br>Android · Early test version in a closed test on Google Play'
        photo='A path under yellow autumn leaves near Vellau'; web='OnPath in the browser: a hike from Vellau to the Leiteralm (German screen)'
        phone='The same hike in the Android app'; caption='Plan on your computer. Take it along on your phone.'
    visual='<figure class="hero-product with-landscape"><img class="product-landscape" src="/assets/vellau-path.webp" alt="'+photo+'" width="1400" height="1054" fetchpriority="high"><img class="product-phone" src="/assets/app/plan-wandern-'+lang+'.webp" alt="'+phone+'" width="600" height="1333" fetchpriority="high"><figcaption>Vellau '+('bei Algund, Südtirol' if lang=='de' else 'near Algund, South Tyrol')+'</figcaption></figure>'
    return '<section class="hero soft"><div class="wrap hero-grid"><div class="hero-copy"><p class="eyebrow">'+eye+'</p><h1>'+title+'</h1><p class="lead">'+lead+'</p><p class="hero-together">'+together+'</p><div class="actions">'+button(*app)+button('https://plan.onpath.earth/',browser,True)+'</div><p class="hero-value">'+value+'</p><p class="hero-note">'+note+'</p></div>'+visual+'</div></section>'

body=new_home('de')
page('/','Deine Tour. Einfach.','OnPath für Android: Wander- und Radtouren planen, unterwegs ändern und offline navigieren. Ohne Konto und Werbung.',body)

HELP = [('erste-schritte',
  'Deine erste Tour',
  'Installieren, Gebiet laden und eine kleine Runde planen.',
  'Start Installation Android Berechtigung Standort',
  [('OnPath installieren',
    '<p>OnPath läuft auf Android ab Version 8. Eine iPhone-Version gibt es derzeit nicht.</p><p>OnPath ist im geschlossenen '
    'Test bei Google Play. Du trittst der Testgruppe bei, bestätigst deine Teilnahme und installierst OnPath dann aus Google Play. Die '
    'zwei Schritte stehen unter <a href="/ausprobieren/">OnPath für Android testen</a>.</p>'),
   ('Zu Hause vorbereiten',
    '<ol><li>Öffne OnPath mit Internetverbindung, möglichst im WLAN.</li><li>Beim ersten Start begrüßt dich OnPath und richtet dann mit dir das Handy ein, zuerst den Standort. '
    'Dein genauer Standort und deine Touren bleiben auf deinem Handy; du entscheidest, was du teilst. Erlaube den Standort für Navigation und Aufzeichnung. Die Karte deiner Gegend '
    'lädt danach von selbst.</li><li>Plane deine Strecke. OnPath lädt die nötigen Karten und die Orts- und '
    'Adressdatenbank automatisch herunter.</li><li>Lass den Download vollständig abschließen. Prüfe unter '
    'Einstellungen → Offline-Karten, ob die Gebiete bereit sind.</li></ol><p>Beim ersten Laden kann ein neues Gebiet '
    'einige Minuten brauchen. <a href="/hilfe/offline/#vorbereiten">Die Offline-Vorbereitung im Detail →</a></p>'),
   ('Die erste Runde planen',
    '<p>Unten auf der Karte liegt die Suchkarte. Wähle dort deine Aktivität, zum Beispiel „Wandern · T2“. Dann tippe auf „Wohin soll’s gehen?“ und suche dein Ziel, oder halte es auf der '
    'Karte gedrückt und wähle „Als Ziel“. OnPath plant von deinem Standort aus. Das längere Drücken verhindert '
    'versehentliche Änderungen durch kurzes Antippen.</p><p>Möchtest du woanders starten, halte zuerst den Startpunkt '
    'gedrückt und wähle „Als Start“. Ergänze dann Ziel und Stopps. Prüfe Länge, Höhenmeter und '
    'Streckenhinweise; beginne mit einer kurzen, bekannten Strecke.</p>'),
   ('Los geht’s',
    '<p>Tippe auf „Los geht’s“. OnPath führt dich los und zeichnet deine Tour auf. Einen noch nicht gespeicherten Plan '
    'legt es dabei unter „Meine Touren“ → „Geplant“ ab; eine gespeicherte Tour bleibt so, wie du sie gespeichert hast.</p><p>Unterwegs ist die Leiste unten gegen Tippen in der Tasche gesperrt: Halte „Anhalten“ '
    'oder „Planen“ eine halbe Sekunde gedrückt, bis sich der Knopf füllt. Danach bleibt die Leiste 20 Sekunden offen. '
    'Wie lange du halten musst, stellst du unter Einstellungen → Navigation ein.</p>')]),
 ('offline',
  'Ohne Netz unterwegs',
  'Karten vorbereiten und auch im Funkloch umplanen.',
  'Karten Internet WLAN Funkloch Download Flugmodus',
  [('Was offline funktioniert',
    '<p>OnPath lädt beim Planen automatisch Karten für deine Strecke und deren Umgebung herunter – einschließlich '
    'Orts- und Adressdatenbank. In vollständig geladenen Gebieten kannst du Adressen und Orte suchen, Routen planen, '
    'navigieren und unterwegs neu berechnen. Die Suche und Routenberechnung laufen direkt auf deinem '
    'Handy.</p><p>Zusätzliche Online-Suchergebnisse ergänzen die lokale Suche, sie sind keine Voraussetzung dafür. Ein '
    'Link zu Google Maps öffnet einen separaten Dienst; dessen Offline-Funktionen und gespeicherte Gebiete sind '
    'unabhängig von OnPath.</p>'),
   ('Vor der Tour laden',
    '<ol><li>Plane deine Strecke mit Internet, am besten zu Hause im WLAN.</li><li>Lass den automatischen Download '
    'vollständig abschließen. Berücksichtige auch größere Abstecher und den Rückweg.</li><li>Prüfe unter Einstellungen '
    '→ Offline-Karten den Download-Stand.</li><li>Schalte zum Ausprobieren WLAN und mobile Daten aus, lass den '
    'Standort eingeschaltet und teste Suche sowie eine kleine Routenänderung.</li></ol><p>Bereits geladene Gebiete '
    'bleiben auf dem Handy. Führt ein Abstecher darüber hinaus, brauchst du zum Nachladen wieder Internet. Auch der '
    'erste Download muss abgeschlossen sein, bevor du ohne Netz startest.</p>'
    '<p>Im WLAN bleiben deine Karten von selbst aktuell: Einmal am Tag holt OnPath neuere Karten deiner Gebiete. '
    'Abschalten kannst du das unter Einstellungen → Offline-Karten.</p>'
    '<p>Dauert das Laden einer Karte länger, tippe auf „OK“ und plane weiter. Der Download läuft dabei. Oben rechts '
    'steht, was gerade lädt und wie viel, etwa „Route lädt · 8 von 23 MB“, danach „Umgebung lädt“. Ein Tipp darauf zeigt '
    'das Fenster wieder. Ist alles da, steht dort „Offline verfügbar“. Ab etwa 300 MB fragt OnPath einmal, bevor es lädt.</p>'
    '<p>Vor dem Losgehen prüft OnPath, ob die Karten der Route und ihrer Umgebung da sind – 10 km zu Fuß, 20 km mit '
    'dem Rad. Fehlt etwas, steht dort „Karten noch nicht vollständig“, mit Balken, Größe und Restzeit, solange sie laden. '
    'Du hast die Wahl:</p><ul><li><b>„Mit Kartenlücken los“:</b> Du startest sofort. Fehlende Karten laden unterwegs weiter, '
    'solange du Netz hast, und erscheinen von selbst.</li><li><b>„Auf Karten warten“:</b> Du bleibst im Plan. OnPath meldet '
    '„Karten vollständig“, dann startest du mit „Los geht’s“.</li></ul><p>Für eine Tour ohne Empfang warte, bis alles geladen ist.</p>'
    '<p>In der Navigation steht das Offline-Zeichen unten links über dem Maßstab, mit denselben Wörtern wie im Plan: '
    '„Offline verfügbar“, „Offline: lädt …“ oder „Offline: unvollständig“.</p>'),
   ('Wenn ein Gebiet fehlt',
    '<p>Ein neues Gebiet benötigt Internet. Beim ersten Abruf kann die Bereitstellung einige Minuten dauern. Starte '
    'die Vorbereitung deshalb zu Hause. Sind nur Teile geladen, ist noch nicht alles offline verfügbar.</p>'),
   ('Was Internet braucht',
    '<p>Neue Karten, App-Updates und zusätzliche Online-Suchergebnisse benötigen eine Verbindung. Wenn du einen Ort in '
    'Google Maps öffnest, gelten außerdem dessen Offline-Möglichkeiten und Datenverbindungen.</p>'
    '<p>Welche Daten dafür gebraucht werden, steht in der App unter Einstellungen → Datenschutz: ein kurzer Absatz zu allem, '
    'was du tust, etwa Karten nutzen, Orte suchen oder den Standort teilen. '
    '<a href="/datenschutz/">Mehr zum Datenschutz</a>.</p>')]),
 ('route-planen',
  'Eine eigene Route planen',
  'Punkte setzen, Schwierigkeit wählen und die Strecke prüfen.',
  'Punkte Route Wandern Rad T1 T2 T3 Höhenprofil Planung',
  [('Aktivität auswählen',
    '<p>Tippe auf den Aktivitätsknopf auf der Karte und wähle Fahrrad, Gravelbike, E-Bike, MTB, E-MTB oder Wandern – '
    'beim Wandern direkt darunter T1 bis T5. OnPath stimmt die Wegwahl auf die Aktivität ab. '
    'Beim Radfahren berücksichtigt es unter anderem Untergrund und stark befahrene Straßen; ein Tourenrad wird anders '
    'geplant als ein Gravelbike oder MTB.</p><p>Für Wanderungen wählst du außerdem die Schwierigkeit nach der '
    'SAC-Wanderskala. <a href="#schwierigkeit">Die Stufen erklärt →</a></p>'),
   ('Punkte setzen und ändern',
    '<p>Drücke etwas länger auf eine freie Stelle der Karte und wähle die gewünschte Aktion, zum Beispiel „Als Ziel“ '
    'für eine Route von deinem Standort. Das Menü sagt, was der Punkt wird: „Als Start“, „Als Stopp“ oder „Als Ziel“. Der '
    'wahrscheinlichste Eintrag steht oben und ist hervorgehoben, „Rundtouren vorschlagen“ steht immer zuletzt. Ein kurzer Tipp setzt kein neues '
    'Ziel – so ändert sich der Plan nicht versehentlich.</p><p>Halte einen bestehenden Punkt gedrückt, um seine Möglichkeiten zu öffnen. Zum Versetzen auf '
    'der Karte löschst du ihn und setzt ihn neu. In der aufgeklappten Punkteliste kannst du Stopps am Griff '
    'umsortieren und entfernen. Änderungen lassen sich rückgängig machen; außerdem kannst du die Route umkehren oder '
    'zur Rundtour ergänzen. Mit „Neu planen“ beginnst du von vorn.</p><p>Fügst du später Punkte ein, behält OnPath die schon berechneten '
    'Wegstücke.</p><p>Ersetzt auf dem Handy ein neuer Plan den bisherigen, fragt OnPath nichts: Eine gespeicherte Tour bleibt in „Meine '
    'Touren“ unter „Geplant“, einen geänderten oder nie gespeicherten Plan findest du dort oben unter „Entwurf“. '
    'Im Browserplaner fragt OnPath vorher „Plan speichern?“, wenn der offene Plan Änderungen hat; mit „Verwerfen“ kommt er in den Papierkorb. „Rückgängig“ beginnt neu, sobald du '
    'eine Tour, einen Tag oder einen Link öffnest.</p>'),
   ('Die Strecke ansehen',
    '<p>Ziehe das Plan-Fenster nach oben, um Höhenprofil, Wegarten und Untergrund anzusehen. Im Profil siehst du Start, '
    'Stopps und Ziel; je kräftiger das Grün, desto steiler. Oben rechts zeigt „Offline '
    'verfügbar“, wenn alles für die Strecke auf dem Handy ist. Die Hinweiszeile macht '
    'dich je nach Aktivität auf steile Abschnitte, Schiebestrecken, Treppen, anspruchsvollere Wanderabschnitte, '
    'Fähren, Baustellen, Wasserquerungen und bestimmte Hindernisse für Räder aufmerksam. Tippe auf einen Hinweis, um '
    'die betroffenen Stellen auf der Karte anzusehen.</p><p>Bei Fähren prüfst du die Fahrzeiten selbst; bei '
    'Baustellen kann der Weg gesperrt sein. Die Hinweise hängen von den vorhandenen Karteneinträgen ab und sind keine '
    'vollständige Liste aktueller Gefahren.</p><p>Erreicht die Route einen gesetzten Punkt nicht, sagt OnPath, was ihn '
    'erreicht – etwa „② erst ab T2 erreichbar“ oder „② nur mit Gravelbike erreichbar“. Ein Tipp darauf zeigt die Stelle auf der '
    'Karte. Ist ein Punkt nur über einen Umweg erreichbar, nennt OnPath die Länge, etwa „Umweg 17,4 km notwendig, ② erst ab Wandern T2 erreichbar“ '
    'oder „② macht 2,8 km Umweg – mit Wandern T2 kürzer“. Findet OnPath zu einem Punkt gar keinen Weg, zeichnet es das Stück rot gestrichelt, und eine rote Zeile nennt den '
    'Punkt, etwa „Ziel nicht erreichbar“. Eine gestrichelte Verbindung ist kein begeh- oder befahrbarer Weg. Prüfe den Punkt und wähle bei '
    'Bedarf einen anderen Zugang.</p>'
    '<p>Ist eine Fähre der deutlich kürzere Weg, nimmt die Route sie, und die Karte zeichnet das Stück als Fähre. Möchtest '
    'du ohne Fähre auskommen, schalte „Fähren meiden“ ein: in der App unter Einstellungen → Planen, im Browserplaner bei der '
    'Aktivität. Die Einstellung gehört zum Plan; im Browserplaner steht dann „Fähren gemieden“ im Plan.</p>'),
   ('Die Schwierigkeit wählen: SAC T1 bis T5',
    '<p>OnPath verwendet die SAC-Wanderskala des Schweizer Alpen-Clubs. Du kannst T1 bis T5 wählen: T1 steht für '
    'Wandern, T2 für Bergwandern, T3 für anspruchsvolles Bergwandern, T4 für Alpinwandern und T5 für anspruchsvolles '
    'Alpinwandern. Mit den Stufen steigen die Anforderungen an Trittsicherheit, Schwindelfreiheit, Orientierung und '
    'alpine Erfahrung.</p><p>Die Planung vermeidet Wege oberhalb deiner gewählten Stufe und Klettersteige. Solche Wege '
    'zeigt die Karte als graues Band mit ihrer Stufe, zum Beispiel „T3“. Enthält '
    'eine Strecke dennoch einen als schwieriger erfassten Abschnitt, zeigt OnPath einen Hinweis. Die Einstufungen '
    'beruhen auf OpenStreetMap und können fehlen oder veraltet sein. Wetter, Wegzustand und deine Erfahrung bleiben '
    'entscheidend; Hinweise und Sperrungen vor Ort haben Vorrang.</p>'),
   ('Kartenfarben und ausgeschilderte Routen',
    '<p>Die Darstellung passt sich deiner Aktivität an. Ausgeschilderte Rad- und Wanderrouten liegen als helles '
    'mintgrünes Band unter den Wegen, größere tragen ihren Namen. Fernwege haben dazu rosa Striche; das sind nationale '
    'und internationale Routen wie EuroVelo.</p><p>In der Übersicht siehst du Fernwege und regionale Routen. Beim '
    'Heranzoomen kommen lokale Routen hinzu. So kannst du entweder einem längeren Routenverlauf folgen oder kleine Wege in deiner Umgebung zu '
    'einer Tour verbinden.</p><p>Beim Radfahren weist die Darstellung auch auf den Untergrund hin. Die Farben '
    'unterstützen die Planung, ersetzen aber nicht die Prüfung von Strecke, Schwierigkeit und Beschilderung.</p>'
    '<p>Wie stark die Route ausgeschilderten Wegen folgt, stellst du in der App unter Einstellungen → Planen ein: '
    '„Wanderrouten folgen“ beziehungsweise „Radrouten folgen“, jeweils mit Weniger, Standard oder Mehr. Im '
    'Browserplaner findest du die Einstellung bei der Aktivität. Sie gehört zum Plan und kommt mit, wenn der Plan '
    'zwischen Browser und Handy wechselt. Eine andere Wegewahl, Schwierigkeit oder Aktivität ergibt eine andere Route: '
    'Ein gespeicherter Plan gilt danach als nicht gespeichert.</p>'
    '<p>Kleine Zeichen zeigen Orte am Weg, zum Beispiel Trinkwasser, Lifte und Standseilbahnen, Fähranleger, Straßenbahnhaltestellen, '
    'Aussichtstürme, Klettersteige und Rettungspunkte. Hütten, Lifte und Orte tragen ihren Namen wie vor Ort, deine Sprache steht klein darunter. '
    'Neues kommt nach und nach in die Karten, Gebiet für Gebiet. Wegnamen stehen über dem Weg, damit er frei bleibt.</p>'),
   ('Am Computer planen und aufs Handy übertragen',
    '<p><a class="text-link" href="https://plan.onpath.earth/">Routenplaner öffnen →</a></p>'
    '<ol><li>Öffne <a href="https://plan.onpath.earth/">plan.onpath.earth</a> am Computer – ohne Konto und ohne '
    'Installation.</li><li>Setze Start, Ziel und Stopps mit der Maus. Eine GPX-Datei öffnest du oben mit „GPX“ oder ziehst sie '
    'auf die Karte. Zeit, Höhenprofil und Hinweise siehst du wie in der App. Mit „3D“ siehst du die Strecke im Gelände, mit „▶ Abfliegen“ '
    'fliegst du sie ab.</li><li>Klicke auf „Teilen“ und scanne den QR-Code mit der '
    'Handykamera. Die Route öffnet sich in OnPath.</li><li>Lass die Karten für die Strecke auf dem Handy laden, bevor '
    'du ohne Empfang startest.</li></ol>'
    '<p>Aus einer GPX-Datei macht der Planer einen Plan entlang des Tracks. Über das Auge oben blendest du „GPX-Track“ und '
    '„Geplanter Weg“ ein und aus; wo der Track vom geplanten Weg abweicht, ist er rot. Im Plan steht, wie genau beide '
    'zusammenpassen, etwa „Der geplante Weg folgt dem Track auf 94 %.“, darunter die Abweichungen. Ein Klick auf eine '
    'Abweichung zeigt die Stelle auf der Karte.</p>[[shots:web-gpx]]'
    '<p>Der Planer arbeitet in einem Tab. Öffnest du ihn in einem zweiten, machst du dort mit „Hier weiterarbeiten“ weiter.</p>'
    '<p>Du planst öfter am Computer? Dann verbinde Browser und Handy einmal – deine '
    'geplanten Touren sind danach auf beiden Geräten. <a href="#koppeln">So verbindest du →</a></p><p>Mehrere Tage unterwegs? <a href="/hilfe/mehrtagestouren/">Mehrtagestouren Schritt für Schritt</a>.</p>'),
   ('Browser und Handy verbinden',
    '<p>Einmal verbinden – dann sind deine geplanten Touren im Browser und auf dem Handy, in beide Richtungen.</p>'
    '<h3>Verbinden</h3><ol><li>Im Browser: Klicke oben rechts auf „Handy verbinden“ und im Fenster noch einmal auf „Handy '
    'verbinden“. Ein QR-Code erscheint.</li><li>Auf dem Handy: Öffne OnPath, tippe auf ☰ → „Meine Touren“ und ganz oben '
    'auf „Browser verbinden“ (auch unter Einstellungen), dann auf „Kamera öffnen“ und scanne den Code.</li><li>OnPath zeigt sechs Prüfziffern. Stimmen sie mit denen im Browser '
    'überein, tippe auf „Verbinden“. Danach bist du wieder in „Meine Touren“.</li></ol><p>Scanne den Code mit OnPath, nicht mit der Kamera-App des '
    'Handys – die öffnet ihn im Browser. Öffnet sich trotzdem der Browser: Android-Einstellungen → Apps → OnPath → '
    '„Standardmäßig öffnen“ → „Unterstützte Links öffnen“ einschalten.</p>[[shots:web-koppeln,app-koppeln]]'
    '<h3>Deine geplanten Touren auf beiden Geräten</h3><p>Oben rechts siehst du jetzt den Namen deines Handys mit einem grünen '
    'Punkt. Ein Klick auf „Speichern“ speichert den Plan und schickt ihn auch aufs '
    'Handy – dort erscheint er unter „Meine Touren“, markiert mit „Neu“ oder „Geändert“. Steht auf dem Knopf „✓ '
    'Gespeichert“, ist alles drüben.</p><p>Was du auf dem Handy speicherst, kommt von selbst in den Browser unter „Meine '
    'Touren“. Das Handy gleicht ab, wenn die App startet, nach einer Änderung und solange „Meine Touren“ oder „Browser-Abgleich“ '
    'offen ist. Während einer Tour warten die geplanten Touren bis nach der Tour. Aufgezeichnete Touren bleiben auf dem Handy.</p>'
    '<p>OnPath verwaltet für Browser und Handy zusammen bis zu 500 geplante Touren, importierte GPX-Tracks eingeschlossen. '
    'Aufgezeichnete Touren zählen nicht mit. Sind es beim Verbinden mehr, sagt OnPath, wie viele du vorher löschen musst.</p>'
    '<p>Wurde dieselbe Tour auf beiden Geräten geändert, bleiben beide Fassungen erhalten, eine davon mit dem Zusatz „(Kopie)“. '
    'Löschst du eine geplante Tour auf einem Gerät, kommt sie auf dem anderen in den Papierkorb.</p>[[shots:web-verbunden,app-verbunden,app-routen]]'
    '<h3>Trennen</h3><p>Im Browser: Klicke oben rechts auf dein Handy und im Fenster unten auf „Trennen“. Oder in der '
    'App: Einstellungen → Browser-Abgleich → „Trennen“. Deine geplanten Touren bleiben auf beiden Geräten.</p>[[shots:app-trennen]]'
    '<p>Ende-zu-Ende verschlüsselt, ohne Konto. Gib den QR-Code nicht weiter – wer ihn scannt, sieht deine '
    'geplanten Touren.</p>')]),
 ('unterwegs-aendern',
  'Unterwegs die Route ändern',
  'Einen Abstecher einbauen und die Aufzeichnung fortsetzen.',
  'Navigation Abstecher umplanen Planen Anhalten Pause neu berechnen Vibration',
  [('Bewusst zur Planung wechseln',
    '<p>Halte unten „Planen“ gedrückt, bis sich der Knopf füllt. Du bist wieder im Plan, mit einem hellblauen Band '
    'oben. Deine Aufzeichnung läuft dabei weiter. Mit „Anhalten“ ruhen Aufzeichnung und Navigation; dann gibt es nur '
    '„Weiter“ und „Tour beenden“.</p>'),
   ('Den weiteren Weg anpassen',
    '<p>Suche zum Beispiel eine Einkehr und tippe auf „Als Stopp“, entferne einen nicht mehr benötigten Stopp '
    'oder ergänze ein neues Ziel. Kontrolliere anschließend die Strecke. '
    'Solange die benötigten Daten auf dem Handy liegen, klappt die Neuberechnung auch ohne Internet. <a href="/hilfe/offline/#vorbereiten">Automatische Downloads und Offline-Vorbereitung →</a></p>'),
   ('Weitergehen oder weiterfahren',
    '<p>Tippe unten auf „Weiter geht’s“, dann bist du wieder in der Navigation. OnPath sagt einmal, wie weit es jetzt '
    'noch ist, führt dich von deinem Standort aus weiter und überspringt bereits besuchte Stopps. Deine '
    'Aufzeichnung läuft weiter.</p><p>Vergisst du das und gehst mit ausgeschaltetem Bildschirm weiter, erinnert dich '
    'OnPath nach etwa 150 m einmal mit Vibration und Benachrichtigung: „Du bist unterwegs – zurück zur Navigation?“ '
    'Ein Tipp auf „Weiter geht’s“ bringt dich zurück in die Navigation. Von selbst wechselt OnPath nicht.</p>'),
   ('Du bist von der Route abgewichen',
    '<p>OnPath zeigt zuerst die Karte „Abseits der Route“ und sucht einen Rückweg. Dann fragt es, auch per Ansage: '
    '„Neue Route“ oder „Original behalten“. Die Karte zeigt dabei, wo die neue Route von der alten abweicht. Würde die neue Route einen Stopp '
    'auslassen, fragt OnPath: über den Stopp oder ihn auslassen.</p>'
    '<p>Möchtest du nicht gefragt werden, schalte unter Einstellungen → Navigation „Abseits der Route automatisch neu '
    'planen“ ein. Der Schalter ist aus, bis du ihn einschaltest, und wirkt nur zusammen mit „Warnung abseits der Route“. '
    'Dann nimmt OnPath den gefundenen Rückweg ohne Frage und sagt, was sich ändert, etwa „Neue Route · 300 m länger“.</p><p>Solange die Tour angehalten ist, stellt OnPath keine Fragen.</p>')]),
 ('orte',
  'Orte suchen & Google Maps nutzen',
  'Ein Café finden, einen Ort teilen oder Öffnungszeiten nachsehen.',
  'Google Suche Adresse Hütte Gipfel teilen Öffnungszeiten',
  [('In OnPath suchen',
    '<p>Gib einen Ortsnamen oder eine Adresse ein. OnPath durchsucht die eigene Orts- und Adressdatenbank auf deinem '
    'Handy. Sie wird automatisch mit den Karten geladen und enthält unter anderem Straßen mit Hausnummern, Dörfer, '
    'Hütten, Gipfel und Bahnhöfe.</p><p>Diese Suche funktioniert in vollständig geladenen Gebieten ohne Netz. Mit Internet kommen Ergebnisse aus unserer eigenen Online-Suche dazu. Der beste Treffer steht oben, egal woher er kommt. Außerhalb der geladenen Gebiete brauchst du Internet zum '
    'Nachladen; nicht jeder Ort oder jede Hausnummer ist erfasst.</p><p><b>Tippfehler sind kein Problem:</b> „Bozn“ findet Bozen.</p><p><b>Sag, was du suchst:</b> „Hütte“, „Seilbahn“ oder „Bahnhof“ '
    'zeigt die nächsten in deiner Nähe. Mit einem Ort dazu, etwa „Bahnhof Marling“, sucht OnPath dort. Bei der Online-Suche hilft auch das Land: „Santo Antão Kap Verde“.</p><p>Orte, die du schon '
    'gewählt hast, und deine Favoriten findest du beim Tippen wieder, auch offline.</p><p>Unter der Suche helfen Filter, etwa „Essen“ oder „Schlafen“ für Hütten, Biwaks und Campingplätze. Hotels findest du über die Online-Suche.</p>'),
   ('Einen Ort aus Google Maps übernehmen',
    '<p>Findest du einen Ort in OnPath nicht, etwa ein Hotel oder ein Geschäft, such ihn in Google Maps und hol ihn von dort in die App.</p>'
    '<ol><li>Tippe in der OnPath-Suche auf „Google Maps ↗“ über der Tastatur, oder öffne Google Maps direkt.</li><li>Such den Ort in Google Maps und öffne ihn.</li><li>Tippe auf „Teilen“ und wähle OnPath.</li><li>Prüfe den '
    'markierten Ort auf der Karte.</li><li>Übernimm ihn als Start, Stopp oder Ziel.</li></ol><p>Übernommen '
    'werden der Ort und sein Name – keine vollständige Google-Route, Bewertungen oder Fotos. Bei einem verkürzten Link '
    'kann eine Internetverbindung zum Auflösen nötig sein.</p>'),
   ('Öffnungszeiten oder Bilder ansehen',
    '<p>Öffne in OnPath den gewünschten Ort und seine Details. Mit „Google Maps ↗“ wechselst du von dort zu Google Maps, um '
    'Öffnungszeiten, Bilder oder Bewertungen anzusehen. Kehre danach zu OnPath zurück und ergänze den Ort als '
    'Stopp oder Ziel. Den Weg dorthin berechnet OnPath für deine gewählte Aktivität.</p>'),
   ('Welche Daten dabei übertragen werden',
    '<p>Hast du Internet, gehen dein Suchtext und eine auf etwa 3 × 3 km gerundete Position an unseren Server. '
    'Er speichert beides nicht. Bei einem geteilten Ort kann OnPath einen kurzen Google-Maps-Link bei Google auflösen und, wenn die eigene '
    'Suche nichts Sicheres findet, den Adressdienst deines Handys fragen (meist Google). Bei Google Maps gelten die '
    'Bedingungen und Datenschutzhinweise von Google. <a href="/datenschutz/">Mehr zum Datenschutz</a>.</p>'),
   ('Einen Treffpunkt aus einer Nachricht übernehmen',
    '<p>Hat dir jemand einen Kartenlink oder Standort geschickt, etwa in Signal? Teile den Link oder die Nachricht '
    'über die Android-Teilen-Funktion mit OnPath. Unterstützt werden unter anderem Google-Maps- und '
    'OpenStreetMap-Links, geo:-Links und Koordinaten.</p><ol><li>Wähle beim Teilen OnPath.</li><li>Prüfe den '
    'markierten Ort auf der Karte.</li><li>Wähle ihn als Ziel oder Stopp und starte die Navigation, wenn du '
    'losgehen möchtest.</li></ol><p>OnPath liest keine Chats. Es übernimmt nur den '
    'geteilten Punkt, nicht den laufenden Standort eines anderen; das genaue Vorgehen hängt von der Nachrichten-App und dem Linkformat ab. Kurze Google-Maps-Links '
    'können Internet benötigen. Ist nur eine Adresse bekannt, prüfe die gefundene Position besonders sorgfältig. Nicht '
    'jedes Nachrichtenformat lässt sich direkt übernehmen.</p><p>Du möchtest selbst zeigen, wo du gerade unterwegs bist? '
    '<a href="/hilfe/standort-teilen/">Standort teilen →</a></p>')]),
 ('gpx',
  'GPX-Dateien öffnen und Touren sichern',
  'Vorhandene Touren mitnehmen und deine eigenen behalten.',
  'GPX Import Export Verein speichern Sicherung Backup Datei',
  [('Was ist eine GPX-Datei?',
    '<p>Eine GPX-Datei enthält den Verlauf einer Strecke. Viele Tourismusregionen, Wanderseiten und Radvereine stellen '
    'Touren in diesem Format bereit. So kannst du eine Tour mit verschiedenen Apps nutzen.</p>'),
   ('Eine Strecke öffnen',
    '<p>Lade die GPX-Datei auf dein Handy. Öffne sie in OnPath unter „Meine Touren“ → „GPX importieren“ oder über die '
    'Dateiverwaltung von Android. Im Browserplaner klickst du oben auf „GPX“ oder ziehst die Datei auf die Karte. '
    'Prüfe, ob Strecke und Aktivität passen. Lade vor dem Start die benötigten Karten vollständig.</p>'),
   ('Was du damit machen kannst',
    '<p>Du kannst einem GPX-Track direkt folgen. Mit „Als Plan übernehmen“ machst du daraus einen eigenen Plan, den '
    'du wie jeden anderen änderst. Die Strecke wird dabei für deine Aktivität neu berechnet; prüfe sie vor dem '
    'Start.</p>'),
   ('Eigene Touren sichern',
    '<p>Deine Touren liegen in der App. Zusätzlich legt OnPath gespeicherte Pläne und abgeschlossene Touren als '
    'GPX-Dateien in einem zugänglichen Ordner ab – standardmäßig Documents/OnPath. Unter Einstellungen → Sicherung '
    'kannst du einen anderen Ordner wählen. Auf Android 8 und 9 ist für den Standardordner die Speicherfreigabe nötig; '
    'nach einer Neuinstallation muss der Zugriff auf einen gewählten Ordner erneut erlaubt werden.</p><p>GPX ist ein '
    'offenes Dateiformat. Über die Android-Dateiverwaltung kannst du die Dateien auf deinen Computer kopieren, an '
    'Freunde weitergeben oder in anderen geeigneten Apps öffnen und bearbeiten. Änderungen außerhalb von OnPath werden '
    'nicht automatisch in die App zurückübernommen.</p><p>In „Meine Touren“ kannst du alle abgeschlossenen Touren '
    'zusammen als ZIP-Datei exportieren. Der Android-Teilen-Dialog bietet dir die verfügbaren Ziele zum Speichern oder '
    'Weitergeben an. Eine laufende Aufzeichnung ist darin nicht enthalten.</p><p>Eine zusätzliche Datei auf demselben '
    'Handy schützt nicht vor Geräteverlust. Kopiere wichtige Touren auch auf einen anderen Speicher. Wird die '
    'automatische Sicherung nicht geschrieben, zeigt OnPath einen Hinweis an.</p>'
    '<h3>Einen Plan per Link teilen</h3><p>Öffne deinen Plan und wähle „Teilen“. Gib den Link an deine Freunde weiter. Sie können den Plan in OnPath öffnen, anpassen und die Navigation starten.</p>'
    '<h3>Geplant, Gemacht und Entwurf</h3><p>„Geplant“ ändert sich nur, wenn du speicherst. „Gemacht“ hat, was du '
    'gegangen oder gefahren bist: Plan und Track. „Entwurf“ hat nur, was du verworfen hast – den einen Plan, der zuletzt '
    'ungespeichert die Karte verlassen hat; dort kannst du ihn wieder planen, speichern oder löschen. Auch „Los geht’s“ '
    'überschreibt keine gespeicherte Tour: Was du unterwegs änderst, steht danach bei der Tour unter „Gemacht“. Zeigt '
    'eine Zeile in „Meine Touren“ ein Kartenbild, steht am Ende der Liste „Kartenbilder © OpenStreetMap“.</p>'
    '<h3>Plan, Tour, Route und Track</h3><ul><li><b>Plan:</b> was du vorhast und speicherst. Gespeicherte Pläne stehen in „Meine Touren“ unter „Geplant“.</li>'
    '<li><b>Tour:</b> was du machst oder gemacht hast. Abgeschlossene Touren stehen unter „Gemacht“.</li>'
    '<li><b>Route:</b> der berechnete Weg auf der Karte.</li>'
    '<li><b>Track:</b> die aufgezeichnete Linie einer Tour oder einer GPX-Datei.</li></ul>')]),
 ('probleme',
  'Wenn etwas nicht klappt',
  'Fehlende Karten, Standortprobleme und Rückmeldungen.',
  'Fehler Probleme GPS Diagnose Akku Download Support',
  [('Die Karte lädt nicht',
    '<p>Prüfe deine Internetverbindung und den Download-Stand bei den Offline-Karten. Ein erstmals angefordertes '
    'Gebiet braucht länger. Im Funkloch kann OnPath ein fehlendes Gebiet nicht nachladen.</p>'),
   ('Mein Standort fehlt',
    '<p>Prüfe, ob die Standortfunktion von Android eingeschaltet ist und OnPath die nötige Berechtigung hat. Unter '
    'freiem Himmel lässt sich ein Standort meist leichter bestimmen als in Gebäuden. Warte auf eine brauchbare '
    'Position, bevor du die Navigation beurteilst.</p>'),
   ('Die Tour wurde unterbrochen',
    '<p>OnPath speichert aufgezeichnete Punkte fortlaufend und hält den Navigationsstand auf dem Handy fest. Wird die '
    'App beendet, das Handy neu gestartet oder die Aufzeichnung unterbrochen, öffne OnPath erneut. Im Dialog zur '
    'unterbrochenen Tour wählst du „Weiter“, um weiterzumachen, oder „Speichern“, um den bisherigen Verlauf zu '
    'behalten. „Löschen“ verwirft die Aufzeichnung bewusst.</p><p>Die Zeit, in der das Handy aus war, wird nicht '
    'nachträglich aufgezeichnet. Wiederholte Unterbrechungen können durch Androids Akku-Beschränkungen entstehen. <a '
    'href="/hilfe/akku-sicherung/#hintergrund">Hintergrundeinstellungen prüfen →</a></p>'),
   ('Einen Fehler melden',
    '<p>Notiere dein Handy-Modell, die OnPath-Version, die Situation und was du erwartet hast. Unter Einstellungen → '
    'Diagnose → „Send problem report“ (der Knopf ist englisch) kannst du zusätzliche Informationen als Datei erzeugen. '
    'Prüfe sie vor dem Weitergeben, besonders auf Orts- und Tourdaten.</p><p><a '
    'href="https://github.com/happychriss/OnPath/issues">Auf GitHub einen Fehler melden ↗</a>. Ein GitHub-Konto ist '
    'dafür nötig. Öffentlich eingestellte Meldungen und Anhänge können andere lesen; verschicke keine privaten Daten '
    'unbedacht. OnPath sendet den Export nicht automatisch.</p>')]),
 ('navigation',
  'Unterwegs den Weg finden',
  'Abzweigungen, Ankunftszeit und das Ende deiner Tour.',
  'Navigation Vibration links rechts Zeit Sperrbildschirm Aufzeichnung',
  [('Abzweigungen erkennen',
    '<p>OnPath zeigt die nächste Abzweigung oben und als Pfeil auf der Route und gibt an entscheidenden Stellen Hinweise. Die Sprachansagen nennen '
    'die Richtung und, wo die Karte ihn kennt, den Namen der Straße oder des Wegs, etwa „In 100 Metern rechts in die '
    'Laurinstraße.“ Ohne Namen nennen sie den Wegtyp oder nur die Richtung. Mit dem Rad sagt OnPath an Kreuzungen, '
    'über die du geradeaus fährst, „Kreuzung überqueren, dann noch 2 km weiter.“, zu Fuß an einzelnen Abzweigen „Geradeaus.“ Die Stimme kommt von deinem Handy und funktioniert mit einer installierten Offline-Stimme ohne Netz.</p><p>Bist du noch weit vom Start weg, '
    'fragt OnPath „Zum Start hinführen?“. Mit „Hinführen“ zeigt es dir den Weg dorthin.</p><p>Unter Einstellungen → Navigation → „Hinweise entlang '
    'der Route“ wählst du bei „Hinweise an Abzweigungen“ Aus, Vibration oder Stimme. Mit „Stimme testen“ hörst du sie vorher. Bei Vibration steht '
    'ein Impuls für links, zwei für rechts. Wie gut du sie spürst, '
    'hängt vom Handy und davon ab, wo du es trägst. Probiere beides auf einer bekannten Strecke aus.</p>'),
   ('Ein Blick auf den Sperrbildschirm',
    '<p>Die OnPath-Benachrichtigung zeigt die nächste Abzweigung und die geschätzte Ankunftszeit. Am Fahrrad zeigt die Ruheanzeige groß Richtung, Entfernung, Restzeit, Ankunft und die Höhenmeter, die noch kommen; vor der Abzweigung erscheint wieder die Karte. Die '
    'Hinweise an Abzweigungen stellst du unter Einstellungen → Navigation ein.</p>'),
   ('Die Zeit passt sich deinem Tempo an',
    '<p>Zu Beginn nutzt OnPath deine Fitness-Einstellung. Nach ungefähr 15 Minuten und einem Kilometer berücksichtigt '
    'die App dein tatsächliches Tempo – getrennt für bergauf, eben und bergab. Die Ankunftszeit bleibt eine '
    'Schätzung.</p>'),
   ('Die Tour beenden und behalten',
    '<p>Halte „Anhalten“ gedrückt und tippe auf „Tour beenden“. Am Ziel fragt OnPath von selbst: „Weiter aufzeichnen“ oder '
    '„Tour beenden“. OnPath fragt dann „Tour beenden?“: „Tour speichern“ legt die Tour unter „Meine Touren“ → „Gemacht“ ab. „Löschen“ '
    'musst du eine Sekunde gedrückt halten, dann kommt die Tour für 30 Tage in den Papierkorb. „Abbrechen“ lässt die Tour weiterlaufen. Du kannst die Tour behalten, ohne Fotos hochzuladen, sie zu teilen oder '
    'zu bewerten. Ein bloßes Sperren des Bildschirms beendet die Aufzeichnung nicht.</p>'
    '<h3>Plan und Track bleiben zusammen</h3><p>Gehst oder fährst du eine geplante Tour, speichert OnPath sie unter „Gemacht“ mit beidem: dem Plan, so wie du ihn unterwegs vielleicht geändert hast, und deinem aufgezeichneten Track. Über ⋮ → „Planen“ holst du den Plan zurück, zum Teilen oder um die Tour noch einmal zu gehen. Den Track kannst du als GPX exportieren.</p><p>Wurde eine Fahrt erkannt, etwa mit Bus oder Seilbahn, kannst du beim Abschluss '
    'entscheiden, wie sie in den Tourwerten berücksichtigt wird. <a href="#fahrten">Erkannte Fahrten prüfen →</a></p>'),
   ('Bus- und Seilbahnfahrten berücksichtigen',
    '<p>OnPath erkennt Abschnitte, die du voraussichtlich mit einem Fahrzeug oder Lift zurückgelegt hast. Beim Beenden '
    'prüfst du die erkannten Fahrten und entscheidest, ob sie in Strecke und Zeit mitzählen. Die Erkennung ist ein '
    'Vorschlag, den du selbst kontrollierst. Bei einer gespeicherten Tour kannst du die Fahrtanteile über ⋮ → „Fahrten '
    'bearbeiten“ erneut ändern.</p>')]),
 ('akku-sicherung',
  'Akku und Sicherung',
  'Damit die Aufzeichnung weiterläuft und deine Touren erhalten bleiben.',
  'Akku Hintergrund Batterie Sicherung Papierkorb ZIP Backup Samsung Xiaomi Huawei Honor OnePlus Oppo',
  [('Wenn die Aufzeichnung im Hintergrund stoppt',
    '<p>Prüfe bei unterbrochener Aufzeichnung unter Einstellungen → Apps → OnPath die Standortfreigabe, Benachrichtigungen und die Akku-Einstellung.</p><h3 id="samsung">Samsung: Aufzeichnen bei gesperrtem Bildschirm</h3><p>Die Menünamen können je nach Galaxy-Modell und Android-Version etwas abweichen.</p><ol><li><b>OnPath nicht einschränken.</b> Öffne Einstellungen → Apps → OnPath → Akku und wähle „Nicht eingeschränkt“ oder „Uneingeschränkt“.</li><li><b>Standby-Ausnahme prüfen.</b> Öffne Einstellungen → Akku → Grenzen der Hintergrundnutzung. Auf älteren Geräten führt der Weg über Akku und Gerätewartung → Akku. Entferne OnPath gegebenenfalls aus „Apps im Standby“ und „Apps im tiefen Standby“. Füge OnPath unter „Apps, die nie im Standby sind“ hinzu, falls es dort zur Auswahl steht.</li></ol><p>Starte danach eine kurze Testtour und sperre den Bildschirm. Prüfe anschließend, ob die Tour weiter aufgezeichnet wurde.</p><p>Weitere Hilfe: <a href="https://www.samsung.com/de/support/mobile-devices/hintergrundnutzung-von-apps/">Samsung-Support</a> und <a href="https://dontkillmyapp.com/samsung">Samsung-Anleitung bei dontkillmyapp</a>.</p><h3 id="andere-handys">Andere Handys</h3><p>Für andere Marken findest du Hersteller-Anleitungen beim Urbandroid Team auf <a href="https://dontkillmyapp.com/">dontkillmyapp.com</a> (englisch): <a id="xiaomi" href="https://dontkillmyapp.com/xiaomi">Xiaomi, Redmi und POCO</a> · <a id="huawei" href="https://dontkillmyapp.com/huawei">Huawei und Honor</a> · <a id="oneplus" href="https://dontkillmyapp.com/oneplus">OnePlus</a>. Dort kannst du auch weitere Hersteller auswählen.</p>'),
   ('Vor einer längeren Wanderung',
    '<p>Lade das Handy vorher und nimm bei Bedarf eine Powerbank mit. Der Akkuverbrauch ist noch nicht auf vielen '
    'Geräten gemessen. Display, Gerät und Empfang beeinflussen die Laufzeit.</p><p>Liegt das Handy still, etwa bei einer '
    'langen Pause, entscheidet der Bewegungssensor: Nach einer Stunde ohne Bewegung schaltet OnPath das GPS ab und erst wieder '
    'ein, wenn du weitergehst. Die Aufzeichnung läuft dabei weiter.</p><p>Wird der Akku unterwegs knapp, hilft <a href="#akku-sparen">Akku sparen</a>.</p>'),
   ('Akku sparen',
    '<p>Auf einer langen Tour kann der Akku knapp werden. Mit „Akku sparen“ braucht OnPath weniger Strom, und du wirst trotzdem weiter geführt.</p>'
    '<h3>Was der Schalter tut</h3><p>Das GPS misst seltener: zu Fuß alle 30 Sekunden, mit dem Rad alle 10 Sekunden statt jede Sekunde. Kurz vor der nächsten Abzweigung und wenn du vom Weg abkommst, misst es wieder jede Sekunde, damit du die Abzweigung nicht verpasst. Teilst du deinen Standort, schickt OnPath ihn seltener; das Teilen bleibt an. Bildschirm, Ansagen und Aufzeichnung laufen weiter wie sonst.</p>'
    '<h3>Was es kostet</h3><p>Kommst du auf einer geraden Strecke vom Weg ab, merkt OnPath das bis zu 30 Sekunden später, mit dem Rad bis zu 10 Sekunden. Deine aufgezeichnete Spur wird gröber und schneidet Kurven ab, Strecke und Höhenmeter können dadurch etwas abweichen. Wer deinen Link hat, sieht deinen Standort seltener neu.</p>'
    '<h3>Wann OnPath fragt</h3><p>Wenn du zu einem Ziel navigierst, schätzt OnPath nach etwa einer halben Stunde, wie schnell dein Akku leer wird. Kämst du mit weniger als 10 % am Ziel an, fragt die App einmal: „Akku reicht wohl nicht bis zum Ziel“. Tippst du „Sparen“, öffnen sich die Einstellungen beim Schalter „Akku sparen“. „Nein danke“ lässt alles, wie es ist. Während das Handy lädt, schätzt OnPath nicht.</p>'
    '<h3>Selbst einschalten</h3><p>Du kannst „Akku sparen“ jederzeit selbst einschalten, auch unterwegs: ⚙ → Akku → Akku sparen. Der Schalter gilt nur für die aktuelle Tour; ist sie zu Ende, ist er wieder aus. Schaltest du ihn vor dem Start ein, gilt er für die nächste Tour. Solange gespart wird, steht in der Navigation „Akku sparen an“.</p>'
    '<p>Wie viel Akku das spart, hängt von Handy, Display und Empfang ab. Eine Powerbank ersetzt es nicht.</p>'),
   ('Eine zweite Kopie deiner Touren',
    '<p>OnPath legt zusätzliche GPX-Dateien standardmäßig unter Documents/OnPath ab. Unter Einstellungen → Sicherung '
    'kannst du einen anderen Ordner auswählen. Kopiere wichtige Dateien regelmäßig auf den Computer oder einen anderen '
    'Speicher. Eine Kopie auf demselben Handy schützt nicht vor dessen Verlust. <a '
    'href="/hilfe/gpx/#eigene-dateien">Dateien finden und exportieren →</a></p>'),
   ('Alles sichern oder wiederherstellen',
    '<p>Über „Meine Touren“ → „Alle exportieren (ZIP)“ lassen sich alle abgeschlossenen Touren gemeinsam teilen oder sichern. '
    'Gelöschte Touren bleiben 30 Tage im Papierkorb. Nach einer Neuinstallation kannst du den vorhandenen '
    'Sicherungsordner zur Wiederherstellung auswählen und den Zugriff erneut erlauben.</p>')])]

from feature_help import HELP_DE as FEATURE_HELP_DE
HELP.extend(FEATURE_HELP_DE)
from live_help import HELP_DE as LIVE_HELP_DE
HELP.extend(LIVE_HELP_DE)

def article(path,eye,title,desc,sections,help_page=False):
 side='<aside class="side-nav"><b>'+('Hilfe & erste Schritte' if help_page else 'Auf dieser Seite')+'</b>'
 if help_page:side+=''.join('<a '+('aria-current="page" ' if path=='/hilfe/'+s+'/' else '')+'href="/hilfe/'+s+'/">'+t+'</a>' for s,t,_,_,_ in HELP)
 else:side+=''.join('<a href="#abschnitt-'+str(i)+'">'+t+'</a>' for i,(t,_) in enumerate(sections))
 side+='</aside>'
 slug=path.strip('/').split('/')[-1] if help_page else None
 prose=''.join('<section id="abschnitt-'+str(i)+'"><h2'+(' id="'+help_anchor('de',slug,i)+'"' if help_page else '')+'>'+t+'</h2>'+help_inline('de',v)+(shots_html('de',slug,i) if help_page else article_pictures('de',path,i))+'</section>' for i,(t,v) in enumerate(sections))
 if help_page:
  prose='<nav class="help-contents" aria-label="In diesem Hilfethema"><b>In diesem Hilfethema</b><ul>'+''.join('<li><a href="#'+help_anchor('de',slug,i)+'">'+t+'</a></li>' for i,(t,_) in enumerate(sections))+'</ul></nav>'+prose
 content=ph(eye,title,desc,('<a href="/hilfe/">Hilfe</a> <span>/</span> ' if help_page else '')+title)+'<section class="section"><div class="wrap article-layout">'+side+'<article class="prose">'+prose+'<div class="article-end"><a href="/hilfe/">← Alle Hilfethemen</a><a href="/ausprobieren/">OnPath ausprobieren →</a></div></article></div></section>'
 page(path,title,desc,content,'/hilfe/' if help_page else path)
from contribution_content import CONTRIBUTE_DE
article('/mitmachen/', 'Offen zum Mitmachen', *CONTRIBUTE_DE)

for slug,title,desc,keys,sections in HELP:article('/hilfe/'+slug+'/','Hilfe & erste Schritte',title,desc,sections,True)
helpbody=ph('OnPath verstehen','Wie können wir dir helfen?','Kurze Anleitungen für deine erste Tour – und für die kleinen Fragen unterwegs.','Hilfe')+'<section class="section help-section"><div class="wrap"><div class="help-search"><label for="help-search">Hilfethema suchen</label><div>'+icon('search')+'<input type="search" id="help-search" placeholder="Zum Beispiel: Karten, GPX oder Google Maps" autocomplete="off"></div></div><p id="search-count" class="fine" role="status">'+str(len(HELP))+' Hilfethemen</p><div class="help-grid">'
for slug,title,desc,keys,_ in HELP:helpbody+='<a class="help-card" data-keywords="'+keys+'" href="/hilfe/'+slug+'/"><h2>'+title+'</h2><p>'+desc+'</p><span aria-hidden="true">→</span></a>'
helpbody+='</div><p id="no-results" hidden>Kein passendes Thema gefunden. Versuche es mit „Karten“, „Route“ oder „GPX“.</p></div></section>'
page('/hilfe/','Hilfe & erste Schritte','Einfach erklärte Hilfe zu OnPath: offline planen, Touren ändern, Orte suchen und GPX-Dateien nutzen.',helpbody,'/hilfe/')

article('/wandern/','Zu Fuß unterwegs','Zeit für deinen Weg.','Du musst nicht jeden Weg kennen, um eine eigene Wanderung zu planen. OnPath hilft dir, aus einem Ziel eine Strecke zu machen.',[
('Du wählst das Ziel. OnPath verbindet die Wege.','<p>Suche zuerst dein Ziel, etwa eine Hütte oder einen Ort. Ergänze bei Bedarf einen Stopp. OnPath verbindet die Punkte über Wege. Du siehst die Entfernung, die Steigungen und die ungefähre Dauer. Wähle die Schwierigkeit passend zu deiner Erfahrung. OnPath verwendet bei der Planung keine als schwieriger eingestuften Wege als eingestellt und keine Klettersteige.</p>'+notice('Mit Augenmaß planen','Die Einstufung hängt von den Kartendaten ab. Wetter, Wegzustand und deine Erfahrung bleiben entscheidend.')),
('Noch zur Hütte – oder früher zurück','<p>Ein guter Wandertag braucht keinen starren Plan. Baue einen Abstecher ein oder ändere das Ziel. Deine Aufzeichnung läuft weiter, während du den restlichen Weg anpasst. Mit vorbereiteten Karten geht das auch ohne Empfang.</p>'),
('Eine Zeitangabe, die sich anpasst','<p>Die erste Schätzung orientiert sich an deiner eingestellten Fitness. Nach etwa 15 Minuten und einem Kilometer berücksichtigt OnPath dein tatsächliches Tempo auf dieser Tour – getrennt nach bergauf, eben und bergab. Pausen werden dabei herausgerechnet.</p>'),
('Weniger aufs Display schauen','<p>Wo du falsch abbiegen könntest, vibriert das Handy: einmal für links, zweimal für rechts. Auf dem Sperrbildschirm findest du die nächste Abzweigung und die Ankunftszeit. Dazu kommen kurze Sprachansagen; du schaltest sie unter Einstellungen → Navigation ein oder aus.</p>'+button('/hilfe/erste-schritte/','Die erste Tour vorbereiten'))])
article('/radfahren/','Mit dem Rad unterwegs','Eine Runde, wie du sie magst.','Am Fluss entlang, durch die Stadt oder über Schotter: Wähle dein Rad und plane deinen Weg.',[
('Das passende Rad auswählen','<p>Fahrrad, Gravelbike, E-Bike, MTB und E-MTB stehen zur Auswahl. Die gewählte Aktivität beeinflusst, welche Wege OnPath bei der Planung bevorzugt. In den Routendetails siehst du Untergrund und Wegarten.</p>'),
('Vorher wissen, was auf der Strecke liegt','<p>Hinweise können dich auf Treppen, steile Abschnitte, Schiebestellen oder eine Fähre aufmerksam machen. Prüfe bei Fähren vorher die Betriebszeiten. Kartendaten beschreiben die Strecke, können aber keine tagesaktuellen Sperrungen garantieren.</p>'),
('Touren von Verein oder Tourenportal','<p>Du hast von deinem Radverein oder aus einem Tourenportal eine GPX-Datei bekommen? Öffne sie in OnPath und nimm die Strecke mit aufs Rad. Ein OnPath-Konto ist dafür nicht erforderlich.</p><p>Wer eine eigene Tour vorbereitet, kann die Strecke als GPX mitnehmen und weitergeben. Das ist auch bei einer gemeinsamen Ausfahrt praktisch. OnPath selbst ist auf Planung und Navigation ausgerichtet; eine Gruppenverwaltung gibt es nicht.</p>'),
('Unterwegs einen Abstecher einbauen','<p>Für eigene Pläne kannst du den weiteren Weg ändern, ohne die Aufzeichnung zu stoppen. Halte dafür an, halte „Planen“ gedrückt, passe den Plan an und fahre weiter. Eine importierte GPX-Datei machst du mit „Als Plan übernehmen“ zu einem eigenen Plan.</p>'+button('/hilfe/gpx/','GPX-Dateien nutzen'))])
article('/idee/','Persönlich entwickelt','Warum ich OnPath baue.','Ich bin gern draußen unterwegs – und wollte eine App, die das Planen und Ändern einer Tour leicht macht.',[
('Wer ich bin','<img src="/assets/christian.webp" alt="Christian Neuhaus beim Wandern in den Bergen" class="me" width="400" height="400"><p>Ich bin Christian Neuhaus und ein bisschen ein Nerd: Seit über 30 Jahren lebe und arbeite ich mit IT. Ich probiere gern Neues aus, baue kleine Geräte mit Sensoren und Kameras und zeige Kindern, wie Programmieren geht.</p><p>Am liebsten bin ich aber draußen – zu Fuß in den Bergen oder mit dem Rad. Bei OnPath kommt beides zusammen.</p><p class="me-link">Mehr über meinen IT-Hintergrund und meine weiteren Projekte findest du auf <a href="https://44-2.de/">44-2.de</a>.</p>'),
('Aus eigenen Touren entstanden','<p>Komoot habe ich viele Jahre gern genutzt. Unterwegs haben mich aber immer wieder dieselben Dinge gestört: die Route auf dem Handy ändern, ohne Netz neu planen, nach einer Pause einfach weitergehen. Einmal änderte sich mein Plan sogar in der Hosentasche.</p><p>OnPath ist mein Versuch, das einfacher zu lösen. Im Mittelpunkt steht dein Weg – ohne Profil, Feed oder Ranglisten.</p>'),
('Robust heißt: keine Überraschungen','<p>Eine neue Route gibt es nur nach Rückfrage. Zum Ändern wechselst du bewusst in die Planung. Jeder aufgezeichnete Punkt wird sofort gespeichert. So bringt ein falscher Tipp oder ein Funkloch den Tag nicht durcheinander.</p><p>Das ist der Anspruch. OnPath ist noch jung und bisher vor allem von mir getestet. Ob es auf deinem Handy und deinen Wegen taugt, zeigen weitere Tests.</p>'),
('Von der Idee zur Umsetzung','<p>Ohne Empfang umplanen, ohne Konto auskommen, Touren selbst behalten: Wie OnPath dafür gebaut ist.</p><p><a class="text-link" href="/unter-der-haube/">So funktioniert OnPath · Englisch →</a></p>'),
('Mit KI gebaut, auf Touren geprüft','<p>KI unterstützt mich beim Programmieren und Prüfen von OnPath. So kann ich das Projekt als einzelner Entwickler umsetzen.</p><p>Auf meinen Wanderungen und Radtouren probiere ich aus, was im Alltag funktioniert. Daraus entstehen die nächsten Verbesserungen: Was muss unterwegs einfach klappen? Wo darf die App nicht stören?</p>'),
('Offen und fair','<p>Der Bauplan der App ist öffentlich („Open Source“): Jeder kann nachsehen, wie sie arbeitet, und mithelfen. Die Karten kommen aus dem Gemeinschaftsprojekt OpenStreetMap.</p><p>Planen, navigieren, aufzeichnen und Browser und Handy verbinden bleiben kostenlos und ohne Konto. Spätere Zusatzangebote sollen die Kosten decken, meine Arbeit vergüten und einen Teil spenden. Wie sich das verteilt, soll offen sichtbar sein. <a href="/ausblick/">Mehr zur Finanzierung</a>.</p>'+button(GITHUB,'Das Projekt auf GitHub ansehen'))])
article('/ausblick/','Heute & als Nächstes','OnPath wächst mit deinen Touren.','Was du heute ausprobieren kannst – und was für später gedacht ist.',[
('Heute: die Android-App','<p><span class="tag">Als Testversion verfügbar</span></p><p>Eigene Wege planen, sich führen lassen, unterwegs umplanen und Touren speichern. Geladene Gebiete funktionieren auch ohne Netz. Orte aus Google Maps und vorhandene Tourdateien lassen sich übernehmen. Die Oberfläche ist Deutsch oder Englisch.</p><p>Die Testversion ist kostenlos. Aktuell läuft der geschlossene Test bei Google Play. Danach folgt der öffentliche Start. <a href="/ausprobieren/">So machst du beim Test mit →</a></p>'),
('Neu: am Computer planen','<p><span class="tag">Im Browser verfügbar</span></p><p>Auf <a href="https://plan.onpath.earth/">plan.onpath.earth</a> planst du deine Tour auf einer großen Karte – kostenlos, ohne Konto und ohne Installation. Die Routen sind dieselben wie in der App. Mit „3D“ siehst du die Strecke im Gelände und fliegst sie mit „▶ Abfliegen“ ab. Danach hältst du die Handykamera auf den QR-Code, und der Plan ist auf dem Handy.</p>'),
('Neu: Sprachansagen','<p><span class="tag">In der App</span></p><p>Abbiegehinweise hören, ohne aufs Display zu schauen: OnPath sagt kurz und rechtzeitig an, wo es langgeht – nur dort, wo du dich vertun könntest. Die Stimme kommt vom Handy selbst und braucht kein Netz.</p>'),
('Neu: Browser und Handy verbinden','<p><span class="tag">Verfügbar</span></p><p>Einmal mit der OnPath-App den Code auf dem Computerbildschirm scannen: Danach sind deine geplanten Touren auf beiden Geräten – verschlüsselt und ohne OnPath-Konto. Die Verbindung lässt sich jederzeit wieder trennen. <a href="/hilfe/route-planen/#koppeln">So verbindest du →</a></p>'),
('Neu: Standort teilen','<p><span class="tag">In der App</span></p><p>Unterwegs schickst du einen Link, und wer ihn öffnet, sieht im Browser, wo du gerade bist – zum Beispiel die Familie zu Hause. Verschlüsselt, nur in eine Richtung und nur, solange du teilst. <a href="/hilfe/standort-teilen/">So teilst du deinen Standort →</a></p>'),
('Neu: unsere eigene Ortssuche','<p><span class="tag">In App und Planer</span></p><p>Orte, Hütten, Bahnhöfe und Adressen findest du jetzt über unsere eigene Suche. Sie versteht Tippfehler und Wörter wie „Hütte“ oder „Seilbahn“, und online hilft auch ein Land dahinter, etwa „Santo Antão Kap Verde“. Wir können sie selbst pflegen und hoffen, dass sie so mit der Zeit immer besser wird. In geladenen Gebieten sucht dein Handy weiterhin auch ohne Netz. <a href="/hilfe/orte/">So findest du Orte →</a></p>'),
('Neu: mehr Orte auf der Karte','<p><span class="tag">In App und Planer</span></p><p>Fähranleger, Straßenbahnhaltestellen, Klettersteige und Rettungspunkte bekommen eigene Zeichen. Dazu kommen mehr Lifte, Standseilbahnen, Aussichtstürme und Trinkwasserstellen, und die Suche findet mehr Almen. Die neuen Orte erscheinen nach und nach, Gebiet für Gebiet.</p>'),
('Neu: Namen wie vor Ort','<p><span class="tag">In App und Planer</span></p><p>Hütten, Lifte und Orte stehen auf der Karte mit dem Namen, den du auf dem Schild liest, zum Beispiel „Rifugio Boé“, und klein darunter in deiner Sprache. Die Suche findet beide. Auch das kommt nach und nach, Gebiet für Gebiet.</p>'),
('Der Kern bleibt frei','<p>Die wichtigsten Funktionen bleiben kostenlos nutzbar und brauchen kein OnPath-Konto: Routen auf dem Handy planen, navigieren, aufzeichnen, mit geladenen Karten offline umplanen und Browser und Handy verbinden. OnPath ist Open Source. Der App-Code ist öffentlich, und deine Touren kannst du als Dateien sichern und in anderen Apps nutzen.</p>'),
('Spätere Beiträge: Kosten, Arbeit und Spende','<p>Karten bereitzustellen und die App weiterzuentwickeln kostet Geld und Zeit. Spätere kostenpflichtige Zusatzangebote sollen das Projekt tragen. Ein solches Extra kann zum Beispiel ein Konto sein, das deine Touren sichert. Das Verbinden von Browser und Handy bleibt kostenlos und ohne Konto.</p><ul><li>Ein Teil soll die laufenden Kosten decken, zum Beispiel für Kartenbereitstellung und Betrieb.</li><li>Ein Teil soll meine Entwicklungsarbeit vergüten.</li><li>Ein Teil soll an eine Hilfsorganisation gespendet werden.</li></ul><p>OnPath ist nicht als gewinnorientiertes Geschäftsmodell gedacht. Es soll sich fair tragen und zugleich etwas weitergeben.</p>'),
('Die Aufteilung soll nachvollziehbar sein','<p>Vorgesehen ist eine offene Übersicht: Einnahmen, Gebühren, Betriebskosten, mein Anteil und die tatsächlich geleisteten Spenden. So soll sichtbar werden, wohin das Geld geht.</p><p>Preise, Anteile, Hilfsorganisation, genauer Leistungsumfang und Zahlungsweg stehen noch nicht fest. Es gibt hier noch kein bestellbares Bezahlangebot.</p>')])
# Closed test on Google Play: group → web opt-in → install. Links from the owner (Play Console, 2026-12-12).
TESTER_GROUP_URL='https://groups.google.com/g/onpath---mitmachen--testen'
PLAY_OPTIN_URL='https://play.google.com/apps/testing/com.onpath.app'
PLAY_URL='https://play.google.com/store/apps/details?id=com.onpath.app'
def tester_link(key,lang):
    url={'group':TESTER_GROUP_URL,'optin':PLAY_OPTIN_URL,'play':PLAY_URL}[key]
    return url+('&' if '?' in url else '?')+'hl='+lang
TESTER={'de':dict(
 eye='Kostenloser Betatest für Android',title='OnPath für Android testen',
 lead='OnPath ist im geschlossenen Betatest bei Google Play. Mitmachen kann jeder.',
 reassurance='Deine Touren und dein Standort bleiben auf deinem Handy, solange du sie nicht selbst teilst. Andere Mitglieder der Testgruppe sehen deine E-Mail-Adresse nicht.',
 steps_label='In zwei Schritten zur App',
 check='<strong>Wichtig:</strong> Nutze für beide Schritte genau die E-Mail-Adresse, mit der du im Play Store Apps installierst. Du siehst sie, wenn du im Play Store oben rechts auf dein Profilbild tippst.',
 steps=[
  ('Testgruppe beitreten','Melde dich dort mit dieser E-Mail-Adresse an. Tippe auf „Gruppe beitreten“ und komm dann hierher zurück.','group','Testgruppe öffnen'),
  ('Teilnahme bestätigen und installieren','Bestätige deine Teilnahme auf der Google-Seite. Tippe danach auf „download it on Google Play“ (im Bild rot markiert) und installiere OnPath.','optin','Teilnahme bestätigen')],
 guide_link='Schritt für Schritt',guide_sub='Mit einem Bild zu jedem Schritt',guide_url='/ausprobieren/anleitung/',
 shot_alt='Google-Play-Seite nach der Bestätigung: „You are a tester.“, darunter der markierte Link „download it on Google Play“.',
 direct='Seite geschlossen oder Link nicht mehr sichtbar?',direct_link='OnPath direkt bei Google Play öffnen',
 stay='Bleibe bitte mindestens 14 Tage durchgehend für den Test angemeldet und probiere OnPath in dieser Zeit aus. Was gut klappt und was unklar ist, erzähl mir an <a href="mailto:info@onpath.earth">info@onpath.earth</a>.',
 switch_h='OnPath bisher außerhalb von Google Play installiert?',
 switch='<p><b>„OnPath Test“ wird neben der Google-Play-App installiert.</b> Deine Touren bleiben in der jeweiligen App; du musst die Test-App nicht deinstallieren.</p><p><strong>Bei älteren OnPath-Versionen kann ein Wechsel nötig sein.</strong> Falls Google Play wegen einer bereits installierten Version nicht installieren kann, sichere zuerst deine Touren:</p><ol><li>Öffne in der alten App Einstellungen › Sicherung &amp; Browser und tippe auf „Jetzt alles sichern“.</li><li>Deinstalliere die alte App. Installiere OnPath anschließend wie oben beschrieben aus Google Play.</li><li>Tippe beim ersten Start auf „Wiederherstellen“.</li><li>Verbinde Browser und Handy neu. Die Karten lädt OnPath von selbst.</li></ol>',
 after_link='Deine erste Tour mit OnPath',after_url='/hilfe/erste-schritte/',
 caution='Beginne mit einer kurzen, bekannten Strecke. Für lange oder abgelegene Touren nutze OnPath vorerst nur ergänzend zu einer bewährten Navigation.',
 trust='Kostenlos · Ohne OnPath-Konto · Ohne Werbung',
 more_h='Gut zu wissen',
 before_h='Kosten, Konto und deine Daten',
 before=['Der Test ist kostenlos und unverbindlich. Du kannst die App jederzeit wieder deinstallieren.',
 'Du brauchst kein OnPath-Konto. Für die Testgruppe und Google Play nutzt du dein Google-Konto; OnPath speichert es nicht. Deine E-Mail-Adresse in der Testgruppe sieht nur Christian.',
 'Touren und Standort bleiben auf deinem Handy, außer du teilst sie bewusst mit Freunden oder deinem Browser. <a href="/datenschutz/">Datenschutz</a>',
 'OnPath ist Open Source. Der Quellcode ist öffentlich: <a href="'+GITHUB+'">Quellcode auf GitHub</a>.'],
 faq=[
  ('Google Play sagt „App nicht verfügbar“?','Dann gehört die Testgruppe meist zu einer anderen E-Mail-Adresse als dein Play Store. Tippe im Play Store oben rechts auf dein Profilbild. Mit genau dieser Adresse trittst du der Testgruppe bei und bestätigst deine Teilnahme. Nach ein paar Minuten kannst du OnPath installieren. Hilft das nicht, schreib mir an <a href="mailto:info@onpath.earth">info@onpath.earth</a>.'),
  ('Gibt es OnPath auch für das iPhone?','Derzeit gibt es OnPath nur für Android. Den <a href="https://plan.onpath.earth/">Routenplaner im Browser</a> kannst du unabhängig davon nutzen.'),
  ('Kann ich ohne Testgruppe etwas ausprobieren?','Ja. Den <a href="https://plan.onpath.earth/">Routenplaner im Browser</a> kannst du ohne Konto und ohne Installation ausprobieren.'),
  ('Wie gebe ich Rückmeldung?','Schreib mir an <a href="mailto:info@onpath.earth">info@onpath.earth</a>. Sag kurz, was du machen wolltest, was passiert ist und was du erwartet hast. Handymodell und App-Version helfen bei Fehlern. Auch eine unklare Anleitung ist eine hilfreiche Rückmeldung.')],
 thanks='Danke fürs Mitmachen. Mit deinen Erfahrungen hilfst du, OnPath weiterzuentwickeln.'),
'en':dict(
 eye='Free Android beta test',title='Test OnPath for Android',
 lead='OnPath is in a closed beta test on Google Play. Anyone can join.',
 reassurance='Your tours and location stay on your phone unless you choose to share them. Other test group members cannot see your email address.',
 steps_label='Two steps to get the app',
 check='<strong>Important:</strong> For both steps, use exactly the email address you install apps with in the Play Store. To see it, tap your profile picture at the top right of the Play Store.',
 steps=[
  ('Join the test group','Sign in there with this email address. Tap “Join group”, then come back here.','group','Open the test group'),
  ('Confirm and install','Confirm your participation on the Google page. Then tap “download it on Google Play” (outlined in red in the image) and install OnPath.','optin','Confirm participation')],
 guide_link='Step by step',guide_sub='With a picture for every step',guide_url='/try/guide/',
 shot_alt='Google Play page after confirming: “You are a tester.”, with the link “download it on Google Play” marked below.',
 direct='Closed the page or cannot see the link?',direct_link='Open OnPath directly on Google Play',
 stay='Please stay opted in to the test for at least 14 consecutive days and try OnPath during that time. Tell me what works well and what is unclear at <a href="mailto:info@onpath.earth">info@onpath.earth</a>.',
 switch_h='Installed OnPath outside Google Play?',
 switch='<p><b>“OnPath Test” installs alongside the Google Play app.</b> Your tours stay in each app; you do not need to uninstall the test app.</p><p><strong>Older OnPath versions may need to be replaced.</strong> If Google Play cannot install because an older version is already present, back up your tours first:</p><ol><li>In the old app, open Settings › Backup &amp; browser and tap “Back up everything now”.</li><li>Uninstall the old app. Then install OnPath from Google Play as described above.</li><li>On first start, tap “Restore”.</li><li>Connect your browser and phone again. OnPath downloads the maps itself.</li></ol>',
 after_link='Your first route with OnPath',after_url='/help/getting-started/',
 caution='Start with a short route you know. For long or remote outings, use OnPath alongside an established navigation tool for now.',
 trust='Free · No OnPath account · No ads',
 more_h='Good to know',
 before_h='Costs, accounts and your data',
 before=['The test is free and without obligation. You can uninstall the app at any time.',
 'You do not need an OnPath account. Use your Google account for the test group and Google Play; OnPath does not store it. Only Christian sees your email address in the test group.',
 'Tours and location stay on your phone unless you choose to share them with friends or your browser. <a href="/privacy/">Privacy</a>',
 'OnPath is open source. Its code is public: <a href="'+GITHUB+'">Source code on GitHub</a>.'],
 faq=[
  ('Google Play says “App not available”?','The test group is then usually linked to a different email address than your Play Store. Tap your profile picture at the top right of the Play Store. Join the test group and confirm your participation with exactly that address. After a few minutes you can install OnPath. If that does not help, email me at <a href="mailto:info@onpath.earth">info@onpath.earth</a>.'),
  ('Is OnPath available for iPhone?','OnPath is currently available only for Android. You can still use the <a href="https://plan.onpath.earth/">route planner in your browser</a>.'),
  ('Can I try anything without the test group?','Yes. You can try the <a href="https://plan.onpath.earth/">route planner in your browser</a> without an account or installation.'),
  ('How do I send feedback?','Email me at <a href="mailto:info@onpath.earth">info@onpath.earth</a>. Briefly say what you wanted to do, what happened and what you expected. Your phone model and app version help with bugs. An unclear instruction is useful feedback too.')],
 thanks='Thank you for taking part. Your experience helps make OnPath better.')}
def tester_page(lang='de'):
    T=TESTER[lang]
    steps='<ol class="tester-steps" id="mitmachen" role="list">'+''.join(
        '<li><span class="step-no" aria-hidden="true">'+str(i+1)+'</span><div><h2>'+title+'</h2><p>'+text+'</p><a class="button" href="'+tester_link(key,lang)+'">'+label+'</a>'
        +(('<figure class="tester-shot"><img src="/assets/tester/play-tester-link.webp" width="1035" height="881" loading="lazy" alt="'+T['shot_alt']+'"></figure><p class="tester-direct">'+T['direct']+' <a href="'+tester_link('play',lang)+'">'+T['direct_link']+'</a></p>') if key=='optin' else '')
        +'</div></li>'
        for i,(title,text,key,label) in enumerate(T['steps']))+'</ol><p class="tester-stay">'+T['stay']+'</p>'
    switch='<details class="tester-switch"><summary>'+T['switch_h']+'</summary>'+T['switch']+'</details>'
    after='<div class="tester-after"><a class="text-link" href="'+T['after_url']+'">'+T['after_link']+'</a><p>'+T['caution']+'</p></div>'
    trust='<details><summary>'+T['before_h']+'</summary>'+''.join('<p>'+text+'</p>' for text in T['before'])+'</details>'
    faq=''.join('<details><summary>'+question+'</summary><p>'+answer+'</p></details>' for question,answer in T['faq'])
    more='<section class="tester-faq" aria-labelledby="tester-more-title"><h2 id="tester-more-title">'+T['more_h']+'</h2>'+trust+faq+'</section>'
    hero='<section class="page-hero tester-hero"><div class="wrap tester"><p class="eyebrow">'+T['eye']+'</p><h1>'+T['title']+'</h1><p class="lead">'+T['lead']+'</p><div class="tester-reassurance"><p class="tester-trust">'+T['trust']+'</p><p>'+T['reassurance']+'</p></div></div></section>'
    return hero+'<section class="section tester-section"><div class="wrap tester"><section aria-label="'+T['steps_label']+'"><p class="tester-check">'+T['check']+'</p><a class="tester-guide-card" href="'+T['guide_url']+'"><span class="guide-icon">'+icon('steps')+'</span><span><strong>'+T['guide_link']+'</strong><small>'+T['guide_sub']+'</small></span>'+icon('arrow')+'</a>'+steps+'</section>'+switch+after+more+'<p class="tester-thanks">'+T['thanks']+'</p></div></section>'
from architecture_content import architecture_page, TITLE as ARCH_TITLE
page('/unter-der-haube/',*ARCH_TITLE,architecture_page('de'))
page('/ausprobieren/','Für Android testen','Im geschlossenen Test bei Google Play: in zwei Schritten OnPath auf deinem Android-Handy testen.',tester_page('de'))
article('/projekt/','Projektinformationen','Offen entwickelt. Klar beschrieben.','OnPath ist ein unabhängiges Projekt von Christian Neuhaus.',[
('Stand dieser Seite','<p>Stand: 28. Dezember 2026, abgeglichen mit der App-Version 0.18.25 und dem Planer auf plan.onpath.earth.</p><p>Aktuell läuft der geschlossene Test bei Google Play: <a href="/ausprobieren/">So machst du mit</a>.</p>'),
('Vom ersten Test zum öffentlichen Start','<p><b>Persönliche Einladungen – abgeschlossen.</b> Einzelne Wanderer und Radfahrer haben OnPath mit persönlicher Einladung getestet.</p><p><b>Geschlossene Testgruppe – jetzt.</b> Eine größere Gruppe testet OnPath über Google Play. <a href="/ausprobieren/">So machst du mit</a>.</p><p><b>Öffentlicher Start – später.</b> Nach den Tests soll OnPath regulär über Google Play verfügbar werden. Die Testgruppe ist dann nicht mehr nötig.</p>'),
('Bildnachweis','<p>Foto auf der Startseite: Christian Neuhaus, bei Vellau (Südtirol). Porträt: Christian Neuhaus, privat. Keine KI-generierten Fotos.</p><p>Die Bildschirmbilder sind echte Aufnahmen der App (mit simulierter Fahrt) und des Planers.</p>'),
('Quellcode und Karten','<p>Wie App, Planer und Karten zusammenspielen, zeigt die Seite <a href="/unter-der-haube/">Under the hood</a> (auf Englisch).</p><p><a href="'+GITHUB+'">OnPath auf GitHub</a> · Apache 2.0. Karten und Suche: <a href="https://www.openstreetmap.org/copyright">© OpenStreetMap-Mitwirkende</a>, Daten unter ODbL; Orte der Suche auch von der Overture Maps Foundation. <a href="https://github.com/happychriss/OnPath/blob/main/DATA-LICENSE.md">Wie wir daraus Karten und Suchindex bauen</a>, steht offen auf GitHub; die Dateien geben wir auf Anfrage heraus. Kartenschema: <a href="https://openmaptiles.org/">© OpenMapTiles</a>. Routenberechnung: <a href="https://github.com/abrensch/brouter">BRouter</a>.</p>'),
('Höhendaten','<p>Gelände, Höhenlinien und Schummerung in App und Planer kommen aus <a href="https://registry.opendata.aws/terrain-tiles/">Terrain Tiles</a> (Mapzen/Tilezen, AWS Open Data). Die Quellen mit ihren vorgeschriebenen Nachweisen, im Originalwortlaut:</p><ul class="credit-list"><li>ArcticDEM terrain data DEM(s) were created from DigitalGlobe, Inc., imagery and funded under National Science Foundation awards 1043681, 1559691, and 1542736</li><li>Australia terrain data © Commonwealth of Australia (Geoscience Australia) 2017</li><li>Austria terrain data © offene Daten Österreichs – Digitales Geländemodell (DGM) Österreich</li><li>Canada terrain data contains information licensed under the Open Government Licence – Canada</li><li>Europe terrain data produced using Copernicus data and information funded by the European Union - EU-DEM layers</li><li>Global ETOPO1 terrain data U.S. National Oceanic and Atmospheric Administration</li><li>Mexico terrain data source: INEGI, Continental relief, 2016</li><li>New Zealand terrain data Copyright 2011 Crown copyright (c) Land Information New Zealand and the New Zealand Government (All rights reserved)</li><li>Norway terrain data © Kartverket</li><li>United Kingdom terrain data © Environment Agency copyright and/or database right 2015. All rights reserved</li><li>United States 3DEP (formerly NED) and global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey</li></ul>'),
('Unabhängigkeit','<p>OnPath ist nicht mit Komoot oder Google verbunden. Genannte Namen gehören den jeweiligen Rechteinhabern.</p>')])
page('/404/','Seite nicht gefunden','Hier geht es zurück zur Übersicht.',ph('Seite nicht gefunden','Hier geht der Weg nicht weiter.','Die gesuchte Seite gibt es hier nicht.')+'<section class="section"><div class="wrap actions">'+button('/','Zur Startseite')+button('/hilfe/','Zur Hilfe',True)+'</div></section>')


from legal_content import DE_LEGAL, DE_PRIVACY
article('/impressum/','Anbieterangaben','Impressum','Anbieter und Kontakt für OnPath.',DE_LEGAL)
article('/datenschutz/','Deine Daten','Datenschutzhinweise','Website und Android-App: verständlich getrennt erklärt.',DE_PRIVACY)
# Step-by-step guide for joining the closed test (linked from the tester page).
GUIDE={'de':dict(
 eye='Testversion für Android',title='Anmeldung zum Test – Schritt für Schritt',
 lead='So kommst du in die Testgruppe und zur App. Das dauert etwa fünf Minuten.',
 note='Diese Anmeldung gibt es nur, solange OnPath im geschlossenen Test ist. Den Ablauf hat sich Google ausgedacht, nicht ich. Später installierst du OnPath ganz normal aus dem Play Store. Danke schon jetzt, dass du dir die Zeit nimmst!',
 key='<strong>Das Wichtigste:</strong> Play Store = Testgruppe = Testseite. Nutze überall dieselbe E-Mail-Adresse, dann gibt Google Play OnPath für dich frei.',
 steps=[
  ('E-Mail-Adresse im Play Store nachsehen','Öffne auf deinem Handy den Play Store und tippe oben rechts auf dein Profilbild. Oben im Fenster steht deine E-Mail-Adresse. Diese Adresse nutzt du in allen weiteren Schritten.',None,
   [('play-profilbild.webp',1080,170,'Play Store oben: rechts das Profilbild, rot eingekreist.'),('play-konto.webp',1080,375,'Kontofenster im Play Store: unter dem Namen die E-Mail-Adresse, rot eingerahmt.')]),
  ('Testgruppe öffnen und Adresse vergleichen','Öffne die Testgruppe. Oben rechts siehst du das Profilbild des Kontos, mit dem du hier angemeldet bist. Tippe darauf: Die E-Mail-Adresse muss genau die aus dem Play Store sein (Schritt 1).','group',
   [('gruppe-konto.webp',1080,378,'Testgruppe im Browser: oben rechts das Profilbild, rot eingekreist.')]),
  ('Gruppe beitreten','Tippe auf „Gruppe beitreten“. Danach bist du in der Testgruppe.',None,
   [('gruppe-beitreten.webp',1080,378,'Testgruppe im Browser: der Knopf „Gruppe beitreten“, rot eingerahmt.')]),
  ('Teilnahme bestätigen','Öffne die Testseite von Google Play. Tippe oben rechts auf dein Profilbild, um zu sehen, mit welcher E-Mail-Adresse du hier angemeldet bist. Ist es die aus Schritt 1, tippe auf „Become a tester“.','optin',
   [('play-optin.webp',1080,1339,'Google-Play-Testseite: oben rechts das Profilbild, unten der Knopf „Become a tester“, beides rot eingekreist.')]),
  ('OnPath installieren','Tippe auf „download it on Google Play“ (im Bild rot markiert) und installiere OnPath.',None,
   [('play-tester.webp',1080,984,'Google-Play-Seite nach der Bestätigung: „You are a tester.“, darunter der rot eingerahmte Link „download it on Google Play“.')])],
 switch_h='Andere Adresse? So wechselst du das Konto',
 switch='<ol><li>Tippe oben rechts auf das Profilbild.</li><li>Tippe in der Liste auf die E-Mail-Adresse aus dem Play Store.</li><li>Steht sie nicht in der Liste, tippe auf „Weiteres Konto hinzufügen“ und melde dich mit ihr an.</li></ol><p>Fragt Google gleich nach einer Anmeldung, melde dich direkt mit dieser Adresse an.</p>',
 btn={'group':'Testgruppe öffnen','optin':'Teilnahme bestätigen'},
 na_h='Google Play sagt „App nicht verfügbar“?',
 na='<p>Dann gehört die Testgruppe meist zu einer anderen E-Mail-Adresse als dein Play Store. So bekommst du OnPath:</p><ol><li>Sieh im Play Store nach, welche E-Mail-Adresse dort steht (Schritt 1).</li><li>Tritt mit genau dieser Adresse der Testgruppe bei (Schritte 2 und 3).</li><li>Bestätige die Teilnahme mit derselben Adresse (Schritt 4).</li><li>Warte ein paar Minuten und öffne OnPath dann erneut bei Google Play.</li></ol><p>Hilft das nicht, schreib mir an <a href="mailto:info@onpath.earth">info@onpath.earth</a>.</p>',
 back='← Zurück zu „OnPath für Android testen“',back_url='/ausprobieren/'),
'en':dict(
 eye='Android test version',title='Joining the test – step by step',
 lead='How to join the test group and get the app. It takes about five minutes.',
 note='This sign-up is only needed while OnPath is in a closed test. Google came up with the process, not me. Later you will install OnPath from the Play Store like any other app. Thank you in advance for taking the time!',
 key='<strong>The key point:</strong> Play Store = test group = test page. Use the same email address everywhere, and Google Play makes OnPath available to you.',
 steps=[
  ('Check your email address in the Play Store','Open the Play Store on your phone and tap your profile picture at the top right. Your email address is shown at the top of the window. Use this address in all the following steps.',None,
   [('play-profilbild.webp',1080,170,'Top of the Play Store: the profile picture on the right, circled in red.'),('play-konto.webp',1080,375,'Account window in the Play Store: the email address below the name, outlined in red.')]),
  ('Open the test group and compare the address','Open the test group. At the top right you see the profile picture of the account you are signed in with here. Tap it: the email address must be exactly the one from the Play Store (step 1).','group',
   [('gruppe-konto.webp',1080,378,'Test group in the browser: the profile picture at the top right, circled in red.')]),
  ('Join the group','Tap “Join group”. You are now in the test group.',None,
   [('gruppe-beitreten.webp',1080,378,'Test group in the browser: the “Join group” button (German: „Gruppe beitreten“), outlined in red.')]),
  ('Confirm your participation','Open the Google Play test page. Tap your profile picture at the top right to see which email address you are signed in with. If it is the one from step 1, tap “Become a tester”.','optin',
   [('play-optin.webp',1080,1339,'Google Play test page: the profile picture at the top right and the “Become a tester” button below, both circled in red.')]),
  ('Install OnPath','Tap “download it on Google Play” (outlined in red in the image) and install OnPath.',None,
   [('play-tester.webp',1080,984,'Google Play page after confirming: “You are a tester.”, with the link “download it on Google Play” outlined in red below.')])],
 switch_h='Different address? How to switch accounts',
 switch='<ol><li>Tap the profile picture at the top right.</li><li>In the list, tap the email address from the Play Store.</li><li>If it is not in the list, tap “Add another account” and sign in with it.</li></ol><p>If Google asks you to sign in straight away, sign in with this address.</p>',
 btn={'group':'Open the test group','optin':'Confirm participation'},
 na_h='Google Play says “App not available”?',
 na='<p>The test group is then usually linked to a different email address than your Play Store. Here is how to get OnPath:</p><ol><li>Check which email address your Play Store shows (step 1).</li><li>Join the test group with exactly that address (steps 2 and 3).</li><li>Confirm your participation with the same address (step 4).</li><li>Wait a few minutes, then open OnPath on Google Play again.</li></ol><p>If that does not help, email me at <a href="mailto:info@onpath.earth">info@onpath.earth</a>.</p>',
 back='← Back to “Test OnPath for Android”',back_url='/try/')}
def guide_page(lang='de'):
    G=GUIDE[lang]
    def pic(f,w,h,alt):
        return '<figure class="tester-shot"><img src="/assets/tester/'+f+'" width="'+str(w)+'" height="'+str(h)+'" loading="lazy" alt="'+alt+'"></figure>'
    steps='<ol class="tester-steps" role="list">'+''.join(
        '<li><span class="step-no" aria-hidden="true">'+str(i+1)+'</span><div><h2>'+t+'</h2><p>'+text+'</p>'
        +(('<a class="button" href="'+tester_link(key,lang)+'">'+G['btn'][key]+'</a>') if key else '')
        +''.join(pic(*x) for x in pics)+(('<details class="tester-switch"><summary>'+G['switch_h']+'</summary>'+G['switch']+'</details>') if key=='group' else '')+'</div></li>'
        for i,(t,text,key,pics) in enumerate(G['steps']))+'</ol>'
    na='<section class="tester-faq"><h2>'+G['na_h']+'</h2>'+G['na']+'</section>'
    hero='<section class="page-hero tester-hero"><div class="wrap tester"><p class="eyebrow">'+G['eye']+'</p><h1>'+G['title']+'</h1><p class="lead">'+G['lead']+'</p><div class="tester-reassurance"><p>'+G['note']+'</p></div></div></section>'
    return hero+'<section class="section tester-section"><div class="wrap tester"><p class="tester-check">'+G['key']+'</p>'+steps+na+'<p class="tester-guide"><a class="text-link" href="'+G['back_url']+'">'+G['back']+'</a></p></div></section>'
page('/ausprobieren/anleitung/','Anmeldung zum Test','Schritt für Schritt mit Bildern: Testgruppe beitreten, Teilnahme bestätigen und OnPath aus Google Play installieren.',guide_page('de'))
