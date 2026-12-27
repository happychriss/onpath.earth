"""App screens on the help pages – one place to say which picture goes where.

To swap a picture: drop the new PNG (same file name) into the source folder and run
`python3 scripts/help_shots.py <folder with the PNGs>`, then `python3 build.py`.
To add one: add it to IMAGES and to SHOTS, then run the same two commands.

IMAGES: name -> (source PNG German app, source PNG English app or None, German text, English text).
        The text is both the alt text and the caption. Without an English PNG the English pages show
        the German screen and say so.
SHOTS:  language -> (help page slug, section number from 0) -> picture names, shown under that section.
        Inside a section's text, [[shots:name,name]] puts pictures at that place instead (see inline()).
"""
import json
import re
from html import escape
from pathlib import Path

IMAGES = {'leer': ('D01-handy-leerer-plan-de.png',
          'D01-handy-leerer-plan-en.png',
          'Leerer Plan: Unten fragt die Suchkarte „Wohin soll’s gehen?“.',
          'Empty plan: the search card at the bottom asks “Where to?”.'),
 'halten': ('D03-handy-karte-halten-hierhin-de.png',
            'D03-handy-karte-halten-hierhin-en.png',
            'Karte gedrückt halten: Das Menü sagt, was der Punkt wird.',
            'Hold the map: the menu says what the point becomes.'),
 'punkt1': ('D04-handy-start-gesetzt-de.png',
            'D04-handy-start-gesetzt-en.png',
            'Der Start ist gesetzt, jetzt kommt das Ziel.',
            'The start is set, now choose the destination.'),
 'ziel': ('D09-handy-ort-halten-als-zwischenstopp-de.png',
          'D09-handy-ort-halten-als-zwischenstopp-en.png',
          'Einen Ort als Zwischenstopp oder neues Ziel übernehmen.',
          'Use a place as a stop or a new destination.'),
 'fertig': ('D05-handy-route-fertig-los-gehts-de.png',
            'D05-handy-route-fertig-los-gehts-en.png',
            'Der Plan steht: Strecke prüfen und mit „Los geht’s“ starten.',
            'The plan is ready: check the route and tap Let’s go.'),
 'plan': ('D06-handy-plan-wandern-t2-de.png',
          'D06-handy-plan-wandern-t2-en.png',
          'Wandern T2: Zeit, Höhenmeter, Streckenhinweise und Höhenprofil.',
          'Hike T2: time, climbing, route notes and elevation profile.'),
 'ebike': ('K01-handy-plan-ebike-de.png',
           'K01-handy-plan-ebike-en.png',
           'Ein E-Bike-Plan bei Meran: Zeit, Höhenprofil und Schiebestrecke.',
           'An e-bike plan near Meran: time, elevation profile and a pushing section.'),
 'punkteliste': ('D11-handy-punkteliste-de.png',
                 'D11-handy-punkteliste-en.png',
                 'Das Plan-Fenster ganz hochgezogen: Profil und alle Punkte.',
                 'The plan panel pulled up: profile and all points.'),
 'hinweise': ('D07-handy-hinweise-steil-de.png',
              'D07-handy-hinweise-steil-en.png',
              'Die Streckenhinweise zeigen, wo es steil wird.',
              'Route notes show the steep sections.'),
 'navi': ('E01-handy-navigation-gesperrt-de.png',
          'E01-handy-navigation-gesperrt-en.png',
          'Navigation: nächste Abzweigung, Restzeit, Ankunft sowie Anhalten und Planen.',
          'Navigation: next turn, remaining time, arrival, Pause and Plan.'),
 'tourmenue': ('E06-handy-pause-de.png',
               'E06-handy-pause-en.png',
               'Die Tour ist angehalten: weiter, Tour beenden oder planen.',
               'The outing is stopped: resume, end the tour or plan.'),
 'suche': ('F02-handy-suche-einkehr-offline-de.png',
           'F02-handy-suche-einkehr-offline-en.png',
           'Eine Einkehr suchen, auch ohne Netz.',
           'Search for a place to stop, even offline.'),
 'ort': ('F03-handy-pin-karte-einkehr-de.png',
         'F03-handy-pin-karte-einkehr-en.png',
         'Eine Einkehr auf der Karte: hinzufügen oder weitere Möglichkeiten öffnen.',
         'An inn on the map: add it or open more options.'),
 'neue-route': ('F04-handy-neue-route-mit-einkehr-de.png',
                'F04-handy-neue-route-mit-einkehr-en.png',
                'Die angepasste Route mit Einkehr während einer laufenden Tour.',
                'The adjusted route with a stop during a recorded outing.'),
 'zurueck': ('F05-handy-weiter-gehts-de.png',
             'F05-handy-weiter-gehts-en.png',
             'Mit „Weiter geht’s“ zurück in die Navigation.',
             'Return to navigation with “Continue”.'),
 'g-uebernommen': ('J02-handy-ort-aus-google-de.png',
                   'J02-handy-ort-aus-google-en.png',
                   'Aus Google Maps geteilt: der Ort in OnPath.',
                   'Shared from Google Maps: the place in OnPath.'),
 'g-route': ('J03-handy-route-zum-ort-de.png',
             'J03-handy-route-zum-ort-en.png',
             'Der Weg zum übernommenen Ort in OnPath.',
             'The route to the shared place in OnPath.'),
 'ankunft': ('E03-handy-abzweigung-ankunft-de.png',
             'E03-handy-abzweigung-ankunft-en.png',
             'Nächste Abzweigung und geschätzte Ankunft auf einen Blick.',
             'Next turn and estimated arrival at a glance.'),
 'ruhe': ('K02-handy-ruheanzeige-de.png',
          'K02-handy-ruheanzeige-en.png',
          'Ruheanzeige am Rad: Richtung, Entfernung, Restzeit, Ankunft und Höhenmeter.',
          'Cycling rest view: direction, distance, time to go, arrival and climbing.'),
 'beenden': ('H02-handy-tour-beenden-de.png',
             'H02-handy-tour-beenden-en.png',
             'Die Tour bewusst beenden und speichern.',
             'Finish and save the outing.'),
 'fahrt': ('H03-handy-liftfahrt-erkannt-de.png',
           'H03-handy-liftfahrt-erkannt-en.png',
           'Eine erkannte Liftfahrt: Du entscheidest, was zählt.',
           'A detected lift journey: you decide what counts.'),
 'gespeichert': ('H04-handy-gemacht-gerade-gespeichert-de.png',
                 'H04-handy-gemacht-gerade-gespeichert-en.png',
                 'Die abgeschlossene Tour unter „Meine Touren“ → „Gemacht“.',
                 'The completed outing under My tours → Done.'),
 'meine-routen': ('P18-meine-touren-entwurf-de.png',
                  'P18-meine-touren-entwurf-en.png',
                  'Meine Touren → Geplant: oben der Entwurf, darunter die gespeicherten geplanten Touren, am Ende „Kartenbilder © OpenStreetMap“.',
                  'My tours → Planned: the draft on top, the saved planned tours below, the OpenStreetMap credit for the map pictures at the end.'),
 'web-plan': ('B02-web-route-fertig-de.png',
              'B02-web-route-fertig-en.png',
              'Der Browserplaner: Route, Länge, Zeit, Höhenprofil und Punkte. Oben Neu, GPX, Mehrtagestour, Meine Touren, Speichern und Handy verbinden.',
              'The browser planner: route, distance, time, elevation profile and points. At the top: New, GPX, Multi-day tour, My tours, Save and Connect phone.'),
 'web-teilen': ('B06-web-teilen-qr-de.png',
                'B06-web-teilen-qr-en.png',
                '„Teilen“: der QR-Code für die OnPath-App (hier unkenntlich), darunter der Link für deine Begleiter.',
                'Share: the QR code for the OnPath app (blurred here), and below it the link for the people coming with you.'),
 'web-koppeln': ('C02-web-koppel-code-de.png',
                 'C02-web-koppel-code-en.png',
                 '„Handy verbinden“: den Code mit OnPath scannen (hier unkenntlich) und die Prüfziffern vergleichen.',
                 'Connect phone: scan the code with OnPath (blurred here) and compare the check digits.'),
 'web-verbunden': ('C06-web-aufs-handy-sichern-de.png',
                   'C06-web-aufs-handy-sichern-en.png',
                   'Verbunden: Oben steht der Name des Handys mit grünem Punkt, der Plan ist gespeichert.',
                   'Connected: the phone’s name with a green dot at the top, the plan is saved.'),
 'web-leer': ('B01-web-start-leer-de.png',
              'B01-web-start-leer-en.png',
              'Der Browserplaner ohne Plan: „Wohin soll’s gehen?“. Klicke auf die Karte oder ziehe eine GPX-Datei hinein.',
              'The browser planner with no plan yet: “Where to?”. Click the map or drag a GPX file onto it.'),
 'web-abfliegen': ('B05-web-3d-abfliegen-de.png',
                   'B05-web-3d-abfliegen-en.png',
                   'In 3D die Route abfliegen; das Höhenprofil zeigt, wo du gerade bist.',
                   'Fly along the route in 3D; the elevation profile shows where you are.'),
 'web-gpx': ('B17-web-gpx-abweichungen-de.png',
             'B17-web-gpx-abweichungen-en.png',
             'Ein GPX-Track mit dem geplanten Weg: Über das Auge blendest du beide ein und aus, rot ist, wo der Track abweicht. Im Plan steht, wie genau beide zusammenpassen.',
             'A GPX track with the planned route: show or hide each with the eye; red marks where the track leaves the route. The plan says how closely they match.'),
 'web-3d-meran': ('B08-web-3d-route-ueber-meran-de.png',
                  'B08-web-3d-route-ueber-meran-en.png',
                  'Eine Wanderung oberhalb von Algund in 3D, dahinter Meran.',
                  'A hike above Algund in 3D, with Meran behind.'),
 'web-3d-profil': ('B09-web-3d-partschins-grosses-profil-de.png',
                   'B09-web-3d-partschins-grosses-profil-en.png',
                   '3D mit dem großen Höhenprofil und seinen Steigungsfarben.',
                   '3D with the large elevation profile and its gradient colors.'),
 'web-3d-flug': ('B10-web-3d-abfliegen-partschins-de.png',
                 'B10-web-3d-abfliegen-partschins-en.png',
                 'Beim Abfliegen: der Punkt auf der Route und die Stelle im Höhenprofil.',
                 'Flying along: the point on the route and its place in the elevation profile.'),
 'app-koppeln': ('C09-handy-meine-touren-browser-verbinden-de.png',
                 'C09-handy-meine-touren-browser-verbinden-en.png',
                 'In „Meine Touren“ ganz oben auf „Browser verbinden“ tippen.',
                 'In My tours, tap “Connect browser” at the top of the list.'),
 'app-verbunden': ('C05-handy-verbunden-de.png',
                   None,
                   'Browser und Handy sind verbunden.',
                   'Browser and phone are connected.'),
 'app-routen': ('C07-handy-plan-aus-browser-de.png',
                None,
                'Ein gespeicherter Plan aus dem Browser auf dem Handy.',
                'A saved browser plan on the phone.'),
 'app-trennen': ('C08-handy-trennen-de.png',
                 None,
                 'Einstellungen → Browser-Abgleich: die Verbindung trennen.',
                 'Settings → Browser sync: disconnect the devices.'),
 'neustart-hinweis': ('L01-handy-neustart-hinweis-de.png',
                      'L01-handy-neustart-hinweis-en.png',
                      'Nach einem Neustart: Die Aufzeichnung ist gespeichert.',
                      'After a restart: the recording is saved.'),
 'neustart': ('L02-handy-unterbrochene-tour-de.png',
              'L02-handy-unterbrochene-tour-en.png',
              'Eine unterbrochene Tour fortsetzen, speichern oder löschen.',
              'Resume, save or delete an interrupted outing.'),
 'ohne-netz': ('D12-handy-ohne-netz-erklaert-de.png',
               'D12-handy-ohne-netz-erklaert-en.png',
               '„Offline verfügbar“ erklärt, was für die Strecke auf dem Handy liegt.',
               '“Available offline” explains what is downloaded for this route.'),
 't-band': ('D08-handy-t-band-t3-de.png',
            'D08-handy-t-band-t3-en.png',
            'Ein T3-Weg ist gegenüber der gewählten Stufe T2 hervorgehoben.',
            'A T3 path is highlighted against the selected T2 difficulty.'),
 'erreichbar': ('D10-handy-erreichbar-ab-t2-de.png',
                'D10-handy-erreichbar-ab-t2-en.png',
                'OnPath zeigt, ab welcher Schwierigkeit ein gesetzter Punkt erreichbar ist.',
                'OnPath shows which difficulty can reach a selected point.'),
 'hinweise-stimme': ('E07-einstellungen-hinweise-stimme-de.png',
                     'E07-einstellungen-hinweise-stimme-en.png',
                     'Einstellungen → Navigation, „Hinweise entlang der Route“: Hinweise an Abzweigungen, Warnung abseits der Route und automatisch neu planen.',
                     'Settings → Navigation, “Hints along the route”: turn hints, off-route warning and automatic re-planning.'),
 'sicherung': ('L03-einstellungen-sicherung-de.png',
               'L03-einstellungen-sicherung-en.png',
               'Einstellungen → Sicherung: den Ordner für deine Dateien auswählen.',
               'Settings → Backup: choose the folder for your files.'),
 'handy-einrichten': ('A02-handy-einrichten-de.png',
                      'A02-handy-einrichten-en.png',
                      'Das Handy für zuverlässige Aufzeichnung einrichten.',
                      'Set up the phone for reliable recording.'),
 'abseits': ('G01-handy-abseits-der-route-de.png',
             'G01-handy-abseits-der-route-en.png',
             'OnPath zeigt, wenn du abseits der Route bist.',
             'OnPath shows when you are off the route.'),
 'neue-route-frage': ('G02-handy-neue-route-frage-de.png',
                      'G02-handy-neue-route-frage-en.png',
                      '„Original behalten“ oder „Neue Route“: Du entscheidest.',
                      'Keep original or New route: you decide.'),
 'angekommen': ('H01-handy-angekommen-de.png',
                'H01-handy-angekommen-en.png',
                'Am Ziel: weiter aufzeichnen oder die Tour beenden.',
                'At the destination: keep going or end the tour.'),
 'gpx-plan': ('I04-handy-gpx-als-plan-de.png',
              None,
              'Einen importierten GPX-Track als eigenen Plan übernehmen.',
              'Turn an imported GPX track into your own plan.'),
 'web-3d': ('B04-web-3d-gelaende-de.png',
            'B04-web-3d-gelaende-en.png',
            'Die geplante Route im dreidimensionalen Gelände.',
            'The planned route in 3D terrain.'),
 'web-profil': ('B03-web-grosses-profil-de.png',
                'B03-web-grosses-profil-en.png',
                'Das große Höhenprofil im Browser.',
                'The large elevation profile in the browser.'),
 'web-touren': ('B07-web-meine-touren-de.png',
                'B07-web-meine-touren-en.png',
                '„Meine Touren“ im Browser: oben der Entwurf, darunter die gespeicherten Touren.',
                'My tours in the browser: the draft on top, the saved tours below.')}

