"""Under the hood: architecture and release overview for the technically curious.
English only (owner 2026-12-13); the German route shows a short note above the English text.
Figures: architecture_figures.py. Detailed, maintained documentation stays in happychriss/OnPath docs/."""
from architecture_figures import FIGURES

G = 'https://github.com/happychriss/OnPath/blob/main/'
TITLE = ('Under the hood',
         'How the app, the route planner and the maps work together – and how a change becomes a new version.')

# (group, [(title, text)])
PRINCIPLES = [
    ('Privacy and the phone', [
        ('Privacy by design', 'OnPath works without an OnPath account. Recorded tours are stored on the phone; optional sync and live sharing use encrypted content. The services also process connection data and metadata.'),
        ('Local storage, sharing by choice', 'The app stores tours, positions and settings locally. You can export files, sync plans or share your location. Android device backup may also copy app data, depending on your settings.'),
        ('The phone works on its own', 'Route calculation, navigation, recording and place search work on the phone in fully downloaded areas. Loading a new area needs a connection; an area that needs building first can take several minutes.'),
    ]),
    ('Operation and cost', [
        ('Managed cloud services', 'Cloudflare and Google Cloud Run operate the underlying infrastructure. OnPath still maintains its own code, access controls and configuration. Providers process technical connection data as described in the privacy notice.'),
        ('Low cost that scales', 'Usage-based cloud services help keep costs low at a small scale. Higher demand can require changes to quotas, capacity and budgets.'),
        ('Maps on demand', 'Available map areas can be downloaded directly. Other areas are built when requested. While a built version is retained, later requests can reuse it; updates or rebuilding may take time again.'),
        ('Test and production apart', 'Separate test versions of the app, planner and map server let changes be tried before a production release. Feature switches keep unfinished work out of the usual flow.'),
    ]),
    ('Code', [
        ('One code for phone and browser', 'Routing, time estimates, plan formats and encryption use shared Kotlin code. The browser runs it as WebAssembly. Scheduled tests compare selected routes in app and browser; shared code also leaves room for a future iPhone version.'),
        ('No Google Play Services', 'The app does not depend on Google Play Services. It also runs on phones without them, and the way to other app stores stays open.'),
        ('Open code, open data', 'The source code is public on GitHub. Maps come from OpenStreetMap, routing from the open-source router BRouter.'),
        ('Built by AI', 'AI tools write and review code. Christian sets the direction, makes decisions and tests the app on his tours. <a href="#team">How the AI team works</a>.'),
    ]),
]

# (name, what it is, what OnPath does with it, why this one)
BLOCKS = [
    ('Cloudflare Workers', 'Small programs that run in Cloudflare’s data centres, started per request – no server to run or patch.',
     'The map server (“doorman”) and the planner host: they check limits, hand out files and run the sync mailbox.',
     'Requests can run near the user, with direct access to D1 and R2. Usage limits and charges still apply.'),
    ('Cron Triggers', 'A timer for a Worker.',
     'Every minute the map server starts queued builds and checks finished ones; once a day old counters and mailboxes are deleted.',
     'No extra machine and no callback from Google into Cloudflare: the Worker asks, nothing has to call in.'),
    ('D1', 'Cloudflare’s SQLite database, stored in the EU.',
     'The build queue of the map server, the sync mailbox, live sharing and the limit counters.',
     'SQLite fits the queue and mailbox data model and supports the reads and updates these services need.'),
    ('R2', 'Cloudflare’s object storage, like Amazon S3, kept in the EU.',
     'All built map areas in version folders, plus status files written by the build job.',
     'A fit for serving the same map files repeatedly; storage and request costs still need to be budgeted.'),
    ('Cloud Run Jobs', 'Google runs a container until it is done, then stops; you pay per second.',
     'One run builds one map area (about 40 × 40 km) with 4 CPUs and 16 GB memory; many run in parallel.',
     'Computing resources are used for each build rather than a continuously running build machine. Storage and other service costs remain between builds.'),
    ('Cloud Storage bucket', 'Google’s file storage, in the same region as the build job.',
     'The raw data: OpenStreetMap extracts and the water and Natural Earth sources the map build needs.',
     'Keeping source data near the build job reduces transfer distance and keeps the container image small. The build can refresh old extracts.'),
    ('GitHub Actions', 'Automated jobs on GitHub’s machines (“runners”) for every push or by hand.',
     'Tests, the shared test run, building app versions and deploying the servers.',
     'Next to the code; “environments” with a required reviewer make the production deploy wait for an approval.'),
    ('Workload Identity Federation', 'A way for GitHub to prove to Google who it is, without a stored password or key.',
     'GitHub may update the build job only from the OnPath repository and only from main.',
     'This avoids storing a long-lived Google service-account key in GitHub. Separate identities and permissions restrict test and production access.'),
    ('Planetiler and PMTiles', 'Planetiler turns OpenStreetMap data into vector map tiles; PMTiles packs them into one file a map can read piece by piece.',
     'Each map area is a few PMTiles files that the app keeps for offline use and the browser reads through the planner host.',
     'Fast to build, one file per layer, and no tile server needed.'),
    ('BRouter, MapLibre, TeaVM', 'An open-source router, an open-source map renderer, and a compiler from Java bytecode to WebAssembly.',
     'BRouter provides route calculation, MapLibre draws maps in app and browser, and TeaVM compiles the shared Kotlin code for the browser.',
     'Open-source components let route calculation run locally, with shared routing code in app and browser.'),
]

