"""Public help for round-trip suggestions and multi-day planning."""

HELP_DE = [
    (
        'rundtouren', 'Eine passende Rundtour finden',
        'Startpunkt wählen, Wünsche einstellen und eine Runde im Plan öffnen.',
        'Rundtour Rundgang Vorschläge Rundwanderung Zeit Höhenmeter Einkehr Wasser',
        [
            ('Eine Runde für den freien Nachmittag',
             '<p>Du hast ein paar Stunden Zeit und möchtest wieder an deinem Startpunkt ankommen. OnPath berechnet Rundtouren passend zu deiner Aktivität, deiner gewünschten Zeit oder Länge und den Höhenmetern. Das funktioniert auf dem Handy und im Browserplaner.</p>'),
            ('Start und Wünsche wählen',
             '<p>Beginne mit einem leeren Plan. Halte deinen Startpunkt auf der Karte gedrückt und wähle <strong>„Rundtouren vorschlagen“</strong>. Prüfe die Aktivität und beim Wandern die Schwierigkeit.</p>'
             '[[shots:rundtour-start]]'
             '<p>Stelle mit − und + eine <strong>Zeit oder eine Länge</strong> ein und, wenn du magst, die Höhenmeter: von „möglichst eben“ bis 1500 m. Unter <strong>„Vorlieben“</strong> wählst du Gipfel, Wasser, Aussicht, Einkehr oder Kultur.</p>'
             '[[shots:rundtour-wunsch]]'),
            ('Die Vorschläge durchsehen',
             '<p>Bis zu fünf Vorschläge stehen als Karten nebeneinander. Wische durch die Reihe und wähle eine Runde aus. Auf der Karte siehst du jeweils den Verlauf des ausgewählten Vorschlags.</p>'
             '<p>Entfernung, Dauer, Aufstieg und die kurze Beschreibung helfen bei der Auswahl. Schau auch auf die Hinweise zu Straßenabschnitten und Wegen. Über „Wunsch ändern“ kannst du die Suche anpassen.</p>'
             '[[shots:rundtour-vorschlaege]]'),
            ('Die Runde im Plan öffnen',
             '<p>Mit <strong>„Im Plan öffnen“</strong> wird der Vorschlag zu deinem Plan. Prüfe den Weg, das Höhenprofil und die Streckenhinweise. Du kannst Zwischenstopps ergänzen oder den Verlauf ändern.</p>'
             '<p>Warte vor einer Offline-Tour, bis die benötigten Karten und Daten vollständig geladen sind. Dann kannst du starten. <a href="/hilfe/offline/#vorbereiten">Offline-Tour vorbereiten</a>.</p>'),
            ('Wenn keine passende Runde erscheint',
             '<p>Versuche einen anderen Startpunkt, eine andere Zeit oder Länge und prüfe die gewählte Aktivität. Die Vorschläge hängen vom nutzbaren Wegenetz und den verfügbaren Gebietsdaten ab. Fehlende Daten müssen zunächst über eine Internetverbindung geladen werden.</p>'),
        ],
    ),
    (
        'mehrtagestouren', 'Eine Mehrtagestour planen',
        'Eigene Pläne und GPX-Tracks verbinden, Tagesenden festlegen und Hotels einbauen.',
        'Mehrtagestour Mehrtagesplaner Etappen GPX anhängen Hotel Übernachtung graue Punkte Mond',
        [
            ('Eine Reise wächst aus deiner Route',
             '<p>Du möchtest mit dem Rad von München nach Venedig. Die Richtung steht, die Tagesetappen dürfen sich beim Planen ergeben. Im Browserplaner machst du aus einer Route eine Mehrtagestour. Auf dem verbundenen Handy wählst du später den jeweiligen Tag.</p>'
             '<p>Das Beispiel funktioniert genauso für eine mehrtägige Wanderung. Öffne <a href="https://plan.onpath.earth/">den Browserplaner</a> und klicke oben auf <strong>„Mehrtagestour“</strong>.</p>'),
            ('Mit einem eigenen Plan oder einer GPX-Datei beginnen',
             '<p>Im ersten Schritt wählst du <strong>„GPX-Track laden“</strong> oder <strong>„Gespeicherte Route öffnen“</strong>. So wird eine vorhandene Strecke zur Grundlage deiner Reise.</p>'
             '<p>Du hast deine Route bereits selbst auf der Karte geplant? Klicke oben auf <strong>„Mehrtagestour“</strong>: Der offene Plan wird zur Grundlage deiner Reise. Alternativ speicherst du deinen Plan und öffnest ihn später über <strong>„Gespeicherte Route öffnen“</strong>.</p>'
             '<p>Bei einem GPX-Track kannst du Anfang und Ende auf der Linie oder im Höhenprofil verschieben. Ausgesparte Teile werden grau. Übernimm den gewünschten Abschnitt als bearbeitbaren Plan und prüfe den berechneten Verlauf. Die ursprüngliche Datei bleibt erhalten.</p>'
             '[[shots:mehrtage-start]]'),
            ('Eine weitere Strecke anhängen',
             '<p>Dein erster GPX-Track reicht nur bis zum Brenner? Unter <strong>„Noch etwas anhängen“</strong> lädst du die nächste Datei, etwa vom Brenner nach Venedig. Schneide sie bei Bedarf zu und wähle <strong>„An die Route anhängen“</strong>. Auch eine gespeicherte Route lässt sich hier ergänzen.</p>'
             '<p>OnPath setzt die zusätzliche Strecke hinter das bisherige Ende. Läuft der geladene Track in die andere Richtung, dreht OnPath ihn für den Anschluss um, wenn sein Ende näher liegt. Prüfe den Gesamtweg und die Verbindung zwischen den Abschnitten. Die Tagesetappen legst du anschließend fest.</p>'),
            ('Tage und tägliche Grenzen festlegen',
             '<p>Wähle <strong>„Weiter: Tage festlegen“</strong> und gib deiner Reise einen Namen. Unter „Höchstens pro Tag“ kannst du Grenzen für Dauer und Aufstieg eintragen. Daraus schlägt OnPath eine Tageszahl vor. Mit Plus und Minus passt du sie an.</p>'
             '<p>Nehmen wir sechs Tage. Nach „Fertig“ siehst du die Etappen mit Entfernung, Aufstieg und geschätzter Zeit. Liegt ein Tag über einer deiner Grenzen, hebt OnPath den betreffenden Wert orange hervor.</p>'
             '[[shots:mehrtage-tage]]'),
            ('Der Clou mit den schwebenden grauen Tagesenden',
             '<p>Für sechs Tage schlägt OnPath fünf Übernachtungsstellen vor. Die <strong>hellgrauen Mondsymbole</strong> zeigen, wo deine Tage vorläufig enden könnten. Diese Nächte sind noch offen.</p>'
             '<p>Änderst du den Weg, die Tageszahl oder eine Übernachtung, verteilt OnPath die noch offenen Tagesenden neu. Dabei berücksichtigt es deine Grenzen für Zeit und Aufstieg, soweit die Strecke das zulässt. Ohne Grenzen orientiert sich die Verteilung an ähnlich langen Tagesetappen nach Zeit.</p>'
             '<p>Die grauen Symbole zeigen mögliche Tagesenden auf dem bereits berechneten Weg. Du kannst deine Reise damit Schritt für Schritt festlegen, während OnPath die offenen Etappen neu verteilt. Die offenen Tagesenden gehören zum Plan und kommen mit aufs Handy, ebenso die Einstellung „Wanderrouten folgen“ beziehungsweise „Radrouten folgen“.</p>'
             '[[shots:mehrtage-uebersicht]]'),
            ('Aus einem Vorschlag wird deine Übernachtung',
             '<p>Ein Ort gefällt dir als Tagesziel? Klicke dort auf die Route und wähle <strong>„Als Übernachtung“</strong>. Das Symbol wird ein <strong>blauer Mond</strong>. Diese Stelle ist jetzt von dir festgelegt. Die übrigen grauen Vorschläge verteilen sich darum herum neu.</p>'
             '<p>Du kannst auch einen grauen Mond an die gewünschte Stelle ziehen. Beim Ablegen wird daraus eine blaue Übernachtung. Beim Neuverteilen der grauen Vorschläge bleiben deine blauen Übernachtungen und hinterlegten Hotels an ihren gewählten Orten.</p>'),
            ('Dein Hotel in die Route aufnehmen',
             '<p>Für die zweite Nacht hast du ein Hotel gebucht. Öffne das Übernachtungssymbol und wähle <strong>„Hotel hinterlegen“</strong>. Suche den Namen oder füge die Adresse beziehungsweise einen Google-Maps- oder Booking-Link ein. Wähle den passenden Treffer und prüfe seinen Standort. Falls der Link keinen passenden Treffer ergibt, suche mit Hotelname oder Adresse.</p>'
             '<p>Das Symbol wird zum <strong>grünen Bett</strong>. OnPath führt die Route bis zum Hotel und berücksichtigt den zusätzlichen Weg in der Tagesetappe.</p>'
             '<p>Hast du das Hotel zuerst über die Ortssuche gefunden, wähle dort <strong>„Als Übernachtung“</strong>. OnPath nimmt es an der passenden Stelle in die Route auf und macht daraus eine Nacht mit diesem Hotel.</p>'
             '<p>Ändern sich deine Pläne, kannst du „Hotel ändern“ oder „Hotel entfernen“ wählen. Beim Entfernen des Hotels bleibt die Übernachtung als blauer Mond auf der Route bestehen. Mit „Übernachtung entfernen“ gibst du auch das Tagesende wieder frei.</p>'),
            ('Speichern und auf dem Handy einen Tag wählen',
             '<p>Speichere die Mehrtagestour wie jeden anderen Plan. Über die <a href="/hilfe/route-planen/#koppeln">Verbindung von Browser und Handy</a> kommt sie in deine App. Dort liegt sie unter „Meine Touren“ als eine Tour mit der Zahl ihrer Tage, etwa „6 Tage“. Ein Tipp darauf zeigt die Tage und fragt: „Welchen Tag möchtest du öffnen?“ Die Zeiten der Tage sind dieselben wie im Planer, sobald die Tour dort neu gespeichert ist.</p>'
             '<p>Öffnest du einen Tag, lädt OnPath die Karten aller Tage der Reise von selbst, den nächsten Tag zuerst. Warten musst du nur auf den geöffneten Tag, den Rest lädt OnPath im Hintergrund. Ist „Karten auch über Mobilfunk laden“ ausgeschaltet, wartet der Download im Mobilfunk auf WLAN, bis du „Jetzt über Mobilfunk laden“ tippst. Warte vor dem Start ohne Netz, bis die benötigten Daten vollständig geladen sind.</p>'
             '[[shots:mehrtage-karte,mehrtage-handy]]'
             '<p>Morgens tippst du zum Beispiel auf Tag 2. Der Tag kommt in deinen Plan, oben steht „Tag 2 von 6“. Prüfe den Tagesplan und starte mit „Los geht’s“. Den nächsten Tag öffnest du wieder über „Meine Touren“. Gefahrene Tage bekommen dort einen Haken.</p>'
             '<p>Änderst du Punkte eines Tages und bleiben Start und Ziel gleich, übernimmt OnPath den Tag beim Speichern in die Reise. Änderst du Start, Ziel, Aktivität, Schwierigkeit oder die Wegewahl, wird daraus eine eigene Tour; die Reise bleibt unverändert. Die ganze Reise änderst du im Planer.</p>'),
        ],
    ),
]