IMAGES.update({
    'erster-start': ('A05-handy-erster-start-erster-schritt-de.png', None, 'Der erste Start: gleich der erste fehlende Schritt, hier der Standort.', 'The first start: straight to the first missing step, here location access.'),
    'karte-laden': ('D14-handy-kartenfenster-im-hintergrund-laden-de.png', None, 'Die Karte deiner Gegend lädt. Mit „OK“ planst du weiter.', 'The map of your area is loading. Tap “OK” and keep planning.'),
    'zeichen-orange': ('D15-handy-zeichen-oben-rechts-orange-de.png', 'D15-handy-zeichen-oben-rechts-orange-en.png', 'Oben rechts steht, was für die Route gerade lädt.', 'The top right says what is loading for the route.'),
    'zeichen-gruen': (None, 'D16-handy-zeichen-oben-rechts-gruen-en.png', 'Oben rechts: Grün, wenn alles für die Route auf dem Handy ist.', 'Top right: green when everything for the route is on your phone.'),
    'web-routen-folgen': ('B16-web-aktivitaet-wanderrouten-folgen-de.png', 'B16-web-aktivitaet-wanderrouten-folgen-en.png', 'Im Planer bei der Aktivität: „Wanderrouten folgen“ mit Weniger, Standard oder Mehr.', 'In the planner, next to the activity: how closely to follow signed hiking routes.'),
})

