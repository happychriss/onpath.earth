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
        ('Privacy by design', 'No server stores anything worth stealing: no accounts, no tracks, no locations. What is never stored cannot be hacked or leaked.'),
        ('Private data stays on the phone', 'Recorded tours, positions and settings never leave the device. Plans shared with the browser are encrypted end to end.'),
        ('The phone works on its own', 'Maps, routing, navigation and recording run on the phone, also without network. No server computes a route: a routing server would cost money all the time, invite abuse and fail offline.'),
    ]),
    ('Operation and cost', [
        ('No server of my own', 'Only standard cloud services: Cloudflare and Google Cloud Run. The providers keep them patched and running, and OnPath gives them nothing private to collect.'),
        ('Low cost that scales', 'Services that cost little or nothing while idle and are paid per use, yet grow with demand without any change.'),
        ('Maps on demand', 'Europe is built in advance. Anywhere else, a map area is built in a few minutes the first time someone needs it, and from then on everyone downloads it.'),
        ('Test and production apart', 'On a hike, half-finished features have no place. Test has its own app, planner and map server; testers only get what passed there.'),
    ]),
    ('Code', [
        ('One code for phone and browser', 'Router, time estimate, plan format and encryption are the same Kotlin code. The browser runs it as WebAssembly, and a weekly test checks that both return the same route. Most of it can serve an iPhone version later, if testers ask for one.'),
        ('No Google Play Services', 'The app does not depend on Google Play Services. It also runs on phones without them, and the way to other app stores stays open.'),
        ('Open code, open data', 'The source code is public on GitHub. Maps come from OpenStreetMap, routing from the open-source router BRouter.'),
        ('Built by AI', 'Every line of code was written by AI. Christian sets the direction, decides and tests. <a href="#team">How the AI team works</a>.'),
    ]),
]

