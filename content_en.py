"""Approved public product copy. No internal plans or marketing research."""
ARTICLES = {
 '/hiking/': ('Time for your own trail.', 'Plan a walk that suits you, from a local woodland loop to a day in the hills.', [
 ('Choose a destination, find a route', 'Search for a village, a hut or another destination. Add stops you want to visit. OnPath connects the points along paths and shows distance, climbing and estimated time.'),
 ('Choose the difficulty', 'For hiking, choose a level from T1 to T5. The planner avoids paths marked above that level and excludes via ferratas. This relies on the available map data: weather, closures, conditions and your own experience still matter.'),
 ('Change your mind along the way', 'A hut is closed or you want a shorter way home? Edit the remaining plan and continue. Your recording keeps going. With the required maps downloaded, this also works without a connection.'),
 ('An arrival time that adapts', 'After about 15 minutes and one kilometer, the estimate starts using your pace on this outing, separately for uphill, level and downhill sections. It remains an estimate.')]),
 '/cycling/': ('A ride that suits you.', 'A short evening ride, a day out or a route from your local cycling group.', [
 ('Choose your bike', 'Select Bike, Gravelbike, E-bike, MTB or E-MTB. The activity influences the route. Check surfaces, climbing and any notices about steps, steep sections, pushing or ferries before setting off.'),
 ('Routes from your club or a tour portal', 'If your cycling club or a tour portal provides a GPX file, open it in OnPath and follow the route. A GPX file contains the course of a tour. You do not need an OnPath account.'),
 ('Make room for a stop', 'Add a café or change the way home in a plan made in OnPath. Stop safely before using your phone. Your recording continues while you edit.'),
 ('Use an existing route', 'Follow an imported GPX track as it is, or tap “Make a plan from it” to edit it like your own plan. Download the maps before your ride.')]),
 '/about/': ('Why I am building OnPath.', 'I love being outdoors – and wanted an app that makes planning and changing a tour easy.', [
 ('Who I am', '<img src="/assets/christian.webp" alt="Christian Neuhaus hiking in the mountains" class="me" width="400" height="400">I am Christian Neuhaus and a bit of a nerd: for more than 30 years I have lived and worked with IT. I like trying out new things, build small devices with sensors and cameras, and show children how programming works. Most of all, though, I like being outside – on foot in the mountains or on my bike. OnPath brings both together. For more about my IT background and other projects, visit <a href="https://44-2.de/">44-2.de</a>.'),
 ('It started with my own tours', 'I used Komoot happily for many years. On the way, though, the same things kept bothering me: changing the route on the phone, planning again without signal, simply carrying on after a break. Once my plan even changed in my pocket. OnPath is my attempt to make this simpler. It is about your way – no profile, feed or leaderboards.'),
 ('Robust means: no surprises', 'A new route only comes after asking. To change things, you switch to planning on purpose. Every recorded point is saved at once. So a wrong tap or a dead spot does not mess up your day. That is the aim. OnPath is still young and mainly tested by me so far; more testing will show whether it works on your phone and your paths.'),
 ('From idea to implementation', '<p>Change your route without reception, use the app without an account and keep control of your tours. See how OnPath is built to make that possible.</p><p><a class="text-link" href="/under-the-hood/">How OnPath works →</a></p>'),
 ('Built with AI, tested on tours', 'AI helps me write and check OnPath’s code, allowing me to develop the project on my own. On my walks and rides I try out how it works in everyday use. That shapes the next improvements: what needs to work easily on the way, and where should the app stay out of the way?'),
 ('Open and fair', 'The app’s blueprint is public (open source): anyone can see how it works and help. The maps come from the community project OpenStreetMap. Planning, navigating, recording and connecting browser and phone stay free and need no account. Later paid extras are meant to cover costs, pay for my work and include a donation; how this is split should be visible. <a href="/whats-next/">More on funding</a>.')]),
 '/whats-next/': ('Growing one useful step at a time.', 'What you can try today, and what is still being developed.', [
 ('Today: the Android app', 'Plan, navigate, edit your own routes while recording, search places and use GPX files. Prepared areas work offline. The interface supports German and English. This is still an early test version, now in a closed test on Google Play. The public release will follow. <a href="/try/">How to join the test →</a>'),
 ('New: plan on a computer', 'At <a href="https://plan.onpath.earth/">plan.onpath.earth</a> you plan your tour on a big map – free, without an account and without installing anything. The routes are the same as in the app. “3D” shows the route in the terrain and “▶ Fly along” flies it. Then point your phone camera at the QR code and the plan is on your phone.'),
 ('New: spoken directions', '<span class="tag">In the app</span> Hear turn instructions without looking at the screen: OnPath announces turns briefly and in good time – only where you could go wrong. The voice comes from your phone and needs no connection.'),
 ('New: connect browser and phone', '<span class="tag">Available</span> Scan the code on the computer screen once with the OnPath app: your planned tours are then on both devices – encrypted and without an OnPath account. You can disconnect at any time. <a href="/help/planning/#pair">How to connect →</a>'),
 ('New: share your location', '<span class="tag">In the app</span> On your way you send a link, and whoever opens it sees in the browser where you are – your family at home, for example. Encrypted, one way only and only while you share. <a href="/help/share-location/">How to share your location →</a>'),
 ('New: our own place search', '<span class="tag">In the app and planner</span> Places, huts, stations and addresses now come from our own search. It understands typos and words like “hut” or “cable car”, and online a country helps too, such as “Santo Antão Cape Verde”. We can look after it ourselves, and we hope it will keep getting better over time. In downloaded areas your phone still searches without a connection too. <a href="/help/places/">How to find places →</a>'),
 ('New: more places on the map', '<span class="tag">In the app and planner</span> Ferry landings, tram stops, via ferratas and rescue points get signs of their own. There are also more lifts, funiculars, observation towers and drinking-water points, and the search finds more alpine pastures. The new places appear step by step, area by area.'),
 ('New: names as on site', '<span class="tag">In the app and planner</span> Huts, lifts and places are on the map with the name you read on the sign, such as “Rifugio Boé”, and in small print below in your language. The search finds both. This too comes step by step, area by area.'),
 ('The core stays free', 'Planning, navigation, recording, offline route changes with downloaded maps and connecting browser and phone remain free and need no OnPath account. Your tours can be kept as normal files and used in other apps.'),
 ('Costs, development and a donation', 'Future paid extras – for example an account that backs up your tours – should help cover operating costs, compensate some development work and contribute a share to a charitable organization. Connecting browser and phone stays free and needs no account. A transparent breakdown of income, costs, the developer’s share and donations is planned. Prices, amounts, the organization and payment method are undecided. There is nothing to buy on this site.')]),
 '/project/': ('Open code. Clear information.', 'OnPath is an independent project by Christian Neuhaus.', [
 ('Current status', 'As of 28 December 2026, checked against app version 0.18.25 and the planner at plan.onpath.earth. The closed test on Google Play is running now; see the Try page for how to join.'),
 ('From first tests to public release', '<p><b>Personal invitations – completed.</b> Individual hikers and cyclists tested OnPath by personal invitation.</p><p><b>Closed test group – now.</b> A larger group tests OnPath through Google Play. <a href="/try/">How to join</a>.</p><p><b>Public release – later.</b> After testing, OnPath is meant to become generally available on Google Play. The test group will then no longer be needed.</p>'),
 ('Image credits', 'Home page photograph: Christian Neuhaus, near Vellau (South Tyrol). Portrait: Christian Neuhaus, private. The screen images are real captures of the app (with a simulated ride) and of the planner. The logo follows the original app artwork.'),
 ('Code and maps', 'How app, planner and maps work together: <a href="/under-the-hood/">Under the hood</a>. App source: happychriss/OnPath, Apache 2.0. Maps and search: <a href="https://www.openstreetmap.org/copyright">© OpenStreetMap contributors</a>, data under the ODbL; places in the search also from the Overture Maps Foundation. <a href="https://github.com/happychriss/OnPath/blob/main/DATA-LICENSE.md">How we build the maps and the search index from it</a> is open on GitHub; we provide the files on request. Map schema: <a href="https://openmaptiles.org/">© OpenMapTiles</a>. Routing uses BRouter. Manrope font © The Manrope Project Authors, SIL Open Font License 1.1.'),
 ('Elevation data', '<p>Terrain, contour lines and hillshading in the app and the planner come from <a href="https://registry.opendata.aws/terrain-tiles/">Terrain Tiles</a> (Mapzen/Tilezen, AWS Open Data). The sources with their required attributions, in their original wording:</p><ul class="credit-list"><li>ArcticDEM terrain data DEM(s) were created from DigitalGlobe, Inc., imagery and funded under National Science Foundation awards 1043681, 1559691, and 1542736</li><li>Australia terrain data © Commonwealth of Australia (Geoscience Australia) 2017</li><li>Austria terrain data © offene Daten Österreichs – Digitales Geländemodell (DGM) Österreich</li><li>Canada terrain data contains information licensed under the Open Government Licence – Canada</li><li>Europe terrain data produced using Copernicus data and information funded by the European Union - EU-DEM layers</li><li>Global ETOPO1 terrain data U.S. National Oceanic and Atmospheric Administration</li><li>Mexico terrain data source: INEGI, Continental relief, 2016</li><li>New Zealand terrain data Copyright 2011 Crown copyright (c) Land Information New Zealand and the New Zealand Government (All rights reserved)</li><li>Norway terrain data © Kartverket</li><li>United Kingdom terrain data © Environment Agency copyright and/or database right 2015. All rights reserved</li><li>United States 3DEP (formerly NED) and global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey</li></ul>'),
 ('Independent', 'OnPath is not affiliated with Komoot or Google. No endorsement or partnership is claimed.')]),

}
from contribution_content import CONTRIBUTE_EN
ARTICLES['/contribute/'] = CONTRIBUTE_EN