IMAGES['mehrtage-handy'] = (
    'M05-handy-reise-tage-de.png',
    'M05-handy-reise-tage-en.png',
    'Die Tage einer Reise auf dem Handy. Ein Tipp auf einen Tag bringt ihn in den Plan; gefahrene Tage haben einen Haken.',
    'The days of a journey on the phone. Tap a day to put it into your plan; days you have done have a tick.',
)

IMAGES.update({
    'rundtour-start': ('N03-handy-rundtour-von-hier-de.png', 'N03-handy-rundtour-von-hier-en.png', 'Auf dem Handy den Startpunkt gedrückt halten und „Rundtouren vorschlagen“ wählen.', 'On your phone, press and hold the start and choose “Suggest round trips”.'),
    'rundtour-wunsch': ('N01-web-rundtour-wunsch-de.png', 'N01-web-rundtour-wunsch-en.png', 'Wünsche im Browserplaner: Aktivität, Zeit oder Länge, Höhenmeter und Vorlieben.', 'Your wishes in the browser planner: activity, time or length, climbing and preferences.'),
    'rundtour-vorschlaege': ('N04-handy-rundtour-kartenreihe-de.png', 'N04-handy-rundtour-kartenreihe-en.png', 'Rundtourvorschläge als Karten. Die ausgewählte Karte zeigt Strecke, Dauer und Aufstieg; der Verlauf erscheint auf der Karte.', 'Round-trip suggestions as cards. The selected card shows distance, duration and climbing, with the route on the map.'),
    'mehrtage-start': ('B11-web-mehrtagestour-planen-de.png', 'B11-web-mehrtagestour-planen-en.png', '„Mehrtagestour planen“ im Browser: zuerst einen GPX-Track laden oder eine gespeicherte Route öffnen.', 'Plan a multi-day tour in the browser: first load a GPX track or open a saved route.'),
    'mehrtage-tage': ('B13-web-tage-festlegen-de.png', 'B13-web-tage-festlegen-en.png', 'Tage und tägliche Grenzen festlegen. Dieses Beispiel zeigt fünf Tage mit höchstens acht Stunden pro Tag.', 'Set the days and daily limits. This example shows five days with a limit of eight hours per day.'),
    'mehrtage-uebersicht': ('B14-web-mehrtagestour-uebersicht-de.png', 'B14-web-mehrtagestour-uebersicht-en.png', 'Beispiel mit fünf Tagen am Meraner Höhenweg. Blau sind festgelegte Übernachtungen, grün das Hotel und grau das noch offene Tagesende. Das Höhenprofil zeigt die Tagesgrenzen.', 'A five-day example on the Meraner Höhenweg. Blue marks chosen overnight stops, green the hotel and gray the day end still open. The elevation profile shows the day boundaries.'),
    'mehrtage-karte': ('M04-handy-reise-in-meine-touren-de.png', 'M04-handy-reise-in-meine-touren-en.png', 'Die Reise liegt in „Meine Touren“ als eine Tour mit der Zahl ihrer Tage.', 'The journey is in My tours as one tour with its number of days.'),
})