HELP_EN = [
    (
        'round-trips', 'Find a round trip that suits you',
        'Choose a start, set your preferences and turn a suggestion into a plan.',
        'round trip loop suggestions hiking cycling time ascent cafe water',
        [
            ('A loop for a free afternoon',
             '<p>You have a few hours and want to finish where you started. OnPath calculates round trips for your activity, the time or length you want and the climbing. You can do this on your phone and in the browser planner.</p>'),
            ('Choose your start and preferences',
             '<p>Begin with an empty plan. Press and hold your starting point on the map and choose <strong>“Suggest round trips”</strong>. Check the activity and, for hiking, the difficulty.</p>'
             '[[shots:rundtour-start]]'
             '<p>Use − and + to set a <strong>time or a length</strong> and, if you like, the climbing: from “as flat as possible” to 1500 m. Under <strong>“Preferences”</strong>, choose a summit, water, a view, a place for a break or culture.</p>'
             '[[shots:rundtour-wunsch]]'),
            ('Browse the suggestions',
             '<p>Up to five suggestions appear as cards side by side. Swipe through the row and select a trip. The map shows the course of the selected suggestion.</p>'
             '<p>Distance, time, climbing and a short description help you choose. Check the road and path notes too. Use “Change preferences” to adjust your search.</p>'
             '[[shots:rundtour-vorschlaege]]'),
            ('Open the loop in Plan',
             '<p>Choose <strong>“Open in Plan”</strong> to turn the suggestion into your plan. Check the course, elevation profile and route notices. You can add stops or change the route.</p>'
             '<p>Before a tour without reception, wait until the required maps and data have finished downloading. Then you can set off. <a href="/help/offline/#prepare">Prepare for a tour without reception</a>.</p>'),
            ('If no suitable loop appears',
             '<p>Try a different start, time or length and check your activity. Suggestions depend on the usable paths and area data available. Missing data needs an internet connection to download first.</p>'),
        ],
    ),
    (
        'multi-day-tours', 'Plan a multi-day tour',
        'Combine plans and GPX tracks, choose overnight stops and add hotels.',
        'multi day tour stages GPX append join hotel overnight gray points moon',
        [
            ('Build a journey around your route',
             '<p>You want to cycle from Munich to Venice. You know the direction, and the daily stages can take shape as you plan. Turn a route into a multi-day tour in the browser planner. Later, choose each day on your connected phone.</p>'
             '<p>The example works just as well for a multi-day hike. Open <a href="https://plan.onpath.earth/">the browser planner</a> and click <strong>“Multi-day tour”</strong> at the top.</p>'),
            ('Start with your own plan or a GPX file',
             '<p>In the first step, choose <strong>“Load GPX track”</strong> or <strong>“Open saved plan”</strong>. An existing route can become the basis of your journey.</p>'
             '<p>Already planned your route on the map? Click <strong>“Multi-day tour”</strong> at the top: the open plan becomes the base of your trip. Or save your plan and open it later with <strong>“Open saved plan”</strong>.</p>'
             '<p>For a GPX track, move the start and end on the line or in the elevation profile. Excluded sections turn gray. Turn the section you want into an editable plan and check the calculated route. Your original file is kept.</p>'
             '[[shots:mehrtage-start]]'),
            ('Append another route',
             '<p>Does your first GPX track end at the Brenner Pass? Under <strong>“Append more”</strong>, load the next file, perhaps from the Brenner Pass to Venice. Trim it if needed and choose <strong>“Append to the route”</strong>. You can also add a saved route here.</p>'
             '<p>OnPath adds the extra route after the current end. If a loaded track runs the other way, it reverses the track when its end is closer to the connection. Check the whole route and the join. Choose the daily stages afterwards.</p>'),
            ('Set your days and daily limits',
             '<p>Choose <strong>“Next: set the days”</strong> and name your journey. Set daily limits for time and climbing. OnPath suggests a number of days from those limits. Adjust it with plus and minus.</p>'
             '<p>Suppose you choose six days. After “Done”, the overview shows distance, climbing and estimated time for each stage. If a day exceeds a limit, OnPath highlights that value in orange.</p>'
             '[[shots:mehrtage-tage]]'),
            ('How the floating gray day ends work',
             '<p>For six days, OnPath suggests five overnight stops. The <strong>light gray moon symbols</strong> show where each day could end. Those nights are still open.</p>'
             '<p>Change the route, the number of days or an overnight stop, and OnPath redistributes the day ends that are still open. It considers your time and climbing limits where the route allows. Without limits, it aims for days of similar duration.</p>'
             '<p>The gray symbols suggest day ends along the route already calculated. You can settle your plans a little at a time while OnPath redistributes the open stages. Open day ends belong to the plan and come to your phone with it, as does the setting for following signed routes.</p>'
             '[[shots:mehrtage-uebersicht]]'),
            ('Choose an overnight stop',
             '<p>Found a place where you want to end the day? Click the route there and choose <strong>“Set as overnight stop”</strong>. The symbol becomes a <strong>blue moon</strong>. You have chosen that location, and the remaining gray suggestions redistribute around it.</p>'
             '<p>You can also drag a gray moon to the place you want. On release it becomes a blue overnight stop. Your blue overnight stops and hotels stay where you chose them when OnPath redistributes the gray suggestions.</p>'),
            ('Bring your hotel into the route',
             '<p>You have booked a hotel for the second night. Open the overnight symbol and choose <strong>“Add hotel”</strong>. Search by name or paste its address, a Google Maps link or a Booking link. Choose the matching result and check its location. If a link gives no suitable result, search by hotel name or address.</p>'
             '<p>The symbol becomes a <strong>green bed</strong>. OnPath routes you to the hotel and includes the extra distance in the daily stage.</p>'
             '<p>Found the hotel through the place search first? Choose <strong>“Set as overnight stop”</strong> there. OnPath adds it to the route where it fits and makes it a night with that hotel.</p>'
             '<p>If your plans change, choose “Change hotel” or “Remove hotel”. Removing the hotel keeps an overnight stop on the route as a blue moon. “Remove overnight stop” also frees that day end.</p>'),
            ('Save and choose a day on your phone',
             '<p>Save the multi-day tour like any other plan. <a href="/help/planning/#pair">Connect your browser and phone</a> to bring it into the app, where it appears in “My tours” as one tour with its number of days. Tap it to see the days and choose the one to open. The day times match the planner once the tour has been saved there again.</p>'
             '<p>When you open a day, OnPath downloads the maps for every day of the journey by itself, the next day first. You only wait for the day you opened; the rest downloads in the background. If “Download maps on mobile data too” is off, the download waits for Wi-Fi until you tap “Load now over mobile data”. Before setting off offline, wait for the required data to finish downloading.</p>'
             '[[shots:mehrtage-karte,mehrtage-handy]]'
             '<p>In the morning, tap day 2, for example. The day goes into your plan, and the top of the plan shows which day of how many it is. Check the day’s plan, then start with “Let’s go”. Open the next day from “My tours” again; days you have done get a tick there.</p>'
             '<p>If you change points of a day and its start and goal stay the same, saving writes the day back into the journey. If you change its start, goal, activity, difficulty or route setting, it becomes a separate tour and the journey stays unchanged. You change the whole journey in the planner.</p>'),
        ],
    ),
]