# (name, what it is, what OnPath does with it, why this one)
BLOCKS = [
    ('Cloudflare Workers', 'Small programs that run in Cloudflare’s data centres, started per request – no server to run or patch.',
     'The map server (“doorman”) and the planner host: they check limits, hand out files and run the sync mailbox.',
     'Always on, close to the user, nearly free at OnPath’s size, and they talk to D1 and R2 directly.'),
    ('Cron Triggers', 'A timer for a Worker.',
     'Every minute the map server starts queued builds and checks finished ones; once a day old counters and mailboxes are deleted.',
     'No extra machine and no callback from Google into Cloudflare: the Worker asks, nothing has to call in.'),
    ('D1', 'Cloudflare’s SQLite database, stored in the EU.',
     'The build queue of the map server, the sync mailbox, live sharing and the limit counters.',
     'A queue needs consistent reads – a key-value store is only eventually consistent – and the design was SQLite from the start.'),
    ('R2', 'Cloudflare’s object storage, like Amazon S3, kept in the EU.',
     'All built map areas in version folders, plus status files written by the build job.',
     'No fee for downloads (egress), which matters because every map is downloaded many times.'),
    ('Cloud Run Jobs', 'Google runs a container until it is done, then stops; you pay per second.',
     'One run builds one map area (about 40 × 40 km) with 4 CPUs and 16 GB memory; many run in parallel.',
     'Building takes minutes of real computing power and is needed only now and then – nothing keeps running and costing in between.'),
    ('Cloud Storage bucket', 'Google’s file storage, in the same region as the build job.',
     'The raw data: OpenStreetMap extracts and the water and Natural Earth sources the map build needs.',
     'Copying inside one region is fast and free; the image stays small, and the build refreshes old extracts itself.'),
    ('GitHub Actions', 'Automated jobs on GitHub’s machines (“runners”) for every push or by hand.',
     'Tests, the shared test run, building app versions and deploying the servers.',
     'Next to the code; “environments” with a required reviewer make the production deploy wait for an approval.'),
    ('Workload Identity Federation', 'A way for GitHub to prove to Google who it is, without a stored password or key.',
     'GitHub may update the build job only from the OnPath repository and only from main.',
     'No long-lived key that could leak; test can never touch production.'),
    ('Planetiler and PMTiles', 'Planetiler turns OpenStreetMap data into vector map tiles; PMTiles packs them into one file a map can read piece by piece.',
     'Each map area is a few PMTiles files that the app keeps for offline use and the browser reads through the planner host.',
     'Fast to build, one file per layer, and no tile server needed.'),
    ('BRouter, MapLibre, TeaVM', 'An open-source router, an open-source map renderer, and a compiler from Java bytecode to WebAssembly.',
     'BRouter computes every route, MapLibre draws the map in app and browser, TeaVM brings the app’s Kotlin code into the browser.',
     'All open source, all run on the device, and the browser plans with exactly the app’s code.'),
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
        ('Numbers of map areas', 'Map server', 'IP only as a daily hash'), ('Part of a routing file', 'brouter.de', 'only a rough region'),
        ('Search text', 'Photon, Nominatim', 'position rounded to ≈ 3 km'), ('Planned tours', 'Sync mailbox', 'end-to-end encrypted'),
        ('Live location, only when switched on', 'Live sharing', 'end-to-end encrypted')])
    flow = '<ol class="arch-flow">' + ''.join(f'<li>{x}</li>' for x in [
        'The browser shows a QR code', 'the phone scans it once', 'both hold a 32-byte secret', 'HKDF-SHA256 derives keys',
        'AES-256-GCM on the device', 'the mailbox stores only encrypted blobs']) + '</ol>'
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
        '<section class="section alt"><div class="wrap"><h2 id="runtime">What runs where</h2><p>The arrows show who talks to whom. No server computes a route, and none sees a recorded tour.</p>'
        + _fig(0, 'App and planner exchange the same things but take different paths: the app talks to the map server directly and loads routing data straight from brouter.de. The browser gets everything through the planner host. Everything at Cloudflare and Google Cloud exists twice, for test and production.')
        + '</div></section>'
        '<section class="section"><div class="wrap"><h2 id="building-blocks">The building blocks, and why these</h2>'
        '<p>What each service in the picture is, what OnPath uses it for, and why it was chosen.</p>'
        f'<div class="arch-grid">{blocks}</div></div></section>'
                '<section class="section alt"><div class="wrap"><h2 id="privacy">Encryption and privacy</h2><p>No accounts, no ads, no analytics, no tracking. What leaves the device is coarse, encrypted or public.</p>'
        '<div class="arch-grid two"><div class="arch-card"><h3>Stays on the device</h3>'
        + _ul(['Recorded tracks and finished tours', 'Planned tours, settings, position', 'Downloaded maps and routing data'])
        + '</div><div class="arch-card"><h3>Leaves the device</h3><div class="arch-scroll"><table class="arch-table"><thead><tr><th>What</th><th>Where to</th><th>Protected by</th></tr></thead>'
        f'<tbody>{rows}</tbody></table></div></div></div>'
        '<h3 id="mailbox">The sync mailbox</h3><p>Phone and browser never talk to each other directly. They leave encrypted notes in a mailbox on the planner host, like two people sharing a locked post box that only they can open.</p>'
        + _ul(['<b>Pairing:</b> the browser shows a QR code, the phone scans it once. From then on both know the same secret; the server never sees it.',
               '<b>Saving:</b> a saved plan is encrypted on the device and put into the mailbox. The other side picks it up at start, after a change, when “My tours” opens and every 15 seconds while that page is open.',
               '<b>Conflicts:</b> if both sides changed the same plan, the newer version wins and the older stays as a copy, so nothing is lost.',
               '<b>What the server keeps:</b> a random mailbox number, a hash of the access token and encrypted blobs with their size, version and time. Recorded tours never go into the mailbox.',
               '<b>The end:</b> disconnecting deletes the content at once; a mailbox nobody uses for 12 months is deleted automatically.'])
        + f'<h3>How the encryption works</h3>{flow}'
        '<p>The encryption is plain Kotlin and runs identically in app and browser. Mailbox and item numbers are part of the encrypted data, so a blob can be neither changed unnoticed nor moved elsewhere. Live sharing works the same way: the key is only in the link after the “#”, a part of a link that never reaches a server.</p>'
        f'<p>All details are in the <a href="{privacy}">privacy notice</a>.</p></div></section>'
        '<section class="section"><div class="wrap"><h2 id="apps">OnPath and OnPath Test</h2><p>The same code makes two apps. “OnPath” comes from Google Play and runs on production. “OnPath Test” comes from GitHub, is for developers and runs on the test server. Both fit side by side on one phone.</p>'
        + _fig(1, 'Solid and green: production. Dashed: test. The two differ only in their build type: app name, ID, folder and server addresses. Unfinished work sits behind a switch in the developer tools.')
        + '</div></section>'
                '<section class="section alt"><div class="wrap"><h2 id="team">How it is built: an AI team</h2>'
        '<p>OnPath is built with Claude Code. Christian does not write code. He writes the vision, a single page of direction, makes the decisions and tests on the trail. Everything else is done by AI sessions that work together like a small team.</p>'
        '<div class="arch-grid">'
        '<div class="arch-card"><h3>Project lead</h3><p>One Claude session is the central desk. Christian talks only to it, from his computer or his phone. It hands on new work and reports back.</p></div>'
        '<div class="arch-card"><h3>Captain</h3><p>Plans and splits the work, checks every change against the vision and gives the go before a change is merged.</p></div>'
        '<div class="arch-card"><h3>Workers</h3><p>Claude Code sessions on several of Christian’s own computers, used as a pool of computing power. One of them has the test phone attached by cable for debugging. Cloud sessions take the website and documentation.</p></div>'
        '<div class="arch-card"><h3>Second look</h3><p>A second AI reads every change before it lands on the main line. The shared test run on GitHub has the last word.</p></div>'
        '</div>'
        '<p>Because all sessions run remotely, Christian can steer the work from his phone, also on the way. The team’s rules live in the repository, so every new session starts from the same page.</p></div></section>'
        '<section class="section"><div class="wrap"><h2 id="release">From a change to a new version</h2><p>Every change travels the same way to the main line. From there the test line runs by itself. The production line has a barrier only Christian opens: first the servers, then the release, then a smoke test on a device, then the testers. The <a href="#playbook">release playbook</a> below spells out every step.</p>'
        + _fig(2, 'Servers first, then the app, because the servers must keep serving older apps. Unfinished work lands on main too, behind a switch. Nightly, weekly and daily checks run on their own: end-to-end tests in the Android emulator, the same routes in app and browser, place search reachable. Orange: the names in GitHub and the Play Console.')
        + '<h3 id="github">What GitHub does</h3><p>GitHub is not part of the running app, but every change and every version passes through it: the code, the checks, the test versions and the deploys to Cloudflare and Google Cloud.</p>'
        + _fig(3, 'Production deploys use the GitHub environment “production” and start only after an approval. Google Play is the one step outside GitHub: the bundle is signed with the upload key on Christian’s computer and uploaded by hand.')
        + '<div class="arch-card arch-safe"><h3>Deploying safely</h3>' + _ul([
            'GitHub signs in to Google without a stored key, only from the OnPath repository and only from main.',
            'Test cannot change anything of production at Google. The build job writes only to its own environment’s storage.',
            'A map area becomes visible only after a complete upload. Worker and build job can be rolled back to the previous state in one step.'])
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
               'One account cannot be in internal and closed testing at the same time. So device A stays in internal testing and device B in closed testing.'])
        + '</div></div></section>'
        f'<section class="section"><div class="wrap"><h2 id="details">More details on GitHub</h2><p>This page is the overview. The documentation that is kept up to date lives in the repository:</p>{docs}'
        f'<p>Want to help? <a href="{contribute}">Here is how you can shape OnPath</a>.</p></div></section></div>'
    )