IMAGES.update({
    'teilen-knopf': ('O01-handy-tour-bubble-teilen-de.png', 'O01-handy-tour-bubble-teilen-en.png', 'Während der Tour: das Teilen-Zeichen rechts über dem ⚙.', 'During the outing: the share symbol on the right above the ⚙.'),
    'teilen-link': ('O02-handy-standort-teilen-link-de.png', 'O02-handy-standort-teilen-link-en.png', 'Den Link mit einer Nachrichten-App verschicken.', 'Send the link with a messaging app.'),
    'teilen-aktiv': ('O03-handy-teilen-aktiv-de.png', 'O03-handy-teilen-aktiv-en.png', 'Das grüne Zeichen: Dein Standort wird geteilt.', 'The green symbol: your location is being shared.'),
    'teilen-wartet': ('O05-handy-wartet-auf-netz-de.png', 'O05-handy-wartet-auf-netz-en.png', 'Ohne Empfang wartet das Teilen auf Netz und schickt die Punkte später nach.', 'Without reception, sharing waits for the network and sends the points later.'),
    'teilen-seite': ('O04-web-geteilter-standort-de.png', 'O04-web-geteilter-standort-en.png', 'Die Seite im Browser: Weg, letzter Standort, Strecke, Ankunft und Akkustand.', 'The page in the browser: way, last position, distance, arrival and battery level.'),
    'teilen-beendet': ('O06-handy-teilen-beendet-de.png', 'O06-handy-teilen-beendet-en.png', 'In den Tour-Einstellungen (⚙): „Standort teilen“ und der Name auf der Seite.', 'In the tour settings (⚙): “Share location” and the name on the page.'),
})