HELP_EN = [('getting-started',
  'Your first tour',
  'Install, prepare an area and plan a short route.',
  'start install location android',
  [('Prepare at home',
    'OnPath needs Android 8 or newer. OnPath is in a closed test on Google Play; <a '
    'href="/try/">two steps get you in</a>. On first start, OnPath welcomes you and then helps you set up your phone, beginning with location access. Allow it for navigation and recording; the map of your area then downloads by itself. Your exact location and your tours stay on your phone; you decide what you share. Plan while connected, '
    'preferably at home on Wi-Fi. OnPath downloads the required maps and its place and address database automatically. '
    'Wait for the download to finish and check Settings → Offline maps. A new area can take a few minutes. <a '
    'href="/help/offline/#prepare">Offline preparation in detail →</a>'),
   ('Plan a familiar route',
    'At the bottom of the map is the search card. Choose your activity there, for example “Hike · T2”. Then tap “Where to?” and search for your destination, or hold it on the map and choose “Set as destination” to plan from your location. '
    'A short tap does not set a new destination, preventing accidental changes. To start elsewhere, hold the start '
    'point and choose “Set as start”, then add your destination and stops. Check distance, climbing, time and route '
    'hints. Wait for the required maps to finish downloading and begin with a short, familiar route.'),
   ('Let’s go',
    'Tap “Let’s go”. OnPath guides you and records your tour. A plan you have not saved yet is saved in “My tours” → '
    '“Planned”; a saved tour stays as you saved it. On the '
    'way the bar at the bottom is locked against pocket taps: press and hold “Pause” or “Plan” for half a second until the button fills; the bar then stays open for 20 seconds. Set how long to hold in Settings → Navigation.')]),
 ('offline',
  'Without a connection',
  'Download your maps before you head out.',
  'map internet download wifi offline',
  [('What works offline',
    'OnPath automatically downloads maps for your route and its surroundings while you plan, including its place and '
    'address database. In fully downloaded areas, you can search addresses and places, plan, navigate and recalculate '
    'routes directly on your phone. When you are connected, results from our own online search are added; the search on your phone does not need them. Google Maps is a separate service with its own downloaded areas and offline capabilities.'),
   ('Before leaving',
    '<p>Plan while connected, preferably on Wi-Fi. Wait for automatic downloads to finish and include larger detours and '
    'the return route. Check Settings → Offline maps. Try search and a small route change with mobile data and Wi-Fi '
    'switched off, leaving location enabled. Downloaded areas stay on your phone. A detour beyond them needs a '
    'connection to fetch more data; the initial download must also finish before you leave reception.</p>'
    '<p>On Wi-Fi your maps stay up to date by themselves: once a day OnPath fetches newer maps of your areas. You can turn '
    'this off in Settings → Offline maps.</p><p>If a map takes a while, tap “OK” and keep planning. The download carries on. The top right says what is loading and '
    'how much, for example “Loading route · 8 of 23 MB”, then “Loading surroundings”. Tap it to see the window again. '
    'From about 300 MB, OnPath asks once before downloading.</p><p>Before you set off, OnPath checks that the maps for the route '
    'and its surroundings are there (10 km on foot, 20 km by bike). If some are missing, it says “Maps not complete yet”, with '
    'a bar, the size and the time left while they load. You choose:</p><ul><li><b>“Go with map gaps”:</b> you start right away. '
    'Missing maps keep loading on the way while you are online, and appear by themselves.</li><li><b>“Wait for maps”:</b> you stay '
    'in the plan. OnPath tells you “Maps complete”, then you start with “Let’s go”.</li></ul><p>For a tour without reception, wait '
    'until everything has loaded. In the navigation the offline sign sits at the bottom left above the scale, with the same '
    'states as in Plan: available offline, loading or incomplete.</p>'),
   ('What still needs internet',
    'New areas, additional online search and Google Maps information need a connection. Preparing a new area can take '
    'a few minutes. Missing data cannot be downloaded in a dead zone. Settings → Privacy in the app says which data is needed for what: a short paragraph for everything you do, such as using '
    'maps, searching for places or sharing your location. <a href="/privacy/">More on privacy</a>.')]),
 ('planning',
  'Plan your own route',
  'Set points and check the way ahead.',
  'plan points difficulty climbing surface',
  [('Choose an activity',
    'Tap the activity button on the map and choose Bike, Gravelbike, E-bike, MTB, E-MTB or Hike – for hiking T1 to T5 right below. OnPath adapts route choices to your activity, considering '
    'surfaces and busy roads for cycling. A touring bike is planned differently from a gravel bike or MTB. Hiking also '
    'has a difficulty setting using the SAC hiking scale. <a href="#difficulty">Difficulty levels explained →</a>'),
   ('Set and change points',
    'Press a little longer on the map and choose an action, such as “Set as destination” to plan from your location. The menu says what the point becomes: “Set as start”, '
    '“Set as stop” or “Set as destination”. The likeliest one is on top and highlighted; “Suggest round trips” is always last. A short tap '
    'does not set a new destination. Hold an existing point to open its actions. To move it on the map, delete and add '
    'it again. In the expanded point list, drag stops into order or remove them. Undo changes, reverse the route or '
    'make it a round trip. “New plan” starts from scratch. When you add points later, OnPath keeps the stretches it has already '
    'calculated. When a new plan replaces the one you had on your phone, OnPath does not ask: a saved tour stays in “My tours” under “Planned”, '
    'and a changed or never-saved plan is kept there at the top under “Draft”. In the browser planner, OnPath first asks '
    '“Save plan?” if the open plan has changes; “Discard” moves it to the recycle bin. Undo starts afresh whenever you open a tour, '
    'a day or a link.'),
   ('Check the route',
    'Pull the plan panel up to inspect the elevation profile, surfaces and path types. The profile marks your start, stops '
    'and destination; the stronger the green, the steeper. A sign at the top right shows '
    'when everything for the route is on your phone. If the route cannot reach a point, OnPath says what would, such as '
    '“② only reachable at T2 or above”; tap it to see the place. Depending on activity, route '
    'hints include steep sections, pushing, steps, demanding hiking sections, ferries, construction, fords and certain '
    'barriers for bikes. Tap a hint to see the affected places on the map. Check ferry times yourself; '
    'construction may mean a closure. If a ferry is much the shorter way, the route takes it and the map draws that '
    'stretch as a ferry. To do without ferries, turn on “Avoid ferries”: in the app under Settings → Plan, in the browser '
    'planner with the activity. The setting belongs to the plan; the browser planner then shows “Ferries avoided”. Hints depend on available map entries and are not a complete list of current '
    'hazards. If a point can only be reached by a detour, OnPath gives its length, for example “17.4 km detour needed, ② only '
    'reachable with Hiking T2 or above” or “② adds a 2.8 km detour – shorter with Hiking T2”. If OnPath finds no way at all to a point, it draws that stretch as a red dashed line and a red line of text names the '
    'point, for example “Destination not reachable”. A dashed line is not a path you can walk or ride. Check that point and choose another '
    'approach if needed. Signs and conditions on the ground take priority.'),
   ('Choose the difficulty: SAC T1 to T5',
    'OnPath uses the Swiss Alpine Club’s SAC hiking scale. Choose T1 (hiking), T2 (mountain hiking), T3 (demanding '
    'mountain hiking), T4 (alpine hiking) or T5 (demanding alpine hiking). Higher grades require more sure-footedness, '
    'a head for heights, navigation skills and alpine experience. Planning avoids paths above your level and via '
    'ferratas. If a route still contains a section marked as harder, OnPath shows a hint. OpenStreetMap grades can be '
    'missing or outdated. Check weather, conditions and your own experience; signs and closures on the ground take '
    'priority.'),
   ('Map colors and signed routes',
    '<p>The display adapts to your activity. Signed cycling and hiking routes lie as a light '
    'mint band under the paths, larger ones with their name. Long-distance routes, including national and international '
    'networks such as EuroVelo, also carry pink dashes. Zoomed out, you see long-distance and regional routes. '
    'Local routes appear as you zoom in. Follow a longer route or combine local paths into an outing. '
    'Cycling maps also indicate surfaces. Colors help with planning; check the route, difficulty and signs too. How '
    'closely a route follows signed hiking or cycling routes is set in the app’s planning settings (less, standard or '
    'more) and in the browser planner next to the activity. The setting belongs to the plan and travels with it '
    'between browser and phone. A different route setting, difficulty or activity makes a different route: a saved plan then counts as not saved.</p>'
    '<p>Small signs show places along the way, such as drinking water, lifts and funiculars, ferry landings, tram stops, '
    'observation towers, via ferratas and rescue points. Huts, lifts and places carry their name as on site, with your language in small print '
    'below. New things reach the maps step by step, area by area. Path names stand above the path, so it stays clear.</p>'),
   ('Plan on a computer and transfer to your phone',
    '<p><a class="text-link" href="https://plan.onpath.earth/">Open the route planner →</a></p>'
    '<ol><li>Open <a href="https://plan.onpath.earth/">plan.onpath.earth</a> on your computer – no account, nothing '
    'to install.</li><li>Set start, destination and stops with the mouse. Open a GPX file with “GPX” at the top, or drag '
    'it onto the map. You see time, elevation '
    'profile and notes as in the app. “3D” shows the route in the terrain, “▶ Fly along” flies it.</li><li>Click “Share” and scan the QR code with your phone camera. The route '
    'opens in OnPath.</li><li>Let the phone download the maps for the route before you head out without '
    'reception.</li></ol>'
    '<p>From a GPX file the planner makes a plan that follows the track. With the eye at the top you can show or hide the '
    '“GPX track” and the “Planned route”; where the track leaves the planned route, it turns red. The plan says how '
    'closely the two match, for example “The planned route follows the track for 94%.”, with the deviations listed '
    'below. Click one to see it on the map.</p>[[shots:web-gpx]]'
    '<p>The planner works in one tab at a time. Open it in a second tab and you carry on there with “Continue here”.</p>'
    '<p>Often plan on the computer? Connect browser and phone once – your planned tours are then on '
    'both. <a href="#pair">How to connect →</a></p><p>Planning several days? <a href="/help/multi-day-tours/">Plan a multi-day trip step by step</a>.</p>'),
   ('Connect browser and phone',
    '<p>Connect once – then your planned tours are in the browser and on your phone, both ways.</p>'
    '<h3>Connect</h3><ol><li>In the browser: click “Connect phone” at the top right, then “Connect phone” again in the window. A QR '
    'code appears.</li><li>On your phone: open OnPath, tap ☰ → “My tours” and “Connect browser” at the top of the list (also in Settings), then “Open camera” and scan the code.</li><li>OnPath shows six check digits. If they match the browser, tap “Connect”. You are then back in “My tours”.</li></ol><p>Scan the code with OnPath, not with the phone’s camera '
    'app – that opens it in the browser. If the browser still opens: Android settings → Apps → OnPath → “Open by '
    'default” → turn on “Open supported links”.</p>[[shots:web-koppeln,app-koppeln]]'
    '<h3>Your planned tours on both</h3><p>At the top right you now see your phone’s name with a green dot. '
    'Clicking “Save” saves the plan and sends it to your phone as well – it appears there under “My '
    'tours”, marked “New” or “Changed”. When the button says “✓ Saved”, everything is there.</p><p>What you '
    'save on your phone comes to the browser’s “My tours” by itself. The phone syncs when the app starts, after a change '
    'and while “My tours” or “Browser sync” is open. During a tour, planned tours wait until the tour is over. '
    'Recorded tours stay on your phone.</p>'
    '<p>OnPath manages up to 500 planned tours across browser and phone together, imported GPX tracks included. '
    'Recorded tours do not count. If there are more when you connect, OnPath tells you how many to delete first.</p>'
    '<p>If the same tour was changed on both devices, both versions are kept, one of them marked “(copy)”. '
    'If you delete a planned tour on one device, it goes to the recycle bin on the other.</p>[[shots:web-verbunden,app-verbunden,app-routen]]'
    '<h3>Disconnect</h3><p>In the browser: click your phone at the top right, then “Disconnect” at the bottom of the window. '
    'Or in the app: Settings → Browser sync → “Disconnect”. Your planned tours stay on both devices.</p>[[shots:app-trennen]]'
    '<p>End-to-end encrypted, no account. Keep the QR code to yourself – whoever scans it sees your planned tours.</p>')]),
 ('change-route',
  'Change the route along the way',
  'Add a stop and keep your recording.',
  'edit change detour route navigation',
  [('Switch to editing',
    'Press and hold “Plan” at the bottom until the button fills. You are back in the plan, with a light blue band at the top; '
    'your recording keeps running. “Pause” pauses recording and guidance; then there is only “Continue” and “End tour”.'),
   ('Adjust the next part',
    'Find a café, say, and tap “Set as stop”, remove a stop or add a new destination, and check the new route. Recalculation works offline when all the required '
    'areas are ready.'),
   ('Continue from here',
    'Tap “Continue” at the bottom to return to navigation. OnPath says once how far it is now; points already '
    'visited are skipped. If you forget and walk on in the plan with the screen off, OnPath reminds you once after '
    'about 150 m, with a vibration and a notification, to go back to the navigation; it never switches by itself. '
    'If you leave the route, OnPath first shows “Off route” while it looks for a way back, then '
    'asks – also by voice – “New route” or “Keep original”. The map shows where the new route differs from the old one. If you would rather not be asked, turn on “Re-plan '
    'automatically when off route” in Settings → Navigation. It is off until you turn it on and works only with the '
    '“Off-route warning”. OnPath then takes the way back without asking and tells you what changed, for example '
    '“New route · 300 m longer”. '
    'No questions while the tour is stopped.')]),
 ('places',
  'Places and Google Maps',
  'Find a café, check details and plan the way there.',
  'google maps search address hut cafe',
  [('Find a place',
    '<p>Search a name or address. OnPath searches its own place and address database on your phone, downloaded '
    'automatically with the maps. It includes streets, house numbers, villages, huts, peaks and stations. In fully downloaded areas this works without reception. When connected, results from our own online search are added, '
    'with the best match on top wherever it comes from. New areas need a '
    'connection to download; not every place or house number is recorded. </p><p><b>Typos are no problem:</b> “Bozn” finds Bozen.</p><p><b>Say what you are looking for:</b> “hut”, “cable car” or “station” '
    'shows the nearest ones around you. Add a place, such as “station Marling”, and OnPath looks there. In the online search a country helps too: “Santo Antão Cape Verde”.</p><p>Places you '
    'picked before and your favorites come up again as you type, also offline.</p><p>Filters below the search help, such as “Food” or '
    '“Sleep” for huts, bivouacs and campsites. Hotels come through the online search.</p>'),
   ('Check details in Google Maps',
    'Open the place details in OnPath and tap “Google Maps ↗” to check opening hours, photos or reviews. Return '
    'to OnPath and add the place as a stop or destination. OnPath calculates the route for your activity.'),
   ('Bring a place from Google Maps',
    'Can’t find a place in OnPath, such as a hotel or a shop? Find it in Google Maps and bring it into the app: tap '
    '“Google Maps ↗” above the keyboard in OnPath’s search, or open Google Maps directly. Find the place there, open it, '
    'choose Share and select OnPath. Check the marked location and use it as your '
    'start, stop or destination. This transfers the place, not a complete Google route. Short links may need a '
    'connection to resolve.'),
   ('Online search and privacy',
    'When you are online, your search text and a position rounded to an area of about 3 × 3 km go to our server. '
    'It stores neither. For a '
    'shared place OnPath may resolve a short Google Maps link at Google and, if its own search finds nothing certain, '
    'ask your phone’s address service (usually Google). When you open Google Maps, Google’s own terms and privacy '
    'policy apply. Opening hours are not guaranteed to be current. <a href="/privacy/">More on privacy</a>.'),
   ('Use a meeting point from a message',
    'Someone sent you a map link or location, for example in Signal? Share the link or message with OnPath through '
    'Android’s Share function. Supported formats include Google Maps and OpenStreetMap links, geo: links and '
    'coordinates. Check the marked place, choose it as your destination or stop, and start navigation when ready. '
    'OnPath does not read chats; it uses only the shared point, not someone else’s running location. The exact steps depend on the '
    'messaging app and link format, and not every format is supported. Short map links may need internet. If a '
    'position was found from an address, check it carefully. Want to show others where you are yourself? '
    '<a href="/help/share-location/">Share your location →</a>')]),
 ('gpx',
  'Open GPX files and keep your tours',
  'Take an existing route with you and keep your own.',
  'gpx import export backup file',
  [('What a GPX file contains',
    'A GPX file holds the line of a route. Many tourist regions, hiking websites and cycling clubs offer tours in this '
    'format, so you can use one tour in different apps.'),
   ('Open a route',
    'Download the file to your phone and open it in OnPath via “My tours” → “Import GPX” or Android’s file manager. '
    'In the browser planner, click “GPX” at the top or drag the file onto the map. '
    'Check the activity and route, then download the maps. Follow the track as it is, or tap “Make a plan from it” to '
    'edit it like your own plan; the way is then recalculated for your activity.'),
   ('Keep your own files',
    'Your tours are stored in the app. OnPath also writes saved plans and completed tours as GPX files in an '
    'accessible folder, Documents/OnPath by default. Choose another folder in Settings → Backup. Android 8–9 needs '
    'storage permission for the default folder; after reinstalling, grant access to a chosen folder again. Use '
    'Android’s file manager to copy the files to a computer, share them or edit them in suitable apps. GPX is an open '
    'format. External edits are not automatically imported back into OnPath. In “My tours” → “Export all (ZIP)”, export all completed '
    'tours together, then choose a save or sharing destination in Android’s Share dialog. A running '
    'recording is not included. Keep another copy off your phone to protect against device loss. OnPath shows a notice '
    'if an automatic backup fails.'
    '<h3>Share a plan with a link</h3><p>Open your plan and choose “Share”. Send the link to your friends. They can open the plan in OnPath, adjust it and start navigation.</p>'
    '<h3>Planned, Done and Draft</h3><p>“Planned” changes only when you save. “Done” holds what you walked or rode: '
    'plan and track. “Draft” holds only what you dropped – the one plan that last left the map unsaved; there you can '
    'plan it again, save it or delete it. “Let’s go” does not overwrite a saved tour either: what you change on the '
    'way is kept with the tour under “Done”. When a row in “My tours” shows a map picture, the list ends with a '
    'line crediting OpenStreetMap for the map pictures.</p>'
    '<h3>Plan, tour, route and track</h3><ul><li><b>Plan:</b> what you intend to do and save. Saved plans are in “My tours” under “Planned”.</li>'
    '<li><b>Tour:</b> what you are doing or have done. Completed tours are under “Done”.</li>'
    '<li><b>Route:</b> the calculated way on the map.</li>'
    '<li><b>Track:</b> the recorded line of a tour or of a GPX file.</li></ul>')]),
 ('troubleshooting',
  'If something goes wrong',
  'Missing maps, location problems and feedback.',
  'problem error gps battery map diagnostics',
  [('Maps are missing',
    'Check your connection and download status. A first request for a new area may take longer. Missing maps cannot be '
    'fetched without internet.'),
   ('Your position is missing',
    'Check Android’s location setting and the app’s permission. Wait outdoors for a usable position; dense trees, '
    'buildings and valleys can reduce accuracy.'),
   ('Report a problem',
    'Note your phone model, app version, what you tried and what happened. You can create a file with more details in '
    'Settings → Diagnostics → “Send problem report”. Nothing is sent automatically. Check it for private tour '
    'information before sharing.'),
   ('Continue an interrupted tour',
    'OnPath saves recorded points continuously and keeps the navigation state on the phone. If the app is stopped, the '
    'phone restarts or recording is interrupted, reopen OnPath. In the unfinished-tour dialog, choose “Continue” to '
    'carry on, “Save” to keep the recorded part, or “Delete” to discard it deliberately. Time while the phone was off '
    'cannot be recorded afterwards. Repeated interruptions may be caused by Android battery restrictions. <a '
    'href="/help/battery-backup/#background">Check background settings →</a>')]),
 ('navigation',
  'Follow the way',
  'Junctions, arrival time and ending your tour.',
  'left right vibration recording time lock screen',
  [('Before a turn',
    'OnPath shows the next turn at the top and as an arrow on the route, and gives cues where you could take the wrong way. Spoken directions give the '
    'direction and, where the map knows it, the name of the street or path, for example “In 100 meters, turn right onto '
    'Laurinstraße.” Without a name they give the type of way or just the direction. On a bike, OnPath says “Cross the '
    'junction, then 2 km on.” at crossings you ride straight over; on foot it says “Straight on.” at a lone side path. The voice comes from your phone and works without reception '
    'with an installed offline voice. In Settings → Navigation → “Hints along the route”, set “Turn hints” to Off, Vibration '
    'or Voice; “Test voice” lets you hear it first. One vibration means left, two mean right. How clearly you feel them '
    'depends on your phone and where you carry it. Test on a familiar route. If you are still far from the start, OnPath asks “Guide you to the start?”; “Guide me” shows you the way there.'),
   ('Lock screen and time',
    'The notification shows the next junction and estimated arrival. After about 15 minutes and one kilometer, the '
    'estimate starts adapting to your pace, separately uphill, on level ground and downhill. It remains an estimate. '
    'On the handlebar, the rest view shows direction, distance, time to go, arrival and the meters still to climb in large type; the map returns before the turn.'),
   ('Finish deliberately',
    'Press and hold “Pause” and tap “End tour”. At the destination OnPath asks by itself: “Keep going” or “End tour”. OnPath then asks '
    '“End tour?”: “Save tour” puts it in “My tours” → “Done”. Press and hold “Delete” for a second to move it to the recycle bin for 30 days; “Cancel” keeps the tour going. Keep your tour without questions about uploading photos, '
    'sharing or ratings. Locking the phone does not end recording. If OnPath detected a bus or cable-car section, '
    'review how it should count. <a href="#rides">Review detected rides →</a>'
    '<h3>Plan and track stay together</h3><p>If you walk or ride a planned tour, OnPath saves it under “Done” with both: the plan, as you may have changed it on the way, and your recorded track. Open the plan again from the tour’s ⋮ menu, to share it or to do the tour again. You can export the track as GPX.</p>'),
   ('Review bus and cable-car sections',
    'OnPath recognizes sections likely traveled by vehicle or lift. When finishing, review them and decide whether '
    'they count towards distance and time. Detection is a suggestion for you to check. You can change them again '
    'later via ⋮ → “Edit rides” on the saved tour.')]),
 ('battery-backup',
  'Battery and backup',
  'Keep recording and keep a second copy of your tours.',
  'battery backup zip recycle bin android background samsung xiaomi huawei honor oneplus oppo',
  [('Background restrictions',
    '<p>If recording stops, check location permissions, notifications and the battery setting under Settings → Apps → OnPath.</p><h3 id="samsung">Samsung: recording with the screen locked</h3><p>Menu names can vary slightly by Galaxy model and Android version.</p><ol><li><b>Allow unrestricted use.</b> Open Settings → Apps → OnPath → Battery and select “Unrestricted”.</li><li><b>Check sleeping apps.</b> Open Settings → Battery → Background usage limits. On older phones, go through Battery and device care → Battery. Remove OnPath from “Sleeping apps” and “Deep sleeping apps” if listed. Add OnPath to “Never sleeping apps” if it is available to select there.</li></ol><p>Then start a short test tour and lock the screen. Afterwards, check that your tour was still recorded.</p><p>More help: <a href="https://www.samsung.com/us/support/troubleshoot/TSG10001337/">Samsung Support</a> and <a href="https://dontkillmyapp.com/samsung">the Samsung guide at dontkillmyapp</a>.</p><h3 id="other-phones">Other phones</h3><p>For other brands, see the manufacturer guides by the Urbandroid Team at <a href="https://dontkillmyapp.com/">dontkillmyapp.com</a>: <a id="xiaomi" href="https://dontkillmyapp.com/xiaomi">Xiaomi, Redmi and POCO</a> · <a id="huawei" href="https://dontkillmyapp.com/huawei">Huawei and Honor</a> · <a id="oneplus" href="https://dontkillmyapp.com/oneplus">OnePlus</a>. You can also choose further manufacturers there.</p>'),
   ('Before a long day',
    'Charge your phone and consider a power bank. Battery use has not been measured across many devices. Screen use '
    'and reception affect runtime. When the phone lies still, for example during a long break, the motion sensor decides: '
    'after an hour without moving, OnPath switches GPS off until you move again. The recording carries on. If the battery runs low on the way, <a href="#save-battery">battery saving</a> helps.'),
   ('Save battery',
    '<p>On a long tour the battery can run low. With battery saving on, OnPath uses less power and still guides you.</p>'
    '<h3>What it does</h3><p>GPS measures less often: every 30 seconds on foot, every 10 seconds by bike, instead of every second. Shortly before the next turn and when you leave the route, it measures every second again, so you do not miss the turn. If you share your location, OnPath sends it less often; sharing stays on. Screen, voice directions and recording carry on as usual.</p>'
    '<h3>What it costs</h3><p>If you leave the route on a straight stretch, OnPath notices up to 30 seconds later, by bike up to 10 seconds. Your recorded track becomes coarser and cuts corners, so distance and climbing may differ a little. Whoever has your link sees your position update less often.</p>'
    '<h3>When OnPath asks</h3><p>When you navigate to a goal, OnPath estimates after about half an hour how fast your battery is draining. If you would reach the goal with less than 10 %, the app asks you once whether to save battery. Saying yes opens the settings at the switch; saying no leaves everything as it is. While the phone is charging, OnPath does not estimate.</p>'
    '<h3>Switch it on yourself</h3><p>You can switch battery saving on yourself at any time, also on the way, in the battery group of the settings (⚙). It only applies to the current tour; when the tour ends, it is off again. If you switch it on before you start, it applies to the next tour. While saving, the navigation shows a note that it is on.</p>'
    '<p>How much battery it saves depends on your phone, display and signal. It does not replace a power bank.</p>'),
   ('A second copy',
    'OnPath writes additional GPX files to Documents/OnPath by default; choose another folder in Settings → Backup. '
    'Copy important files to a computer or other storage. A copy on the same phone does not protect against losing it. '
    'In “My tours” → “Export all (ZIP)” export all completed tours together to save or share. Deleted tours stay in the recycle '
    'bin for 30 days. After reinstalling, select the existing backup folder to restore and grant access again. <a '
    'href="/help/gpx/#your-files">Find and export your files →</a>')])]

from feature_help import HELP_EN as FEATURE_HELP_EN
HELP_EN.extend(FEATURE_HELP_EN)
from live_help import HELP_EN as LIVE_HELP_EN
HELP_EN.extend(LIVE_HELP_EN)

from legal_content import EN_LEGAL, EN_PRIVACY
ARTICLES['/legal/']=('Legal notice','Provider and contact for OnPath.',EN_LEGAL)
ARTICLES['/privacy/']=('Privacy notice','Website and Android app processing, explained separately.',EN_PRIVACY)