DOCS = [('Map server and map build', 'docs/design/map-hosting.md'), ('Route planner in the browser', 'docs/design/web-planner.md'),
        ('Encrypted sync', 'docs/design/web-sync.md'), ('Two apps, servers, order', 'docs/team/go-live.md'),
        ('Release cycle', 'docs/team/release-cycle.md'), ('How the AI team works', 'docs/team/captains-guide.md')]


def _fig(i, caption):
    return f'<figure class="arch-fig"><div class="arch-diag">{FIGURES[i]}</div><figcaption>{caption}</figcaption></figure>'


def _ol(items):
    return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'


def _ul(items):
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def architecture_page(lang):
    note = ('<p class="arch-note" lang="de">Diese Seite gibt es nur auf Englisch.</p>' if lang == 'de' else '')
    principles = ''.join(f'<h3 class="arch-group">{g}</h3><div class="arch-grid">'
                         + ''.join(f'<div class="arch-card"><h3>{t}</h3><p>{x}</p></div>' for t, x in items) + '</div>'
                         for g, items in PRINCIPLES)
    blocks = ''.join(f'<div class="arch-card arch-block"><h3>{n}</h3><p>{w}</p><p><b>In OnPath:</b> {u}</p><p><b>Why:</b> {y}</p></div>'
                     for n, w, u, y in BLOCKS)
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in [
        ('Numbers of map areas', 'Map server', 'Daily IP hash for limits; provider sees connection data'), ('Part of a routing file', 'brouter.de', 'Reveals a rough region; provider sees IP address'),
        ('Search text', 'Photon, Nominatim', 'Position rounded to ≈ 3 km; provider sees IP address'), ('Planned tours', 'Sync mailbox', 'end-to-end encrypted'),
        ('Live location, only when switched on', 'Live sharing', 'end-to-end encrypted')])
    flow = '<ol class="arch-flow">' + ''.join(f'<li>{x}</li>' for x in [
        'The browser shows a QR code', 'the phone scans it once', 'both hold a 32-byte secret', 'HKDF-SHA256 derives keys',
        'AES-256-GCM on the device', 'mailbox: encrypted content plus metadata']) + '</ol>'
    docs = '<ul class="arch-docs">' + ''.join(f'<li><a href="{G}{p}">{n}</a> <span>{p}</span></li>' for n, p in DOCS) + '</ul>'
    privacy = '/datenschutz/' if lang == 'de' else '/privacy/'
    contribute = '/mitmachen/' if lang == 'de' else '/contribute/'
    return (
        f'<section class="page-hero arch-hero" lang="en"><div class="wrap">{note}<div class="arch-hero-row"><div><p class="eyebrow">For the technically curious</p>'
        '<h1>Under the hood: how OnPath works</h1><p class="lead">How the app, the route planner and the maps work together – and how a change becomes a new version. As of app version 0.18.21.</p></div>'
        '<figure class="arch-me"><img src="/assets/christian.webp" alt="Christian Neuhaus hiking in the mountains" width="400" height="400"><figcaption>Christian Neuhaus, who builds OnPath with an AI team</figcaption></figure></div></div></section>'
        '<div class="arch" lang="en">'
        + '<nav class="arch-toc" aria-label="On this page"><div class="wrap"><p>On this page</p><ul>' + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in [('principles', 'Principles'), ('runtime', 'What runs where'), ('building-blocks', 'Building blocks'), ('privacy', 'Encryption and privacy'), ('mailbox', 'Sync mailbox'), ('apps', 'OnPath and OnPath Test'), ('team', 'The AI team'), ('release', 'From a change to a new version'), ('github', 'What GitHub does'), ('playbook', 'Release playbook'), ('details', 'More details')]) + '</ul></div></nav>'
        '<section class="section"><div class="wrap"><h2 id="principles">Principles</h2><p>What mattered from the first line on. Everything further down follows from these.</p>'
        + principles + '</div></section>'
        '<section class="section alt"><div class="wrap"><h2 id="runtime">What runs where</h2><p>The arrows show the main connections. Routes are calculated on the phone or in the browser. Downloading maps and routing data, online search, optional sync and live sharing use servers.</p>'
        + _fig(0, 'App and planner exchange the same things but take different paths: the app talks to the map server directly and loads routing data straight from brouter.de. The browser loads map and routing data through the planner host; online place search calls external search providers directly. App, planner and map-server services have separate test and production environments.')
        + '</div></section>'
        '<section class="section"><div class="wrap"><h2 id="building-blocks">The building blocks, and why these</h2>'
        '<p>What each service in the picture is, what OnPath uses it for, and why it was chosen.</p>'
        f'<div class="arch-grid">{blocks}</div></div></section>'
                '<section class="section alt"><div class="wrap"><h2 id="privacy">Encryption and privacy</h2><p>OnPath’s core functions need no OnPath account and include no advertising or usage analytics. Sync and live-sharing content is encrypted on the device. Online requests also disclose technical connection data, and some reveal a search text or a map region.</p>'
        '<div class="arch-grid two"><div class="arch-card"><h3>Stored on the device</h3>'
        + _ul(['Recorded tracks and finished tours', 'Planned tours, settings, position', 'Downloaded maps and routing data'])
        + '</div><div class="arch-card"><h3>Online requests and sharing</h3><div class="arch-scroll"><table class="arch-table"><thead><tr><th>What</th><th>Where to</th><th>Protected by</th></tr></thead>'
        f'<tbody>{rows}</tbody></table></div></div></div>'
        '<h3 id="mailbox">The sync mailbox</h3><p>For sync, phone and browser exchange encrypted messages through a mailbox on the planner host. The paired devices hold the content keys; the service handles encrypted messages and metadata.</p>'
        + _ul(['<b>Pairing:</b> the browser shows a QR code, the phone scans it once. The devices use a shared secret to derive their keys. The sync protocol does not send the unencrypted secret to the mailbox service.',
               '<b>Saving:</b> a saved plan is encrypted on the device and put into the mailbox. The other side picks it up at start, after a change, when “My tours” opens and every 15 seconds while that page is open.',
               '<b>Conflicts:</b> if both sides changed the same plan, the newer version is used and the older is kept as a copy for recovery.',
               '<b>What the server keeps:</b> a random mailbox number, a hash of the access token and encrypted blobs with their size, version and time. The mailbox syncs plans and imported tracks, not completed tour recordings.',
               '<b>The end:</b> disconnecting deletes the mailbox content; unused content expires after 12 months. Some mailbox metadata is retained longer, as described in the privacy notice.'])
        + f'<h3>How the encryption works</h3>{flow}'
        '<p>App and browser share the Kotlin encryption code. AES-256-GCM authenticates the content together with the mailbox and item identifiers to detect tampering. For live sharing, the key is in the link fragment after “#”, which is not included in the HTTP request. Anyone who has the full sharing link can read the shared location; device and link security still matter.</p>'
        f'<p>All details are in the <a href="{privacy}">privacy notice</a>.</p></div></section>'
        '<section class="section"><div class="wrap"><h2 id="apps">OnPath and OnPath Test</h2><p>The same code makes two apps. “OnPath” comes from Google Play and runs on production. “OnPath Test” comes from GitHub, is for developers and runs on the test server. Both fit side by side on one phone.</p>'
        + _fig(1, 'Solid and green: production. Dashed: test. Their build types select different app names, IDs, folders and server addresses. Unfinished work sits behind a switch in the developer tools.')
        + '</div></section>'
                '<section class="section alt"><div class="wrap"><h2 id="team">How it is built: an AI team</h2>'
        '<p>OnPath is built with Claude Code. Christian writes the vision, sets priorities, makes decisions and tests on the trail. AI sessions help implement and review the code, working together like a small team.</p>'
        '<div class="arch-grid">'
        '<div class="arch-card"><h3>Project lead</h3><p>One Claude session is the central desk. Christian can steer the work from his computer or phone. It hands on new work and reports back.</p></div>'
        '<div class="arch-card"><h3>Captain</h3><p>Plans and splits the work, checks proposed changes against the vision and gives the go before a change is merged.</p></div>'
        '<div class="arch-card"><h3>Workers</h3><p>Claude Code sessions on several of Christian’s own computers, used as a pool of computing power. One of them has the test phone attached by cable for debugging. Cloud sessions take the website and documentation.</p></div>'
        '<div class="arch-card"><h3>Second look</h3><p>The workflow includes a second AI review and automated checks on GitHub before changes reach the main line. These checks help find problems; they do not prove a change is free of defects.</p></div>'
        '</div>'
        '<p>Because all sessions run remotely, Christian can steer the work from his phone, also on the way. The team’s rules live in the repository, so every new session starts from the same page.</p></div></section>'
        '<section class="section"><div class="wrap"><h2 id="release">From a change to a new version</h2><p>The release workflow brings changes through review and checks to the main line. From there the test line runs by itself. The production line has a barrier only Christian opens: first the servers, then the release, then a smoke test on a device, then the testers. The <a href="#playbook">release playbook</a> below spells out every step.</p>'
        + _fig(2, 'Servers first, then the app, because the servers must keep serving older apps. Unfinished work lands on main too, behind a switch. Nightly, weekly and daily checks run on their own: end-to-end tests in the Android emulator, the same routes in app and browser, place search reachable. Orange: the names in GitHub and the Play Console.')
        + '<h3 id="github">What GitHub does</h3><p>GitHub hosts the code and runs checks, publishes test versions and coordinates deployments to Cloudflare and Google Cloud. Older test builds also use GitHub for update checks and downloads.</p>'
        + _fig(3, 'Production deploys use the GitHub environment “production” and start only after an approval. Google Play is the one step outside GitHub: the bundle is signed with the upload key on Christian’s computer and uploaded by hand.')
        + '<div class="arch-card arch-safe"><h3>Deployment safeguards</h3>' + _ul([
            'GitHub signs in to Google without a stored key, only from the OnPath repository and only from main.',
            'Separate identities and storage permissions are configured to keep test jobs apart from production resources.',
            'A map area becomes visible only after a complete upload. Worker and build job versions can be rolled back; data and compatibility still need checking.'])
        + '</div></div></section>'
        '<section class="section alt"><div class="wrap"><h2 id="playbook">Release playbook: two apps, two devices</h2>'
        '<p>The steps behind the picture above, as a checklist. The devices are named by role only.</p>'
        '<div class="arch-grid two"><div class="arch-card"><h3>Two apps</h3>'
        + _ul(['<b>OnPath Test</b> comes from GitHub, has its own app ID and a “T” on its icon. It is the playground: it runs against the test map server and plan-test, and its update button offers every state of main as a test version.',
               '<b>OnPath</b> comes from Google Play and is the app for testers. It runs against the production map server and plan.onpath.earth and only gets releases that were uploaded to Play.'])
        + '</div><div class="arch-card"><h3>Two devices</h3>'
        + _ul(['<b>Device A</b> is the playground: OnPath Test plus the Play app from internal testing.',
               '<b>Device B</b> is an everyday phone: only the Play app from the closed test, like every tester.'])
        + '</div></div>'
        '<div class="arch-grid two"><div class="arch-card"><h3>Flow A: a change to the app only</h3>'
        + _ol(['The change lands on main.',
               'Try it in OnPath Test on device A, through the update button.',
               'Release: a version push to main makes the GitHub release.',
               'Build the Play bundle from exactly that state and upload it to internal testing.',
               'Smoke test on device A: start, tours, pairing.',
               'Promote the same version to the closed test. Device B and all testers get it.'])
        + '</div><div class="arch-card"><h3>Flow B: a change that touches the planner</h3>'
        + _ol(['The change lands on main and goes to plan-test by itself.',
               'Test the new OnPath Test against plan-test, end to end.',
               'Test the current tester app against the new plan-test: older apps must keep working.',
               'The same state of main goes to plan.onpath.earth after a manual approval (GitHub environment “production”, required reviewer).',
               'Then steps 3 to 6 of flow A.'])
        + '<p class="arch-small">The planner always goes before the app, because the servers must keep serving the apps already out there.</p></div></div>'
        '<div class="arch-card arch-safe"><h3>Easy to get wrong in the Play Console</h3>'
        + _ul(['After an upload, check that the bundle is part of a release (“available to internal testers”), not only in the bundle library.',
               'Internal testing reaches an account only after it accepted the opt-in link; being on the tester list is not enough.',
               'Use device A for internal testing and device B to check the closed-test installation. Keep the test accounts and tracks distinct so that the installed version is clear.'])
        + '</div></div></section>'
        f'<section class="section"><div class="wrap"><h2 id="details">More details on GitHub</h2><p>This page is the overview. The documentation that is kept up to date lives in the repository:</p>{docs}'
        f'<p>Want to help? <a href="{contribute}">Here is how you can shape OnPath</a>.</p></div></section></div>'
    )