SHOTS = {'de': {('erste-schritte', 2): ['leer', 'halten', 'ziel', 'fertig'],
        ('erste-schritte', 3): ['navi'],
        ('offline', 0): ['ohne-netz'],
        ('route-planen', 0): ['plan', 'ebike'],
        ('route-planen', 1): ['punkt1', 'ziel', 'punkteliste'],
        ('route-planen', 2): ['hinweise', 'erreichbar'],
        ('unterwegs-aendern', 0): ['navi'],
        ('unterwegs-aendern', 1): ['suche', 'ort', 'neue-route'],
        ('unterwegs-aendern', 2): ['zurueck'],
        ('orte', 0): ['suche'],
        ('orte', 1): ['g-uebernommen', 'g-route'],
        ('orte', 2): ['ort'],
        ('route-planen', 5): ['web-leer', 'web-plan', 'web-abfliegen', 'web-teilen'],
        ('gpx', 3): ['gespeichert', 'meine-routen'],
        ('probleme', 2): ['neustart-hinweis', 'neustart'],
        ('navigation', 0): ['ankunft', 'hinweise-stimme'],
        ('navigation', 3): ['angekommen', 'beenden', 'fahrt'],
        ('erste-schritte', 1): ['erster-start', 'handy-einrichten'],
        ('route-planen', 3): ['t-band'],
        ('unterwegs-aendern', 3): ['abseits', 'neue-route-frage'],
        ('gpx', 1): ['meine-routen'],
        ('gpx', 2): ['gpx-plan'],
        ('navigation', 1): ['ruhe'],
        ('akku-sicherung', 0): ['handy-einrichten'],
        ('akku-sicherung', 3): ['sicherung']},
 'en': {('getting-started', 1): ['leer', 'halten', 'ziel', 'fertig'],
        ('getting-started', 2): ['navi'],
        ('offline', 0): ['ohne-netz'],
        ('planning', 0): ['plan', 'ebike'],
        ('planning', 1): ['punkt1', 'ziel', 'punkteliste'],
        ('planning', 2): ['hinweise', 'erreichbar'],
        ('change-route', 0): ['navi'],
        ('change-route', 1): ['suche', 'ort', 'neue-route'],
        ('change-route', 2): ['zurueck'],
        ('places', 0): ['suche'],
        ('places', 1): ['ort'],
        ('places', 2): ['g-uebernommen', 'g-route'],
        ('planning', 5): ['web-leer', 'web-plan', 'web-abfliegen', 'web-teilen'],
        ('gpx', 2): ['gespeichert', 'meine-routen'],
        ('navigation', 0): ['ankunft', 'hinweise-stimme'],
        ('navigation', 2): ['angekommen', 'beenden', 'fahrt'],
        ('getting-started', 0): ['erster-start', 'handy-einrichten'],
        ('planning', 3): ['t-band'],
        ('gpx', 1): ['gpx-plan'],
        ('navigation', 1): ['ruhe'],
        ('troubleshooting', 3): ['neustart-hinweis', 'neustart'],
        ('battery-backup', 0): ['handy-einrichten'],
        ('battery-backup', 3): ['sicherung']}}

