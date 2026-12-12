"""Inline SVG figures for the Under the hood page (architecture_content.py), German and English.
Edit the text inside <text> elements; colours come from assets/architecture.css."""
RUNTIME_DE='''<svg viewBox="0 0 1200 720" role="img" aria-label="Laufzeit-Architektur: Handy-App und Browser-Planer sprechen mit dem Planer-Host und dem Kartenserver bei Cloudflare; der Kartenserver startet Kartenbau-Läufe in Google Cloud, die fertige Gebiete in den R2-Speicher hochladen.">
<defs>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker>
<marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="var(--acc)"/></marker>
</defs>
<g fill="none" stroke="currentColor" stroke-width="1.4">
<!-- frames -->
<rect x="296" y="16" width="544" height="560" rx="16" fill="var(--cf)" stroke="var(--acc)" stroke-opacity=".55"/>
<rect x="866" y="16" width="318" height="388" rx="16" fill="var(--gc)" stroke="#4a78c2" stroke-opacity=".6"/>
<!-- devices -->
<rect x="16" y="60" width="220" height="200" rx="12" fill="var(--card)"/>
<rect x="16" y="360" width="220" height="170" rx="12" fill="var(--card)"/>
<!-- cloudflare boxes -->
<rect x="336" y="64" width="232" height="228" rx="10" fill="var(--card)"/>
<rect x="348" y="226" width="208" height="54" rx="8" fill="var(--card)" stroke-dasharray="4 3"/>
<rect x="336" y="350" width="232" height="150" rx="10" fill="var(--card)"/>
<rect x="336" y="508" width="180" height="52" rx="8" fill="var(--card)" stroke-dasharray="4 3"/>
<rect x="606" y="230" width="214" height="150" rx="10" fill="var(--card)"/>
<!-- google boxes -->
<rect x="886" y="64" width="280" height="160" rx="10" fill="var(--card)"/>
<rect x="886" y="270" width="280" height="110" rx="10" fill="var(--card)" stroke-dasharray="4 3"/>
<!-- external -->
<rect x="16" y="620" width="220" height="84" rx="10" fill="var(--sage)" stroke-opacity=".5"/>
<rect x="336" y="620" width="232" height="84" rx="10" fill="var(--sage)" stroke-opacity=".5"/>
<rect x="606" y="620" width="578" height="84" rx="10" fill="var(--sage)" stroke-opacity=".5"/>
</g>
<g fill="currentColor">
<text x="314" y="42" font-size="15" font-weight="800" fill="var(--acc)">Cloudflare · immer an · Daten in der EU</text>
<text x="884" y="42" font-size="15" font-weight="800" fill="#4a78c2">Google Cloud · Belgien · nur beim Bauen</text>
<text x="16" y="42" font-size="15" font-weight="800">Geräte</text>
<text x="16" y="604" font-size="15" font-weight="800">Externe Dienste und Rohdaten</text>

<text x="30" y="88" font-size="15" font-weight="800">Android-App</text>
<g font-size="12" fill="var(--mut)">
<text x="30" y="110">Karte (MapLibre), Routing</text>
<text x="30" y="127">(BRouter), Navigation, Aufnahme</text>
<text x="30" y="150">– alles offline. Tracks und</text>
<text x="30" y="167">Touren bleiben auf dem Handy</text>
<text x="30" y="194">„OnPath“ über Google Play</text>
<text x="30" y="211">„OnPath Test“ über GitHub</text>
<text x="30" y="236">Kotlin · Jetpack Compose</text>
</g>

<text x="30" y="388" font-size="15" font-weight="800">Planer im Browser</text>
<g font-size="12" fill="var(--mut)">
<text x="30" y="410">Derselbe Kotlin-Code wie in der</text>
<text x="30" y="427">App, als WebAssembly (TeaVM)</text>
<text x="30" y="450">Route rechnet im Browser</text>
<text x="30" y="473">Pläne im Browser-Speicher,</text>
<text x="30" y="490">Plan selbst nur im Link nach „#“</text>
<text x="30" y="513">TypeScript · maplibre-gl</text>
</g>

<text x="350" y="90" font-size="15" font-weight="800">Kartenserver („Doorman“)</text>
<g font-size="12" fill="var(--mut)">
<text x="350" y="112">Worker: nimmt Gebietswünsche an,</text>
<text x="350" y="129">Warteschlange, Kostenbremsen,</text>
<text x="350" y="146">startet Bauläufe (Cron, minütlich),</text>
<text x="350" y="163">liefert Kartendateien aus R2</text>
<text x="350" y="186">App-Schlüssel, Limits je Minute,</text>
<text x="350" y="203">IP nur als Tages-Prüfsumme</text>
</g>
<text x="360" y="248" font-size="12.5" font-weight="600">D1: Bau-Warteschlange</text>
<text x="360" y="266" font-size="12" fill="var(--mut)">Aufträge von App und Planer</text>

<text x="350" y="376" font-size="15" font-weight="800">Planer-Host</text>
<g font-size="12" fill="var(--mut)">
<text x="350" y="398">Worker: Seite, Kartenkacheln,</text>
<text x="350" y="415">Routing-Daten (1 Tag Cache),</text>
<text x="350" y="432">Abgleich-Postfach, Live-Teilen,</text>
<text x="350" y="449">Tageskontingent neue Gebiete</text>
<text x="350" y="472">plan.onpath.earth</text>
<text x="350" y="489">plan-test.onpath.earth</text>
</g>
<text x="348" y="530" font-size="12.5" font-weight="600">D1: Postfach, Live</text>
<text x="348" y="548" font-size="12" fill="var(--mut)">verschlüsselte Blöcke</text>

<text x="620" y="256" font-size="15" font-weight="800">R2: Kartengebiete</text>
<g font-size="12" fill="var(--mut)">
<text x="620" y="278">Je Gebiet (≈ 40 × 40 km):</text>
<text x="620" y="295">Grundkarte (PMTiles), Gelände,</text>
<text x="620" y="312">Höhenlinien, Wege, POIs</text>
<text x="620" y="335">Versionsordner, unveränderlich;</text>
<text x="620" y="352">„current“ zeigt auf die neueste</text>
<text x="620" y="369">EU-Speicherort</text>
</g>

<text x="900" y="90" font-size="15" font-weight="800">Cloud Run Job „Kartenbau“</text>
<g font-size="12" fill="var(--mut)">
<text x="900" y="112">Ein Lauf = ein Gebiet, viele parallel</text>
<text x="900" y="129">Planetiler (Grundkarte), Gelände</text>
<text x="900" y="146">und Höhenlinien, Wege, POIs,</text>
<text x="900" y="163">Adressen für die Offline-Suche</text>
<text x="900" y="186">schreibt Status-Dateien nach R2,</text>
<text x="900" y="203">beendet sich danach</text>
</g>
<text x="900" y="296" font-size="15" font-weight="800">Quell-Bucket</text>
<g font-size="12" fill="var(--mut)">
<text x="900" y="318">OSM-Extrakte, nach 30 Tagen</text>
<text x="900" y="335">vom Builder selbst erneuert;</text>
<text x="900" y="352">Wasser, Natural Earth</text>
</g>

<text x="30" y="646" font-size="14" font-weight="800">Ortssuche</text>
<g font-size="12" fill="var(--mut)">
<text x="30" y="666">Photon (komoot), Ersatz Nominatim;</text>
<text x="30" y="683">direkt vom Gerät, Position ≈ 3 km</text>
</g>
<text x="350" y="646" font-size="14" font-weight="800">brouter.de: Routing-Daten</text>
<g font-size="12" fill="var(--mut)">
<text x="350" y="666">App lädt direkt, Planer über den</text>
<text x="350" y="683">Host (brouter.de sieht keine IP)</text>
</g>
<text x="620" y="646" font-size="14" font-weight="800">Rohdaten für den Kartenbau</text>
<g font-size="12" fill="var(--mut)">
<text x="620" y="666">OpenStreetMap-Extrakte (Geofabrik) · Höhenmodell (AWS Terrain Tiles, Copernicus, SRTM u. a.)</text>
<text x="620" y="683">Planetiler-Quellen (Wasserflächen, Natural Earth) · offene Daten, Lizenzen in App und Planer genannt</text>
</g>
</g>

<!-- arrows -->
<g fill="none" stroke="currentColor" stroke-width="1.6" marker-end="url(#ar)">
<path d="M236 112 H332"/>
<path d="M236 220 C290 240 300 330 334 358"/>
<path d="M236 450 H332"/>
<path d="M452 350 V296"/>
<path d="M568 180 C590 200 600 230 604 250"/>
<path d="M568 430 C590 420 600 390 604 370"/>
<path d="M568 92 H882"/>
<path d="M126 530 V616"/>
<path d="M542 500 V616"/>
<path d="M1030 616 V384"/>
<path d="M1030 266 V228"/>
</g>
<path d="M886 190 C850 220 840 280 824 300" fill="none" stroke="var(--acc)" stroke-width="2" marker-end="url(#ag)"/>
<g font-size="11.5" fill="currentColor" stroke="var(--card)" stroke-width="4" paint-order="stroke" stroke-linejoin="round">
<text x="244" y="86">Gebiete</text>
<text x="244" y="100">bestellen,</text>
<text x="244" y="128">Karten laden</text>
<text x="244" y="288">Abgleich</text>
<text x="244" y="303">und Live,</text>
<text x="244" y="318" fill="var(--acc)" font-weight="600">verschlüsselt</text>
<text x="244" y="398">Gebiete,</text>
<text x="244" y="412">Karten,</text>
<text x="244" y="426">Routing-Daten,</text>
<text x="244" y="440">Abgleich, Live</text>
<text x="244" y="468">alles über</text>
<text x="244" y="482">den Host</text>
<text x="460" y="318">neue Gebiete</text>
<text x="460" y="333">für den Planer</text>
<text x="600" y="200">Status,</text>
<text x="600" y="214">Dateien</text>
<text x="580" y="412">Kacheln</text>
<text x="640" y="84">startet Lauf, fragt Ende ab</text>
<text x="770" y="176" fill="var(--acc)" font-weight="600">fertiges Gebiet</text>
<text x="770" y="191" fill="var(--acc)" font-weight="600">hochladen</text>
<text x="1038" y="250">liest</text>
<text x="1038" y="420">holt Rohdaten</text>
<text x="134" y="580">Suchtext</text>
<text x="550" y="596">Routing-Daten</text>
</g>
</svg>'''
APPS_DE='''<svg viewBox="0 0 1200 690" role="img" aria-label="OnPath aus Google Play und OnPath Test aus GitHub liegen nebeneinander auf einem Handy. OnPath spricht mit Planer und Kartenserver der Produktion, OnPath Test mit denen der Testumgebung. Jede Seite hat eigene Karten in R2 und ein eigenes Abgleich-Postfach.">
<defs><marker id="a3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>
<g fill="none" stroke-width="1.5">
<rect x="200" y="14" width="800" height="300" rx="34" stroke="currentColor" fill="var(--sage)"/>
<rect x="232" y="62" width="350" height="226" rx="14" stroke="var(--green)" stroke-width="2.2" fill="var(--card)"/>
<rect x="618" y="62" width="350" height="226" rx="14" stroke="currentColor" stroke-dasharray="6 4" fill="var(--card)"/>
<rect x="20" y="372" width="270" height="110" rx="12" stroke="var(--green)" stroke-width="2" fill="var(--card)"/>
<rect x="310" y="372" width="270" height="110" rx="12" stroke="var(--green)" stroke-width="2" fill="var(--card)"/>
<rect x="620" y="372" width="270" height="110" rx="12" stroke="currentColor" stroke-dasharray="6 4" fill="var(--card)"/>
<rect x="910" y="372" width="270" height="110" rx="12" stroke="currentColor" stroke-dasharray="6 4" fill="var(--card)"/>
<rect x="20" y="520" width="270" height="96" rx="10" stroke="var(--green)" fill="var(--card)"/>
<rect x="310" y="520" width="270" height="96" rx="10" stroke="var(--green)" fill="var(--card)"/>
<rect x="620" y="520" width="270" height="96" rx="10" stroke="currentColor" stroke-dasharray="6 4" fill="var(--card)"/>
<rect x="910" y="520" width="270" height="96" rx="10" stroke="currentColor" stroke-dasharray="6 4" fill="var(--card)"/>
</g>
<!-- switches -->
<g>
<rect x="250" y="214" width="38" height="20" rx="10" fill="var(--line)"/><circle cx="260" cy="224" r="8" fill="#fff" stroke="var(--mut)"/>
<rect x="636" y="186" width="38" height="20" rx="10" fill="var(--line)"/><circle cx="646" cy="196" r="8" fill="#fff" stroke="var(--mut)"/>
<rect x="636" y="214" width="38" height="20" rx="10" fill="var(--green)"/><circle cx="664" cy="224" r="8" fill="#fff"/>
</g>
<g fill="currentColor">
<text x="600" y="44" font-size="15" font-weight="800" text-anchor="middle">Ein Handy, zwei Apps nebeneinander – sie teilen nichts</text>
<text x="250" y="90" font-size="18" font-weight="800" fill="var(--green)">OnPath</text>
<text x="636" y="90" font-size="18" font-weight="800">OnPath Test</text>
<g font-size="12.5" fill="var(--mut)">
<text x="250" y="114">Aus Google Play · für alle Tester</text>
<text x="250" y="132">Updates nur über Play</text>
<text x="250" y="150">Ordner Documents/OnPath</text>
<text x="250" y="174" font-weight="600" fill="currentColor">Entwickler-Werkzeuge (7× auf die Version):</text>
<text x="250" y="202">Kein Schalter „Interne Updates“</text>
<text x="298" y="229">Neue Funktionen: aus, einschaltbar</text>
<text x="250" y="262">Kartenserver und Planer: Produktion</text>
<text x="636" y="114">Aus GitHub · für Entwickler</text>
<text x="636" y="132">Eigener Update-Knopf in der App</text>
<text x="636" y="150">Ordner Documents/OnPath Test</text>
<text x="636" y="174" font-weight="600" fill="currentColor">Entwickler-Werkzeuge (7× auf die Version):</text>
<text x="684" y="201">„Interne Updates“: aus; an = auch test-Builds</text>
<text x="684" y="229">Neue Funktionen: an</text>
<text x="636" y="262">Kartenserver und Planer: Test</text>
</g>

<text x="34" y="398" font-size="15" font-weight="800">Planer Produktion</text>
<text x="324" y="398" font-size="15" font-weight="800">Kartenserver Produktion</text>
<text x="634" y="398" font-size="15" font-weight="800">Kartenserver Test</text>
<text x="924" y="398" font-size="15" font-weight="800">Planer Test</text>
<g font-size="12.5" fill="var(--mut)">
<text x="34" y="420">plan.onpath.earth</text>
<text x="34" y="440">neu nur mit einem Release</text>
<text x="34" y="460">holt Karten beim Kartenserver</text>
<text x="324" y="420">maps.free-your-pictures.org</text>
<text x="324" y="440">Ausrollen nur mit Freigabe</text>
<text x="324" y="460">eigene Bau-Warteschlange</text>
<text x="634" y="420">maps-test.free-your-pictures.org</text>
<text x="634" y="440">rollt sich mit main selbst aus</text>
<text x="634" y="460">eigene Bau-Warteschlange</text>
<text x="924" y="420">plan-test.onpath.earth</text>
<text x="924" y="440">jeder neue Test-Stand</text>
<text x="924" y="460">holt Karten beim Kartenserver</text>
</g>
<text x="34" y="546" font-size="14" font-weight="800">D1: Abgleich-Postfach</text>
<text x="324" y="546" font-size="14" font-weight="800">R2: Karten Produktion</text>
<text x="634" y="546" font-size="14" font-weight="800">R2: Karten Test</text>
<text x="924" y="546" font-size="14" font-weight="800">D1: Abgleich-Postfach</text>
<g font-size="12.5" fill="var(--mut)">
<text x="34" y="568">Pläne der Play-App, verschlüsselt</text>
<text x="34" y="588">Kopplung gilt nur hier</text>
<text x="324" y="568">Gebiete für die Play-App und</text>
<text x="324" y="588">plan.onpath.earth, eigener Bau-Job</text>
<text x="634" y="568">Gebiete für OnPath Test und</text>
<text x="634" y="588">plan-test, eigener Bau-Job</text>
<text x="924" y="568">Pläne von OnPath Test, verschlüsselt</text>
<text x="924" y="588">Kopplung gilt nur hier</text>
</g>
<g font-size="12.5">
<text x="20" y="648" font-weight="800">Wo Karten liegen:</text>
<text x="146" y="648" fill="var(--mut)">zweimal in der Cloud (R2 Produktion und R2 Test) und auf dem Handy je App einmal, im eigenen App-Speicher.</text>
<text x="146" y="668" fill="var(--mut)">Wer beide Apps hat, lädt ein Gebiet also zweimal. Routing-Daten von brouter.de genauso. Der Browser lädt Karten bei Bedarf.</text>
</g>
</g>
<g stroke="currentColor" stroke-width="1.6" fill="none" marker-end="url(#a3)">
<path d="M380 288 C340 330 200 330 160 368"/>
<path d="M430 288 V368"/>
<path d="M770 288 V368"/>
<path d="M820 288 C860 330 1000 330 1040 368"/>
<path d="M445 482 V516"/>
<path d="M755 482 V516"/>
<path d="M155 482 V516"/>
<path d="M1045 482 V516"/>
</g>
<g font-size="11.5" fill="currentColor" stroke="var(--card)" stroke-width="4" paint-order="stroke">
<text x="186" y="332">Abgleich, Live</text>
<text x="436" y="336">Karten</text>
<text x="704" y="336">Karten</text>
<text x="920" y="332">Abgleich, Live</text>
</g>
</svg>'''
RELEASE_DE='''<svg viewBox="0 0 1300 530" role="img" aria-label="Linienplan: Eine Änderung fährt über Selbsttest, zweiten Blick und gemeinsamen Testlauf zum Hauptstand main. Die Testlinie fährt von allein zu OnPath Test, Planer Test und Kartenserver Test. Die Produktionslinie öffnet sich erst auf das Wort Release: erst die Server, dann die Probefahrt im Emulator, dann das Testhandy über den internen Play-Test, dann die geschlossene Gruppe.">
<g fill="none" stroke-linecap="round" stroke-width="9">
<path d="M70 130 H600" stroke="currentColor"/>
<path d="M600 130 H1230" stroke="var(--mut)" stroke-dasharray="2 14"/>
<path d="M600 130 C640 130 640 340 690 340 H1260" stroke="var(--green)"/>
</g>
<circle cx="600" cy="130" r="22" fill="var(--card)" stroke="currentColor" stroke-width="5"/>
<path d="M712 312 V368" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
<g fill="currentColor">
<text x="70" y="70" font-size="16" font-weight="800">Jede Änderung</text>
<text x="70" y="92" font-size="13" fill="var(--mut)">kleine Schritte, jeder auf einem eigenen Zweig</text>
<text x="600" y="72" font-size="16" font-weight="800" text-anchor="middle">main</text>
<text x="600" y="90" font-size="12" fill="var(--mut)" text-anchor="middle">der eine Hauptstand, immer grün</text>
<text x="600" y="106" font-size="11.5" font-family="ui-monospace,Menlo,monospace" fill="var(--acc)" text-anchor="middle">nur Fast-Forward</text>
<text x="720" y="72" font-size="15" font-weight="800">Testlinie · fährt von allein</text>
<text x="720" y="92" font-size="12.5" fill="var(--mut)">App und Server der Testwelt</text>
<text x="730" y="270" font-size="15" font-weight="800" fill="var(--green)">Produktionslinie · Schranke: das Wort „Release“</text>
<text x="730" y="288" font-size="12.5" fill="var(--mut)">App und Server der Produktion, in dieser Reihenfolge</text>
<text x="730" y="304" font-size="11.5" font-family="ui-monospace,Menlo,monospace" fill="var(--acc)">Push mit Versionszeile + Release-Notes auf main</text>
</g>
<circle cx="70" cy="130" r="11" fill="var(--card)" stroke="currentColor" stroke-width="3"/>
<text x="70" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Neue Aufgabe</text>
<text x="70" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">eigener Zweig</text>
<text x="70" y="202" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">branch</text>
<circle cx="200" cy="130" r="11" fill="var(--card)" stroke="currentColor" stroke-width="3"/>
<text x="200" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Selbsttest</text>
<text x="200" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">passende Tests</text>
<text x="200" y="198" font-size="12" text-anchor="middle" fill="var(--mut)">vor dem Hochladen</text>
<text x="200" y="217" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">gate.sh</text>
<text x="200" y="231" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">(pre-push hook)</text>
<circle cx="330" cy="130" r="11" fill="var(--card)" stroke="currentColor" stroke-width="3"/>
<text x="330" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Zweiter Blick</text>
<text x="330" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">eine zweite KI</text>
<text x="330" y="198" font-size="12" text-anchor="middle" fill="var(--mut)">liest und gibt Go</text>
<text x="330" y="217" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Review, „Go“</text>
<circle cx="460" cy="130" r="11" fill="var(--card)" stroke="currentColor" stroke-width="3"/>
<text x="460" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Gemeinsamer</text>
<text x="460" y="181" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Testlauf</text>
<text x="460" y="199" font-size="12" text-anchor="middle" fill="var(--mut)">alle Änderungen mit</text>
<text x="460" y="214" font-size="12" text-anchor="middle" fill="var(--mut)">Go zusammen, einmal</text>
<text x="460" y="233" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Merge-Train · CI:</text>
<text x="460" y="247" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">unit.yml, web.yml</text>
<circle cx="780" cy="130" r="11" fill="var(--card)" stroke="var(--mut)" stroke-width="3"/>
<text x="780" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">OnPath Test</text>
<text x="780" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">Test-Builds und</text>
<text x="780" y="198" font-size="12" text-anchor="middle" fill="var(--mut)">Versionen über GitHub</text>
<text x="780" y="217" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">prerelease.yml</text>
<text x="780" y="231" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">release.yml</text>
<circle cx="960" cy="130" r="11" fill="var(--card)" stroke="var(--mut)" stroke-width="3"/>
<text x="960" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Planer Test</text>
<text x="960" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">plan-test.onpath.earth</text>
<text x="960" y="202" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">planner-ship.yml</text>
<circle cx="1140" cy="130" r="11" fill="var(--card)" stroke="var(--mut)" stroke-width="3"/>
<text x="1140" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Kartenserver Test</text>
<text x="1140" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">bei Änderungen</text>
<text x="1140" y="198" font-size="12" text-anchor="middle" fill="var(--mut)">am Kartenbau</text>
<text x="1140" y="217" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">maps-deploy.yml</text>
<text x="1140" y="231" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">(push auf main)</text>
<circle cx="800" cy="340" r="11" fill="var(--card)" stroke="var(--green)" stroke-width="3"/>
<text x="800" y="375" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">1 · Server</text>
<text x="800" y="393" font-size="12" text-anchor="middle" fill="var(--mut)">Kartenserver und</text>
<text x="800" y="408" font-size="12" text-anchor="middle" fill="var(--mut)">plan.onpath.earth</text>
<text x="800" y="427" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">maps-deploy.yml,</text>
<text x="800" y="441" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">web.yml · Environment</text>
<text x="800" y="455" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">„production“:</text>
<text x="800" y="469" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Required reviewer</text>
<circle cx="940" cy="340" r="11" fill="var(--card)" stroke="var(--green)" stroke-width="3"/>
<text x="940" y="375" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">2 · Probefahrt</text>
<text x="940" y="393" font-size="12" text-anchor="middle" fill="var(--mut)">„Kette“: ganzer Ablauf</text>
<text x="940" y="408" font-size="12" text-anchor="middle" fill="var(--mut)">im Emulator, APK aus</text>
<text x="940" y="423" font-size="12" text-anchor="middle" fill="var(--mut)">dem Bundle, eigenes Wort</text>
<text x="940" y="442" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">play_bundle.sh → .aab</text>
<circle cx="1080" cy="340" r="11" fill="var(--card)" stroke="var(--green)" stroke-width="3"/>
<text x="1080" y="375" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">3 · Testhandy</text>
<text x="1080" y="393" font-size="12" text-anchor="middle" fill="var(--mut)">Update aus Play,</text>
<text x="1080" y="408" font-size="12" text-anchor="middle" fill="var(--mut)">kurz: Start, Touren,</text>
<text x="1080" y="423" font-size="12" text-anchor="middle" fill="var(--mut)">Kopplung</text>
<text x="1080" y="442" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Play Console:</text>
<text x="1080" y="456" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Interner Test</text>
<circle cx="1220" cy="340" r="11" fill="var(--card)" stroke="var(--green)" stroke-width="3"/>
<text x="1220" y="375" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">4 · Tester</text>
<text x="1220" y="393" font-size="12" text-anchor="middle" fill="var(--mut)">Version hochstufen in</text>
<text x="1220" y="408" font-size="12" text-anchor="middle" fill="var(--mut)">die geschlossene Gruppe</text>
<text x="1220" y="427" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Play Console:</text>
<text x="1220" y="441" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Geschlossener Test</text>
</svg>'''
RUNTIME_EN='''<svg viewBox="0 0 1200 720" role="img" aria-label="Runtime architecture: the phone app and the browser planner talk to the planner host and the map server at Cloudflare; the map server starts map builds in Google Cloud, which upload finished areas to R2 storage.">
<defs>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker>
<marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="var(--acc)"/></marker>
</defs>
<g fill="none" stroke="currentColor" stroke-width="1.4">
<!-- frames -->
<rect x="296" y="16" width="544" height="560" rx="16" fill="var(--cf)" stroke="var(--acc)" stroke-opacity=".55"/>
<rect x="866" y="16" width="318" height="388" rx="16" fill="var(--gc)" stroke="#4a78c2" stroke-opacity=".6"/>
<!-- devices -->
<rect x="16" y="60" width="220" height="200" rx="12" fill="var(--card)"/>
<rect x="16" y="360" width="220" height="170" rx="12" fill="var(--card)"/>
<!-- cloudflare boxes -->
<rect x="336" y="64" width="232" height="228" rx="10" fill="var(--card)"/>
<rect x="348" y="226" width="208" height="54" rx="8" fill="var(--card)" stroke-dasharray="4 3"/>
<rect x="336" y="350" width="232" height="150" rx="10" fill="var(--card)"/>
<rect x="336" y="508" width="180" height="52" rx="8" fill="var(--card)" stroke-dasharray="4 3"/>
<rect x="606" y="230" width="214" height="150" rx="10" fill="var(--card)"/>
<!-- google boxes -->
<rect x="886" y="64" width="280" height="160" rx="10" fill="var(--card)"/>
<rect x="886" y="270" width="280" height="110" rx="10" fill="var(--card)" stroke-dasharray="4 3"/>
<!-- external -->
<rect x="16" y="620" width="220" height="84" rx="10" fill="var(--sage)" stroke-opacity=".5"/>
<rect x="336" y="620" width="232" height="84" rx="10" fill="var(--sage)" stroke-opacity=".5"/>
<rect x="606" y="620" width="578" height="84" rx="10" fill="var(--sage)" stroke-opacity=".5"/>
</g>
<g fill="currentColor">
<text x="314" y="42" font-size="15" font-weight="800" fill="var(--acc)">Cloudflare · always on · data in the EU</text>
<text x="884" y="42" font-size="15" font-weight="800" fill="#4a78c2">Google Cloud · Belgium · only while building</text>
<text x="16" y="42" font-size="15" font-weight="800">Devices</text>
<text x="16" y="604" font-size="15" font-weight="800">Outside services and raw data</text>

<text x="30" y="88" font-size="15" font-weight="800">Android app</text>
<g font-size="12" fill="var(--mut)">
<text x="30" y="110">Map (MapLibre), routing</text>
<text x="30" y="127">(BRouter), navigation, recording</text>
<text x="30" y="150">– all offline. Tracks and</text>
<text x="30" y="167">tours stay on the phone</text>
<text x="30" y="194">“OnPath” from Google Play</text>
<text x="30" y="211">“OnPath Test” from GitHub</text>
<text x="30" y="236">Kotlin · Jetpack Compose</text>
</g>

<text x="30" y="388" font-size="15" font-weight="800">Planner in the browser</text>
<g font-size="12" fill="var(--mut)">
<text x="30" y="410">The same Kotlin code as the</text>
<text x="30" y="427">app, as WebAssembly (TeaVM)</text>
<text x="30" y="450">Routes are computed in the browser</text>
<text x="30" y="473">Plans in browser storage,</text>
<text x="30" y="490">the plan itself only after “#”</text>
<text x="30" y="513">TypeScript · maplibre-gl</text>
</g>

<text x="350" y="90" font-size="15" font-weight="800">Map server (“doorman”)</text>
<g font-size="12" fill="var(--mut)">
<text x="350" y="112">Worker: takes area requests,</text>
<text x="350" y="129">queue, cost guards,</text>
<text x="350" y="146">starts builds (cron, every minute),</text>
<text x="350" y="163">serves map files from R2</text>
<text x="350" y="186">app key, per-minute limits,</text>
<text x="350" y="203">IP only as a daily hash</text>
</g>
<text x="360" y="248" font-size="12.5" font-weight="600">D1: build queue</text>
<text x="360" y="266" font-size="12" fill="var(--mut)">requests from app and planner</text>

<text x="350" y="376" font-size="15" font-weight="800">Planner host</text>
<g font-size="12" fill="var(--mut)">
<text x="350" y="398">Worker: page, map tiles,</text>
<text x="350" y="415">routing data (1-day cache),</text>
<text x="350" y="432">sync mailbox, live sharing,</text>
<text x="350" y="449">daily quota for new areas</text>
<text x="350" y="472">plan.onpath.earth</text>
<text x="350" y="489">plan-test.onpath.earth</text>
</g>
<text x="348" y="530" font-size="12.5" font-weight="600">D1: mailbox, live</text>
<text x="348" y="548" font-size="12" fill="var(--mut)">encrypted blobs</text>

<text x="620" y="256" font-size="15" font-weight="800">R2: map areas</text>
<g font-size="12" fill="var(--mut)">
<text x="620" y="278">Per area (≈ 40 × 40 km):</text>
<text x="620" y="295">base map (PMTiles), terrain,</text>
<text x="620" y="312">contours, paths, POIs</text>
<text x="620" y="335">version folders, immutable;</text>
<text x="620" y="352">“current” points to the newest</text>
<text x="620" y="369">stored in the EU</text>
</g>

<text x="900" y="90" font-size="15" font-weight="800">Cloud Run job “map build”</text>
<g font-size="12" fill="var(--mut)">
<text x="900" y="112">One run = one area, many in parallel</text>
<text x="900" y="129">Planetiler (base map), terrain</text>
<text x="900" y="146">and contours, paths, POIs,</text>
<text x="900" y="163">addresses for offline search</text>
<text x="900" y="186">writes status files to R2,</text>
<text x="900" y="203">then shuts down</text>
</g>
<text x="900" y="296" font-size="15" font-weight="800">Source bucket</text>
<g font-size="12" fill="var(--mut)">
<text x="900" y="318">OSM extracts, refreshed by the</text>
<text x="900" y="335">builder after 30 days;</text>
<text x="900" y="352">water, Natural Earth</text>
</g>

<text x="30" y="646" font-size="14" font-weight="800">Place search</text>
<g font-size="12" fill="var(--mut)">
<text x="30" y="666">Photon (komoot), fallback Nominatim;</text>
<text x="30" y="683">straight from the device, position ≈ 3 km</text>
</g>
<text x="350" y="646" font-size="14" font-weight="800">brouter.de: routing data</text>
<g font-size="12" fill="var(--mut)">
<text x="350" y="666">the app loads directly, the planner via</text>
<text x="350" y="683">its host (brouter.de sees no IP)</text>
</g>
<text x="620" y="646" font-size="14" font-weight="800">Raw data for the map build</text>
<g font-size="12" fill="var(--mut)">
<text x="620" y="666">OpenStreetMap extracts (Geofabrik) · elevation (AWS Terrain Tiles, Copernicus, SRTM and others)</text>
<text x="620" y="683">Planetiler sources (water polygons, Natural Earth) · open data, licences named in app and planner</text>
</g>
</g>

<!-- arrows -->
<g fill="none" stroke="currentColor" stroke-width="1.6" marker-end="url(#ar)">
<path d="M236 112 H332"/>
<path d="M236 220 C290 240 300 330 334 358"/>
<path d="M236 450 H332"/>
<path d="M452 350 V296"/>
<path d="M568 180 C590 200 600 230 604 250"/>
<path d="M568 430 C590 420 600 390 604 370"/>
<path d="M568 92 H882"/>
<path d="M126 530 V616"/>
<path d="M542 500 V616"/>
<path d="M1030 616 V384"/>
<path d="M1030 266 V228"/>
</g>
<path d="M886 190 C850 220 840 280 824 300" fill="none" stroke="var(--acc)" stroke-width="2" marker-end="url(#ag)"/>
<g font-size="11.5" fill="currentColor" stroke="var(--card)" stroke-width="4" paint-order="stroke" stroke-linejoin="round">
<text x="244" y="86">order</text>
<text x="244" y="100">areas,</text>
<text x="244" y="128">load maps</text>
<text x="244" y="288">sync</text>
<text x="244" y="303">and live,</text>
<text x="244" y="318" fill="var(--acc)" font-weight="600">encrypted</text>
<text x="244" y="398">areas,</text>
<text x="244" y="412">maps,</text>
<text x="244" y="426">routing data,</text>
<text x="244" y="440">sync, live</text>
<text x="244" y="468">all through</text>
<text x="244" y="482">the host</text>
<text x="460" y="318">new areas</text>
<text x="460" y="333">for the planner</text>
<text x="600" y="200">status,</text>
<text x="600" y="214">files</text>
<text x="580" y="412">tiles</text>
<text x="640" y="84">starts a run, checks when it ends</text>
<text x="770" y="176" fill="var(--acc)" font-weight="600">uploads the</text>
<text x="770" y="191" fill="var(--acc)" font-weight="600">finished area</text>
<text x="1038" y="250">reads</text>
<text x="1038" y="420">fetches raw data</text>
<text x="134" y="580">search text</text>
<text x="550" y="596">routing data</text>
</g>
</svg>'''
APPS_EN='''<svg viewBox="0 0 1200 690" role="img" aria-label="OnPath from Google Play and OnPath Test from GitHub sit side by side on one phone. OnPath talks to the production planner and map server, OnPath Test to those of the test environment. Each side has its own maps in R2 and its own sync mailbox.">
<defs><marker id="a3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>
<g fill="none" stroke-width="1.5">
<rect x="200" y="14" width="800" height="300" rx="34" stroke="currentColor" fill="var(--sage)"/>
<rect x="232" y="62" width="350" height="226" rx="14" stroke="var(--green)" stroke-width="2.2" fill="var(--card)"/>
<rect x="618" y="62" width="350" height="226" rx="14" stroke="currentColor" stroke-dasharray="6 4" fill="var(--card)"/>
<rect x="20" y="372" width="270" height="110" rx="12" stroke="var(--green)" stroke-width="2" fill="var(--card)"/>
<rect x="310" y="372" width="270" height="110" rx="12" stroke="var(--green)" stroke-width="2" fill="var(--card)"/>
<rect x="620" y="372" width="270" height="110" rx="12" stroke="currentColor" stroke-dasharray="6 4" fill="var(--card)"/>
<rect x="910" y="372" width="270" height="110" rx="12" stroke="currentColor" stroke-dasharray="6 4" fill="var(--card)"/>
<rect x="20" y="520" width="270" height="96" rx="10" stroke="var(--green)" fill="var(--card)"/>
<rect x="310" y="520" width="270" height="96" rx="10" stroke="var(--green)" fill="var(--card)"/>
<rect x="620" y="520" width="270" height="96" rx="10" stroke="currentColor" stroke-dasharray="6 4" fill="var(--card)"/>
<rect x="910" y="520" width="270" height="96" rx="10" stroke="currentColor" stroke-dasharray="6 4" fill="var(--card)"/>
</g>
<!-- switches -->
<g>
<rect x="250" y="214" width="38" height="20" rx="10" fill="var(--line)"/><circle cx="260" cy="224" r="8" fill="#fff" stroke="var(--mut)"/>
<rect x="636" y="186" width="38" height="20" rx="10" fill="var(--line)"/><circle cx="646" cy="196" r="8" fill="#fff" stroke="var(--mut)"/>
<rect x="636" y="214" width="38" height="20" rx="10" fill="var(--green)"/><circle cx="664" cy="224" r="8" fill="#fff"/>
</g>
<g fill="currentColor">
<text x="600" y="44" font-size="15" font-weight="800" text-anchor="middle">One phone, two apps side by side – they share nothing</text>
<text x="250" y="90" font-size="18" font-weight="800" fill="var(--green)">OnPath</text>
<text x="636" y="90" font-size="18" font-weight="800">OnPath Test</text>
<g font-size="12.5" fill="var(--mut)">
<text x="250" y="114">From Google Play · for all testers</text>
<text x="250" y="132">Updates only through Play</text>
<text x="250" y="150">Folder Documents/OnPath</text>
<text x="250" y="174" font-weight="600" fill="currentColor">Developer tools (tap the version 7×):</text>
<text x="250" y="202">No “Internal updates” switch</text>
<text x="298" y="229">New features: off, can be switched on</text>
<text x="250" y="262">Map server and planner: production</text>
<text x="636" y="114">From GitHub · for developers</text>
<text x="636" y="132">Its own update button in the app</text>
<text x="636" y="150">Folder Documents/OnPath Test</text>
<text x="636" y="174" font-weight="600" fill="currentColor">Developer tools (tap the version 7×):</text>
<text x="684" y="201">“Internal updates”: off; on = test builds too</text>
<text x="684" y="229">New features: on</text>
<text x="636" y="262">Map server and planner: test</text>
</g>

<text x="34" y="398" font-size="15" font-weight="800">Planner production</text>
<text x="324" y="398" font-size="15" font-weight="800">Map server production</text>
<text x="634" y="398" font-size="15" font-weight="800">Map server test</text>
<text x="924" y="398" font-size="15" font-weight="800">Planner test</text>
<g font-size="12.5" fill="var(--mut)">
<text x="34" y="420">plan.onpath.earth</text>
<text x="34" y="440">new only with a release</text>
<text x="34" y="460">gets maps from the map server</text>
<text x="324" y="420">maps.free-your-pictures.org</text>
<text x="324" y="440">deployed only after approval</text>
<text x="324" y="460">its own build queue</text>
<text x="634" y="420">maps-test.free-your-pictures.org</text>
<text x="634" y="440">deploys itself with main</text>
<text x="634" y="460">its own build queue</text>
<text x="924" y="420">plan-test.onpath.earth</text>
<text x="924" y="440">every new test state</text>
<text x="924" y="460">gets maps from the map server</text>
</g>
<text x="34" y="546" font-size="14" font-weight="800">D1: sync mailbox</text>
<text x="324" y="546" font-size="14" font-weight="800">R2: maps production</text>
<text x="634" y="546" font-size="14" font-weight="800">R2: maps test</text>
<text x="924" y="546" font-size="14" font-weight="800">D1: sync mailbox</text>
<g font-size="12.5" fill="var(--mut)">
<text x="34" y="568">plans of the Play app, encrypted</text>
<text x="34" y="588">pairing is valid only here</text>
<text x="324" y="568">areas for the Play app and</text>
<text x="324" y="588">plan.onpath.earth, own build job</text>
<text x="634" y="568">areas for OnPath Test and</text>
<text x="634" y="588">plan-test, own build job</text>
<text x="924" y="568">plans of OnPath Test, encrypted</text>
<text x="924" y="588">pairing is valid only here</text>
</g>
<g font-size="12.5">
<text x="20" y="648" font-weight="800">Where maps live:</text>
<text x="146" y="648" fill="var(--mut)">twice in the cloud (R2 production and R2 test) and on the phone once per app, in that app's own storage.</text>
<text x="146" y="668" fill="var(--mut)">With both apps installed, an area is downloaded twice; the same goes for routing data. The browser loads maps as needed.</text>
</g>
</g>
<g stroke="currentColor" stroke-width="1.6" fill="none" marker-end="url(#a3)">
<path d="M380 288 C340 330 200 330 160 368"/>
<path d="M430 288 V368"/>
<path d="M770 288 V368"/>
<path d="M820 288 C860 330 1000 330 1040 368"/>
<path d="M445 482 V516"/>
<path d="M755 482 V516"/>
<path d="M155 482 V516"/>
<path d="M1045 482 V516"/>
</g>
<g font-size="11.5" fill="currentColor" stroke="var(--card)" stroke-width="4" paint-order="stroke">
<text x="186" y="332">sync, live</text>
<text x="436" y="336">maps</text>
<text x="704" y="336">maps</text>
<text x="920" y="332">sync, live</text>
</g>
</svg>'''
RELEASE_EN='''<svg viewBox="0 0 1300 530" role="img" aria-label="Line map: a change travels through self-test, second look and shared test run to the main line. The test line runs by itself to OnPath Test, planner test and map server test. The production line opens only on the word release: first the servers, then the test ride in the emulator, then the test phone through Play internal testing, then the closed group.">
<g fill="none" stroke-linecap="round" stroke-width="9">
<path d="M70 130 H600" stroke="currentColor"/>
<path d="M600 130 H1230" stroke="var(--mut)" stroke-dasharray="2 14"/>
<path d="M600 130 C640 130 640 340 690 340 H1260" stroke="var(--green)"/>
</g>
<circle cx="600" cy="130" r="22" fill="var(--card)" stroke="currentColor" stroke-width="5"/>
<path d="M712 312 V368" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
<g fill="currentColor">
<text x="70" y="70" font-size="16" font-weight="800">Every change</text>
<text x="70" y="92" font-size="13" fill="var(--mut)">small steps, each on its own branch</text>
<text x="600" y="72" font-size="16" font-weight="800" text-anchor="middle">main</text>
<text x="600" y="90" font-size="12" fill="var(--mut)" text-anchor="middle">the one main line, always green</text>
<text x="600" y="106" font-size="11.5" font-family="ui-monospace,Menlo,monospace" fill="var(--acc)" text-anchor="middle">fast-forward only</text>
<text x="720" y="72" font-size="15" font-weight="800">Test line · runs by itself</text>
<text x="720" y="92" font-size="12.5" fill="var(--mut)">app and servers of the test world</text>
<text x="730" y="270" font-size="15" font-weight="800" fill="var(--green)">Production line · barrier: the word “release”</text>
<text x="730" y="288" font-size="12.5" fill="var(--mut)">app and servers of production, in this order</text>
<text x="730" y="304" font-size="11.5" font-family="ui-monospace,Menlo,monospace" fill="var(--acc)">push with version line + release notes to main</text>
</g>
<circle cx="70" cy="130" r="11" fill="var(--card)" stroke="currentColor" stroke-width="3"/>
<text x="70" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">New task</text>
<text x="70" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">own branch</text>
<text x="70" y="202" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">branch</text>
<circle cx="200" cy="130" r="11" fill="var(--card)" stroke="currentColor" stroke-width="3"/>
<text x="200" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Self-test</text>
<text x="200" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">the matching tests</text>
<text x="200" y="198" font-size="12" text-anchor="middle" fill="var(--mut)">before pushing</text>
<text x="200" y="217" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">gate.sh</text>
<text x="200" y="231" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">(pre-push hook)</text>
<circle cx="330" cy="130" r="11" fill="var(--card)" stroke="currentColor" stroke-width="3"/>
<text x="330" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Second look</text>
<text x="330" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">a second AI</text>
<text x="330" y="198" font-size="12" text-anchor="middle" fill="var(--mut)">reads and gives the go</text>
<text x="330" y="217" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">review, “go”</text>
<circle cx="460" cy="130" r="11" fill="var(--card)" stroke="currentColor" stroke-width="3"/>
<text x="460" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Shared</text>
<text x="460" y="181" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">test run</text>
<text x="460" y="199" font-size="12" text-anchor="middle" fill="var(--mut)">all changes with a go</text>
<text x="460" y="214" font-size="12" text-anchor="middle" fill="var(--mut)">together, once</text>
<text x="460" y="233" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Merge-Train · CI:</text>
<text x="460" y="247" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">unit.yml, web.yml</text>
<circle cx="780" cy="130" r="11" fill="var(--card)" stroke="var(--mut)" stroke-width="3"/>
<text x="780" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">OnPath Test</text>
<text x="780" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">test builds and</text>
<text x="780" y="198" font-size="12" text-anchor="middle" fill="var(--mut)">versions on GitHub</text>
<text x="780" y="217" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">prerelease.yml</text>
<text x="780" y="231" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">release.yml</text>
<circle cx="960" cy="130" r="11" fill="var(--card)" stroke="var(--mut)" stroke-width="3"/>
<text x="960" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Planner test</text>
<text x="960" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">plan-test.onpath.earth</text>
<text x="960" y="202" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">planner-ship.yml</text>
<circle cx="1140" cy="130" r="11" fill="var(--card)" stroke="var(--mut)" stroke-width="3"/>
<text x="1140" y="165" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">Map server test</text>
<text x="1140" y="183" font-size="12" text-anchor="middle" fill="var(--mut)">when the map</text>
<text x="1140" y="198" font-size="12" text-anchor="middle" fill="var(--mut)">build changes</text>
<text x="1140" y="217" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">maps-deploy.yml</text>
<text x="1140" y="231" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">(push to main)</text>
<circle cx="800" cy="340" r="11" fill="var(--card)" stroke="var(--green)" stroke-width="3"/>
<text x="800" y="375" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">1 · Server</text>
<text x="800" y="393" font-size="12" text-anchor="middle" fill="var(--mut)">map server and</text>
<text x="800" y="408" font-size="12" text-anchor="middle" fill="var(--mut)">plan.onpath.earth</text>
<text x="800" y="427" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">maps-deploy.yml,</text>
<text x="800" y="441" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">web.yml · Environment</text>
<text x="800" y="455" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">„production“:</text>
<text x="800" y="469" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Required reviewer</text>
<circle cx="940" cy="340" r="11" fill="var(--card)" stroke="var(--green)" stroke-width="3"/>
<text x="940" y="375" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">2 · Test ride</text>
<text x="940" y="393" font-size="12" text-anchor="middle" fill="var(--mut)">“chain”: full flow</text>
<text x="940" y="408" font-size="12" text-anchor="middle" fill="var(--mut)">in the emulator, APK from</text>
<text x="940" y="423" font-size="12" text-anchor="middle" fill="var(--mut)">the bundle, its own word</text>
<text x="940" y="442" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">play_bundle.sh → .aab</text>
<circle cx="1080" cy="340" r="11" fill="var(--card)" stroke="var(--green)" stroke-width="3"/>
<text x="1080" y="375" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">3 · Test phone</text>
<text x="1080" y="393" font-size="12" text-anchor="middle" fill="var(--mut)">update from Play,</text>
<text x="1080" y="408" font-size="12" text-anchor="middle" fill="var(--mut)">quick: start, tours,</text>
<text x="1080" y="423" font-size="12" text-anchor="middle" fill="var(--mut)">pairing</text>
<text x="1080" y="442" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Play Console:</text>
<text x="1080" y="456" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Internal testing</text>
<circle cx="1220" cy="340" r="11" fill="var(--card)" stroke="var(--green)" stroke-width="3"/>
<text x="1220" y="375" font-size="13.5" font-weight="700" text-anchor="middle" fill="currentColor">4 · Testers</text>
<text x="1220" y="393" font-size="12" text-anchor="middle" fill="var(--mut)">promote the version to</text>
<text x="1220" y="408" font-size="12" text-anchor="middle" fill="var(--mut)">the closed group</text>
<text x="1220" y="427" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Play Console:</text>
<text x="1220" y="441" font-size="11.5" font-family="ui-monospace,Menlo,monospace" text-anchor="middle" fill="var(--acc)">Closed testing</text>
</svg>'''
FIGURES={'de':[RUNTIME_DE,APPS_DE,RELEASE_DE],'en':[RUNTIME_EN,APPS_EN,RELEASE_EN]}
