"""Under the hood: architecture and release overview for the technically curious, German and English.
Figures: architecture_figures.py. Detailed, maintained documentation stays in happychriss/OnPath docs/."""
from architecture_figures import FIGURES
G='https://github.com/happychriss/OnPath/blob/main/'
T={
'de':dict(
eye='Für technisch Interessierte',h1='Unter der Haube: So entsteht OnPath',
lead='Wie App, Routenplaner und Karten zusammenspielen – und wie eine Änderung zur neuen Version wird.',
intro='OnPath rechnet Routen auf deinem Handy oder in deinem Browser. Server liefern nur Karten und Routing-Daten und reichen verschlüsselte Pläne weiter. Was immer laufen muss, liegt bei Cloudflare. Google Cloud rechnet nur, wenn ein neues Kartengebiet gebraucht wird. Stand: App-Version 0.18.21.',
h1s='Was läuft wo',p1='Die Pfeile zeigen, wer wen anspricht. Kein Server rechnet eine Route, und keiner sieht eine aufgezeichnete Tour.',
c1='App und Planer tauschen dasselbe aus, nehmen aber verschiedene Wege: Die App spricht den Kartenserver direkt an und lädt Routing-Daten direkt bei brouter.de. Der Browser holt alles über den Planer-Host. Alles bei Cloudflare und Google Cloud gibt es zweimal, für Test und Produktion.',
cards=[('Routen auf dem Gerät','Ein Routing-Server würde laufend kosten, wäre ein Ziel für Missbrauch und ginge offline nicht. So rechnet jedes Gerät selbst, und der Server erfährt nur, welche Kartengebiete gebraucht werden.'),
('Ein Code, zwei Orte','Router, Routing-Profile, Zeitschätzung, Plan-Format und Verschlüsselung sind derselbe Kotlin-Code. Im Browser läuft er über TeaVM als WebAssembly. Ein wöchentlicher Test prüft, dass beide dieselbe Route liefern.'),
('Karten auf Bestellung','Fehlt ein Gebiet, stellt der Kartenserver es in die Warteschlange. Ein Bauauftrag in Google Cloud baut es in wenigen Minuten, danach kommt es für alle aus R2. Bekannte Gebiete kosten nichts mehr.')],
h2s='OnPath und OnPath Test',p2='Aus demselben Code entstehen zwei Apps. „OnPath“ kommt über Google Play und läuft auf der Produktion. „OnPath Test“ kommt über GitHub, ist für Entwickler und läuft auf dem Testserver. Beide passen nebeneinander auf ein Handy.',
c2='Durchgezogen und grün: Produktion. Gestrichelt: Test. Die Fassungen unterscheiden sich nur im Bau-Typ: App-Name, Kennung, Ordner und Server-Adressen. Was noch nicht fertig ist, liegt hinter einem Schalter in den Entwickler-Werkzeugen.',
h3s='Von der Änderung zur neuen Version',p3='Jede Änderung fährt dieselbe Strecke bis zum Hauptstand. Danach fährt die Testlinie von allein. Die Produktionslinie hat eine Schranke, die nur Christian öffnet: erst die Server, dann die Probefahrt, dann die App.',
c3='Erst die Server, dann die App, weil die Server auch ältere Apps weiter bedienen müssen. Auch Unfertiges kommt auf main, versteckt hinter einem Schalter. Nachts, wöchentlich und täglich prüfen automatische Wachen: Ende-zu-Ende-Tests im Android-Emulator, gleiche Routen in App und Browser, Ortssuche erreichbar. Orange: die Namen in GitHub und der Play Console.',
safe=['GitHub meldet sich bei Google ohne gespeicherten Schlüssel an (Workload Identity Federation), nur aus dem OnPath-Repository und nur von main.','Test kann bei Google nichts an der Produktion ändern. Der Bau-Job schreibt nur in den Speicher seiner Umgebung.','Ein Kartengebiet wird erst nach vollständigem Upload sichtbar. Worker und Bau-Job lassen sich mit einem Schritt auf den vorigen Stand zurücksetzen.'],
safeh='Sicher ausrollen',
h4s='Verschlüsselung und Datenschutz',p4='Es gibt keine Konten, keine Werbung, keine Analyse und kein Tracking. Was das Gerät verlässt, ist grob, verschlüsselt oder öffentlich.',
stay=('Bleibt auf dem Gerät',['Aufgezeichnete Tracks und gefahrene Touren','Geplante Touren, Einstellungen, Position','Geladene Karten und Routing-Daten']),
leave=('Verlässt das Gerät',[('Nummern der Kartengebiete','Kartenserver','IP nur als Tages-Prüfsumme'),('Teil einer Routing-Datei','brouter.de','nur grobe Region'),('Suchtext','Photon, Nominatim','Position auf ≈ 3 km gerundet'),('Geplante Touren','Abgleich-Postfach','Ende-zu-Ende verschlüsselt'),('Live-Standort, nur wenn eingeschaltet','Live-Teilen','Ende-zu-Ende verschlüsselt')]),
th=('Was','Wohin','Geschützt durch'),
flowh='So funktioniert der verschlüsselte Abgleich',
flow=['Browser zeigt QR-Code','Handy scannt ihn einmal','beide haben ein 32-Byte-Geheimnis','HKDF-SHA256 leitet Schlüssel ab','AES-256-GCM auf dem Gerät','Postfach speichert nur verschlüsselte Blöcke'],
flowp='Der Server sieht eine zufällige Postfach-Nummer, die Prüfsumme des Zugangs-Tokens und verschlüsselte Blöcke mit Größe und Zeitpunkt. Punkte, Titel, Gerätenamen und das Geheimnis sieht er nicht. Die Verschlüsselung ist reines Kotlin und läuft in App und Browser identisch.',
priv='Alle Einzelheiten stehen unter <a href="/datenschutz/">Deine Daten</a>.',
h5s='Mehr Details auf GitHub',p5='Diese Seite ist die Übersicht. Die laufend gepflegte Dokumentation liegt im Repository (auf Englisch):',
docs=[('Kartenserver und Kartenbau','docs/design/map-hosting.md'),('Routenplaner im Browser','docs/design/web-planner.md'),('Verschlüsselter Abgleich','docs/design/web-sync.md'),('Zwei Apps, Server, Reihenfolge','docs/team/go-live.md'),('Release-Ablauf','docs/team/release-cycle.md')],
join='Lust mitzumachen? <a href="/mitmachen/">So kannst du OnPath mitgestalten</a>.'
),
'en':dict(
eye='For the technically curious',h1='Under the hood: how OnPath is built',
lead='How the app, the route planner and the maps work together – and how a change becomes a new version.',
intro='OnPath computes routes on your phone or in your browser. Servers only deliver maps and routing data and pass on encrypted plans. What must always run lives at Cloudflare. Google Cloud only computes when a new map area is needed. As of app version 0.18.21.',
h1s='What runs where',p1='The arrows show who talks to whom. No server computes a route, and none sees a recorded tour.',
c1='App and planner exchange the same things but take different paths: the app talks to the map server directly and loads routing data straight from brouter.de. The browser gets everything through the planner host. Everything at Cloudflare and Google Cloud exists twice, for test and production.',
cards=[('Routes on the device','A routing server would cost money all the time, invite abuse and fail offline. So every device computes its own routes, and the server only learns which map areas are needed.'),
('One code, two places','Router, routing profiles, time estimate, plan format and encryption are the same Kotlin code. In the browser it runs as WebAssembly through TeaVM. A weekly test checks that both return the same route.'),
('Maps on demand','When an area is missing, the map server queues it. A build job in Google Cloud makes it in a few minutes, then everyone gets it from R2. Known areas cost nothing more.')],
h2s='OnPath and OnPath Test',p2='The same code makes two apps. “OnPath” comes from Google Play and runs on production. “OnPath Test” comes from GitHub, is for developers and runs on the test server. Both fit side by side on one phone.',
c2='Solid and green: production. Dashed: test. The two differ only in their build type: app name, ID, folder and server addresses. Unfinished work sits behind a switch in the developer tools.',
h3s='From a change to a new version',p3='Every change travels the same way to the main line. From there the test line runs by itself. The production line has a barrier only Christian opens: first the servers, then the test ride, then the app.',
c3='Servers first, then the app, because the servers must keep serving older apps. Unfinished work lands on main too, behind a switch. Nightly, weekly and daily checks run on their own: end-to-end tests in the Android emulator, the same routes in app and browser, place search reachable. Orange: the names in GitHub and the Play Console.',
safe=['GitHub signs in to Google without a stored key (Workload Identity Federation), only from the OnPath repository and only from main.','Test cannot change anything of production at Google. The build job writes only to its own environment’s storage.','A map area becomes visible only after a complete upload. Worker and build job can be rolled back to the previous state in one step.'],
safeh='Deploying safely',
h4s='Encryption and privacy',p4='No accounts, no ads, no analytics, no tracking. What leaves the device is coarse, encrypted or public.',
stay=('Stays on the device',['Recorded tracks and finished tours','Planned tours, settings, position','Downloaded maps and routing data']),
leave=('Leaves the device',[('Numbers of map areas','Map server','IP only as a daily hash'),('Part of a routing file','brouter.de','only a rough region'),('Search text','Photon, Nominatim','position rounded to ≈ 3 km'),('Planned tours','Sync mailbox','end-to-end encrypted'),('Live location, only when switched on','Live sharing','end-to-end encrypted')]),
th=('What','Where to','Protected by'),
flowh='How the encrypted sync works',
flow=['The browser shows a QR code','the phone scans it once','both hold a 32-byte secret','HKDF-SHA256 derives keys','AES-256-GCM on the device','the mailbox stores only encrypted blobs'],
flowp='The server sees a random mailbox number, a hash of the access token and encrypted blobs with their size and time. It does not see points, titles, device names or the secret. The encryption is plain Kotlin and runs identically in app and browser.',
priv='All details are in the <a href="/privacy/">privacy notice</a>.',
h5s='More details on GitHub',p5='This page is the overview. The documentation that is kept up to date lives in the repository:',
docs=[('Map server and map build','docs/design/map-hosting.md'),('Route planner in the browser','docs/design/web-planner.md'),('Encrypted sync','docs/design/web-sync.md'),('Two apps, servers, order','docs/team/go-live.md'),('Release cycle','docs/team/release-cycle.md')],
join='Want to help? <a href="/contribute/">Here is how you can shape OnPath</a>.'
)}
def body(lang):
    t=T[lang];sv=FIGURES[lang]
    cards=''.join(f'<div class="arch-card"><h3>{a}</h3><p>{b}</p></div>' for a,b in t['cards'])
    stay='<div class="arch-card"><h3>'+t['stay'][0]+'</h3><ul>'+''.join(f'<li>{x}</li>' for x in t['stay'][1])+'</ul></div>'
    rows=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in t['leave'][1])
    leave='<div class="arch-card"><h3>'+t['leave'][0]+'</h3><div class="arch-scroll"><table class="arch-table"><thead><tr>'+''.join(f'<th>{x}</th>' for x in t['th'])+'</tr></thead><tbody>'+rows+'</tbody></table></div></div>'
    flow='<ol class="arch-flow">'+''.join(f'<li>{x}</li>' for x in t['flow'])+'</ol>'
    docs='<ul class="arch-docs">'+''.join(f'<li><a href="{G}{p}">{n}</a> <span>{p}</span></li>' for n,p in t['docs'])+'</ul>'
    fig=lambda i,c:f'<figure class="arch-fig"><div class="arch-diag">{sv[i]}</div><figcaption>{c}</figcaption></figure>'
    return (f'<section class="page-hero"><div class="wrap"><p class="eyebrow">{t["eye"]}</p><h1>{t["h1"]}</h1><p class="lead">{t["lead"]}</p></div></section>'
      f'<div class="arch"><section class="section"><div class="wrap"><p class="arch-intro">{t["intro"]}</p>'
      f'<h2 id="laufzeit">{t["h1s"]}</h2><p>{t["p1"]}</p>{fig(0,t["c1"])}<div class="arch-grid">{cards}</div></div></section>'
      f'<section class="section alt"><div class="wrap"><h2 id="apps">{t["h2s"]}</h2><p>{t["p2"]}</p>{fig(1,t["c2"])}</div></section>'
      f'<section class="section"><div class="wrap"><h2 id="release">{t["h3s"]}</h2><p>{t["p3"]}</p>{fig(2,t["c3"])}<div class="arch-card arch-safe"><h3>{t["safeh"]}</h3><ul>'+''.join(f'<li>{x}</li>' for x in t['safe'])+'</ul></div></div></section>'
      f'<section class="section alt"><div class="wrap"><h2 id="datenschutz">{t["h4s"]}</h2><p>{t["p4"]}</p><div class="arch-grid two">{stay}{leave}</div><h3>{t["flowh"]}</h3>{flow}<p>{t["flowp"]}</p><p>{t["priv"]}</p></div></section>'
      f'<section class="section"><div class="wrap"><h2 id="details">{t["h5s"]}</h2><p>{t["p5"]}</p>{docs}<p>{t["join"]}</p></div></section></div>')
TITLE={"de":("Unter der Haube","Wie App, Routenplaner und Karten zusammenspielen – und wie eine Änderung zur neuen Version wird."),"en":("Under the hood","How the app, the route planner and the maps work together – and how a change becomes a new version.")}

def architecture_page(lang):
    return body(lang)