WIDTH, HEIGHT = 540, 1200  # phone screens are stored 540 wide (1080 × 2400 halved); other shapes keep their ratio
WIDE = {'web-plan','web-teilen','web-koppeln','web-3d','web-profil','web-touren','web-verbunden','web-leer','web-abfliegen','web-gpx','web-3d-meran','web-3d-profil','web-3d-flug'}
WIDE.update({'rundtour-wunsch', 'mehrtage-start', 'mehrtage-tage', 'mehrtage-uebersicht'})
WIDE.add('web-routen-folgen')
WIDE_MAX = 1200
TOP = {}  # Current screenshots are shown in full.
SIZES_FILE = Path(__file__).resolve().parent / 'assets' / 'help' / 'sizes.json'


def sizes():
    """Stored picture sizes, written by scripts/help_shots.py ({file: [width, height]})."""
    try:
        return json.loads(SIZES_FILE.read_text())
    except (OSError, ValueError):
        return {}


def files(name):
    """Website files of a picture: (German file, English file). A picture with only one language shows it on both."""
    de_src, en_src, *_ = IMAGES[name]
    de = f'{name}-de.webp' if de_src else f'{name}-en.webp'
    return de, (f'{name}-en.webp' if en_src else de)


def shots_html(lang, slug, index):
    return figures(lang, SHOTS[lang].get((slug, index), []))


def inline(lang, text):
    """Pictures inside a section's text: [[shots:name,name]] becomes a row of pictures at that place."""
    return re.sub(r'\[\[shots:([a-z0-9,-]+)\]\]', lambda m: figures(lang, m.group(1).split(',')), text)


def figures(lang, names):
    if not names:
        return ''
    figs, known = '', sizes()
    for name in names:
        de_src, en_src, de_text, en_text = IMAGES[name]
        if lang == 'de':
            file, text = files(name)[0], de_text + ('' if de_src else ' (englischer Bildschirm)')
        else:
            file, text = files(name)[1], en_text + ('' if en_src else ' (German screen)')
        t = escape(text)
        w, h = known.get(file, (WIDTH, HEIGHT))
        wide = ' class="wide"' if name in WIDE else (' class="part"' if name in TOP else '')
        figs += (f'<figure{wide}><button type="button" class="help-shot-button" data-lightbox aria-haspopup="dialog" aria-label="{escape(("Bild vergrößern" if lang == "de" else "Enlarge picture") + ": " + text)}"><img src="/assets/help/{file}" alt="{t}" width="{w}" height="{h}" '
                 f'loading="lazy" decoding="async"></button><figcaption>{t}</figcaption></figure>')
    return f'<div class="help-shots">{figs}</div>'


ARTICLE_SHOTS = {
 'de': {('/wandern/',0): ['plan'], ('/wandern/',1): ['ort'], ('/wandern/',3): ['navi'], ('/radfahren/',0): ['ebike'], ('/radfahren/',2): ['gpx-plan'], ('/radfahren/',3): ['ruhe'], ('/ausblick/',0): ['plan'], ('/ausblick/',1): ['web-3d'], ('/ausblick/',2): ['hinweise-stimme'], ('/ausblick/',3): ['web-verbunden','app-verbunden'], ('/ausblick/',4): ['teilen-seite']},
 'en': {('/hiking/',0): ['plan'], ('/hiking/',1): ['ort'], ('/hiking/',3): ['navi'], ('/cycling/',0): ['ebike'], ('/cycling/',2): ['gpx-plan'], ('/cycling/',3): ['ruhe'], ('/whats-next/',0): ['plan'], ('/whats-next/',1): ['web-3d'], ('/whats-next/',2): ['hinweise-stimme'], ('/whats-next/',3): ['web-verbunden','app-verbunden'], ('/whats-next/',4): ['teilen-seite']}
}
def article_pictures(lang, path, index):
    return figures(lang, ARTICLE_SHOTS.get(lang, {}).get((path,index), []))

# 0.18.17 (2026-12-03): map loading in the background, the sign top right, the planner's marked-routes setting
for _lang, _off, _plan in (('de', 'offline', 'route-planen'), ('en', 'offline', 'planning')):
    assert (_off, 1) not in SHOTS[_lang] and (_plan, 4) not in SHOTS[_lang]
    SHOTS[_lang][(_off, 1)] = ['karte-laden', 'zeichen-orange', 'zeichen-gruen']
    SHOTS[_lang][(_plan, 4)] = ['web-routen-folgen']

# 0.18.18 (2026-12-04): the box before „Los geht’s“ with its bar, the offline sign in the navigation, privacy by activity
# (pictures from the app's screenshot tests on main: StartBoxProgress*, NavOfflineSign*, PrivacyByAction*, routesMapRows)
IMAGES.update({
    'startbox-laden': ('P18-startbox-laden-de.png', 'P18-startbox-laden-en.png',
                       'Vor dem Start, während die Karten laden: wie weit sie sind, und deine Wahl zwischen Losgehen und Warten.',
                       'Before the start, while the maps load: how far they are, and your choice between going and waiting.'),
    'navi-offline': ('P18-navi-offline-laedt-de.png', 'P18-navi-offline-laedt-en.png',
                     'In der Navigation: das Offline-Zeichen unten links über dem Maßstab, solange Karten laden.',
                     'In the navigation: the offline sign at the bottom left above the scale while maps load.'),
    'datenschutz-app': ('P18-datenschutz-taetigkeit-de.png', 'P18-datenschutz-taetigkeit-en.png',
                        'Einstellungen → Datenschutz: was du tust und welche Daten dafür gebraucht werden.',
                        'Settings → Privacy: what you do and which data it needs.'),
})
for _lang, _off in (('de', 'offline'), ('en', 'offline')):
    SHOTS[_lang][(_off, 1)] = SHOTS[_lang][(_off, 1)] + ['startbox-laden', 'navi-offline']
SHOTS['de'][('offline', 3)] = SHOTS['de'].get(('offline', 3), []) + ['datenschutz-app']
SHOTS['en'][('offline', 2)] = SHOTS['en'].get(('offline', 2), []) + ['datenschutz-app']
