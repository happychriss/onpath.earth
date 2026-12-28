"""Under the hood: architecture and release overview for the technically curious.
English only (owner 2026-12-13); the German route shows a short note above the English text.
Figures: architecture_figures.py. Detailed, maintained documentation stays in happychriss/OnPath docs/."""
from architecture_figures import FIGURES
from architecture_diagrams import responsive_diagram

G = 'https://github.com/happychriss/OnPath/blob/main/'
TITLE = ('Under the hood',
         'How Christian builds OnPath with an AI team: the tools, the workflow and the architecture behind the app.')

# (group, [(title, text)])
PRINCIPLES = [
    ('Privacy and the phone', [
        ('Privacy by design', 'OnPath works without an OnPath account. Recorded tours are stored on the phone; optional sync and live sharing use encrypted content. The services also process connection data and metadata.'),
        ('Local storage, sharing by choice', 'The app stores tours, positions and settings locally. You can export files, sync plans or share your location. Android device backup may also copy app data, depending on your settings.'),
        ('The phone works on its own', 'Route calculation, navigation, recording and place search work on the phone in fully downloaded areas. Loading a new area needs a connection; an area that needs building first can take several minutes.'),
    ]),
    ('Operation and cost', [
        ('Serverless by design', 'No machine of our own runs around the clock: a request or a timer starts a small program, a missing map starts a build job, and both end when the work is done. Cloudflare and Google Cloud operate the machines; OnPath maintains its code, access controls and configuration. <a href="#serverless">What this brings</a>.'),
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
     'The map server (“doorman”), the planner host and the place search: they check limits, hand out files, run the sync mailbox and answer search requests.',
     'Requests can run near the user, with direct access to D1 and R2; the place search runs close to its index instead. Usage limits and charges still apply.'),
    ('Cron Triggers', 'A timer for a Worker.',
     'Every minute the map server starts queued builds and checks finished ones; once a day old counters and mailboxes are deleted.',
     'No extra machine and no callback from Google into Cloudflare: the Worker asks, nothing has to call in.'),
    ('D1', 'Cloudflare’s SQLite database, stored in the EU.',
     'The build queue of the map server, the sync mailbox, live sharing and the limit counters.',
     'SQLite fits the queue and mailbox data model and supports the reads and updates these services need.'),
    ('R2', 'Cloudflare’s object storage, like Amazon S3, kept in the EU.',
     'All built map areas and the search index, each in version folders, plus status files written by the build job.',
     'A fit for serving the same map files repeatedly and for reading small pieces of the search index; storage and request costs still need to be budgeted.'),
    ('Cloud Run Jobs', 'Google runs a container until it is done, then stops; you pay per second.',
     'One run builds one map area (about 25 × 25 km in Central Europe) with 4 CPUs and 16 GB memory; many run in parallel.',
     'Computing resources are used for each build rather than a continuously running build machine. Storage and other service costs remain between builds.'),
    ('Cloud Storage bucket', 'Google’s file storage, in the same region as the build job.',
     'The raw data: OpenStreetMap extracts and the water and Natural Earth sources the map build needs.',
     'Keeping source data near the build job reduces transfer distance and keeps the container image small. The build can refresh old extracts.'),
    ('GitHub Actions', 'Automated jobs on GitHub’s machines (“runners”) for every push or by hand.',
     'Tests, the shared test run, building app versions and the search index, and deploying the services.',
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

DOCS = [('Map server and map build', 'docs/design/map-hosting.md'), ('Place search', 'tools/search-trial/README.md'), ('Route planner in the browser', 'docs/design/web-planner.md'),
        ('Encrypted sync', 'docs/design/web-sync.md'), ('Two apps, servers, order', 'docs/team/go-live.md'),
        ('Release cycle', 'docs/team/release-cycle.md'), ('How the AI team works', 'docs/team/captains-guide.md')]


def _fig(i, caption):
    return f'<figure class="arch-fig"><div class="arch-diag" tabindex="0" role="region" aria-label="Technical diagram. Scroll horizontally to inspect all details.">{FIGURES[i]}</div><figcaption>{caption} <span class="hood-diagram-hint">On a small screen, scroll the diagram sideways to see every connection.</span></figcaption></figure>'


def _ol(items):
    return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'


def _ul(items):
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def _reference_sections(lang):
    principles = ''.join((f'<h3 class="arch-group">{g}</h3><div class="arch-grid">' + ''.join((f'<div class="arch-card"><h3>{t}</h3><p>{x}</p></div>' for t, x in items)) + '</div>' for g, items in PRINCIPLES))
    blocks = ''.join((f'<div class="arch-card arch-block"><h3>{n}</h3><p>{w}</p><p><b>In OnPath:</b> {u}</p><p><b>Why:</b> {y}</p></div>' for n, w, u, y in BLOCKS))
    rows = ''.join((f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in [('Numbers of map areas', 'Map server', 'Daily IP hash for limits; provider sees connection data'), ('Part of a routing file', 'Planner host', 'Reveals a rough region; daily IP hash for limits'), ('Search text', 'OnPath search', 'Position rounded to ≈ 3 × 3 km; neither is stored'), ('Planned tours', 'Sync mailbox', 'end-to-end encrypted'), ('Live location, only when switched on', 'Live sharing', 'end-to-end encrypted')]))
    flow = '<ol class="arch-flow">' + ''.join((f'<li>{x}</li>' for x in ['The browser shows a QR code', 'the phone scans it once', 'both hold a 32-byte secret', 'HKDF-SHA256 derives keys', 'AES-256-GCM on the device', 'mailbox: encrypted content plus metadata'])) + '</ol>'
    docs = '<ul class="arch-docs">' + ''.join((f'<li><a href="{G}{p}">{n}</a> <span>{p}</span></li>' for n, p in DOCS)) + '</ul>'
    privacy = '/datenschutz/' if lang == 'de' else '/privacy/'
    contribute = '/mitmachen/' if lang == 'de' else '/contribute/'
    return {
        'principles': (
            '<h3 class="arch-reference-title">Principles</h3>'
            + '<p>What mattered from the first line on. Everything further down follows from these.</p>'
            + principles
        ),
        'runtime': (
            '<h3 class="arch-reference-title">What runs where</h3>'
            + '<p>The arrows show the main connections. Routes are calculated on the phone or in the browser. Downloading maps and routing data, online search, optional sync and live sharing use servers.</p>'
            + _fig(0, 'App and planner exchange the same things but take different paths: the app talks to the map server and the search service directly and loads routing data from the planner host. The browser reaches maps, routing data and place search through the planner host. App, planner, search and map-server services have separate test and production environments.')
        ),
        'building-blocks': (
            '<h3 class="arch-reference-title">The building blocks, and why these</h3>'
            + '<p>What each service in the picture is, what OnPath uses it for, and why it was chosen.</p>'
            + '<div class="arch-grid">'
            + f'{blocks}'
            + '</div>'
        ),
        'privacy': (
            '<h3 class="arch-reference-title">Encryption and privacy</h3>'
            + '<p>OnPath’s core functions need no OnPath account and include no advertising or usage analytics. Sync and live-sharing content is encrypted on the device. Online requests also disclose technical connection data, and some reveal a search text or a map region.</p>'
            + '<div class="arch-grid two">'
            + '<div class="arch-card">'
            + '<h3>Stored on the device</h3>'
            + _ul(['Recorded tracks and finished tours', 'Planned tours, settings, position', 'Downloaded maps and routing data'])
            + '</div>'
            + '<div class="arch-card">'
            + '<h3>Online requests and sharing</h3>'
            + '<div class="arch-scroll">'
            + '<table class="arch-table">'
            + '<thead>'
            + '<tr>'
            + '<th>What</th>'
            + '<th>Where to</th>'
            + '<th>Protected by</th>'
            + '</tr>'
            + '</thead>'
            + '<tbody>'
            + f'{rows}'
            + '</tbody>'
            + '</table>'
            + '</div>'
            + '</div>'
            + '</div>'
            + '<h3 id="mailbox">The sync mailbox</h3>'
            + '<p>For sync, phone and browser exchange encrypted messages through a mailbox on the planner host. The paired devices hold the content keys; the service handles encrypted messages and metadata.</p>'
            + _ul(['<b>Pairing:</b> the browser shows a QR code, the phone scans it once. The devices use a shared secret to derive their keys. The sync protocol does not send the unencrypted secret to the mailbox service.', '<b>Saving:</b> a saved plan is encrypted on the device and put into the mailbox. The other side picks it up at start, after a change, when “My tours” opens and every 15 seconds while that page is open.', '<b>Conflicts:</b> if both sides changed the same plan, the newer version is used and the older is kept as a copy for recovery.', '<b>What the server keeps:</b> a random mailbox number, a hash of the access token and encrypted blobs with their size, version and time. The mailbox syncs plans and imported tracks, not completed tour recordings.', '<b>The end:</b> disconnecting deletes the mailbox content; unused content expires after 12 months. Some mailbox metadata is retained longer, as described in the privacy notice.'])
            + '<h3>How the encryption works</h3>'
            + f'{flow}'
            + '<p>App and browser share the Kotlin encryption code. AES-256-GCM authenticates the content together with the mailbox and item identifiers to detect tampering. For live sharing, the key is in the link fragment after “#”, which is not included in the HTTP request. Anyone who has the full sharing link can read the shared location; device and link security still matter.</p>'
            + '<p>All details are in the <a href="'
            + f'{privacy}'
            + '">privacy notice</a>.</p>'
        ),
        'apps': (
            '<h3 class="arch-reference-title">OnPath and OnPath Test</h3>'
            + '<p>The same code makes two apps. “OnPath” comes from Google Play and runs on production. “OnPath Test” comes from GitHub, is for developers and runs on the test server. Both fit side by side on one phone.</p>'
            + _fig(1, 'Solid and green: production. Dashed: test. Their build types select different app names, IDs, folders and server addresses. Unfinished work sits behind a switch in the developer tools.')
        ),
        'release': (
            '<h3 class="arch-reference-title">From a change to a new version</h3>'
            + '<p>The release workflow brings changes through review and checks to the main line. Test builds and deployments use checked revisions. The production line has a barrier only Christian opens: first the servers, then the release build, then a smoke test on a device, then the closed test. The <a href="#playbook">release playbook</a> below spells out every step.</p>'
            + _fig(2, 'Servers first, then the app, because the servers must keep serving older apps. Unfinished work lands on main too, behind a switch. Nightly, weekly and daily checks run on their own: end-to-end tests in the Android emulator, the same routes in app and browser. Highlighted labels name the corresponding GitHub and Play Console steps.')
            + '<h3 id="github">What GitHub does</h3>'
            + '<p>GitHub hosts the code and runs checks, publishes test versions and coordinates deployments to Cloudflare and Google Cloud. Older test builds also use GitHub for update checks and downloads.</p>'
            + _fig(3, 'Production deploys use the GitHub environment “production” and start only after an approval. Google Play is the one step outside GitHub: the bundle is signed with the upload key on Christian’s computer and uploaded by hand.')
            + '<div class="arch-card arch-safe">'
            + '<h3>Deployment safeguards</h3>'
            + _ul(['GitHub signs in to Google without a stored key, only from the OnPath repository and only from main.', 'Separate identities and storage permissions are configured to keep test jobs apart from production resources.', 'A map area becomes visible only after a complete upload. Worker and build job versions can be rolled back; data and compatibility still need checking.'])
            + '</div>'
        ),
        'playbook': (
            '<h3 class="arch-reference-title">Release playbook: two apps, two devices</h3>'
            + '<p>The steps behind the picture above, as a checklist. The devices are named by role only.</p>'
            + '<div class="arch-grid two">'
            + '<div class="arch-card">'
            + '<h3>Two apps</h3>'
            + _ul(['<b>OnPath Test</b> comes from GitHub, has its own app ID and a “T” on its icon. It is the playground: it runs against the test map server and plan-test, and its update button offers every state of main as a test version.', '<b>OnPath</b> comes from Google Play and is the app for testers. It runs against the production map server and plan.onpath.earth and only gets releases that were uploaded to Play.'])
            + '</div>'
            + '<div class="arch-card">'
            + '<h3>Two devices</h3>'
            + _ul(['<b>Device A</b> is the playground: OnPath Test plus the Play app from internal testing.', '<b>Device B</b> is an everyday phone: only the Play app from the closed test, like every tester.'])
            + '</div>'
            + '</div>'
            + '<div class="arch-grid two">'
            + '<div class="arch-card">'
            + '<h3>Flow A: a change to the app only</h3>'
            + _ol(['The change lands on main.', 'Try it in OnPath Test on device A, through the update button.', 'Release: a version push to main makes the GitHub release.', 'Build the Play bundle from exactly that state and upload it to internal testing.', 'Smoke test on device A: start, tours, pairing.', 'Promote the same version to the closed test. Device B and all testers get it.'])
            + '</div>'
            + '<div class="arch-card">'
            + '<h3>Flow B: a change that touches the planner</h3>'
            + _ol(['The change lands on main; the test planner is deployed from a checked revision.', 'Test the new OnPath Test against plan-test, end to end.', 'Test the current tester app against the new plan-test: older apps must keep working.', 'The same state of main goes to plan.onpath.earth after a manual approval (GitHub environment “production”, required reviewer).', 'Then steps 3 to 6 of flow A.'])
            + '<p class="arch-small">When a release changes both sides, deploy compatible services before the app: older installed apps still need to work.</p>'
            + '</div>'
            + '</div>'
            + '<div class="arch-card arch-safe">'
            + '<h3>Easy to get wrong in the Play Console</h3>'
            + _ul(['After an upload, check that the bundle is part of a release (“available to internal testers”), not only in the bundle library.', 'Internal testing reaches an account only after it accepted the opt-in link; being on the tester list is not enough.', 'Use device A for internal testing and device B to check the closed-test installation. Keep the test accounts and tracks distinct so that the installed version is clear.'])
            + '</div>'
        ),
    }


def _shot(src, alt, width, height, css=''):
    """Use the site's existing, keyboard-accessible image viewer; keep real screenshots intact."""
    from html import escape
    return (f'<button type="button" class="hood-shot {css}" data-lightbox aria-haspopup="dialog" '
            f'aria-label="Enlarge: {escape(alt, quote=True)}"><img src="{src}" '
            f'alt="{escape(alt, quote=True)}" width="{width}" height="{height}" loading="lazy">'
            '<span class="hood-enlarge">View larger</span></button>')


def _disclosure(key, title, description, body):
    return (f'<details class="hood-disclosure" id="{key}"><summary><span><b>{title}</b>'
            f'<span>{description}</span></span></summary><div class="hood-detail">{body}</div></details>')


def _technology_choices():
    groups = [
        ('cloudflare', 'Cloudflare', 'Serving and coordination',
         'Workers handle map requests, answer place searches and host the planner. D1 holds queue and mailbox state; R2 stores versioned map files and the search index.',
         'Request-based services keep map delivery, search, queue and storage together. Usage limits and charges still apply.', [0, 1, 2, 3]),
        ('googlecloud', 'Google Cloud', 'Building maps on demand',
         'Cloud Run Jobs build requested areas. Cloud Storage keeps source data near the job; the results are published to R2.',
         'Build capacity is used for individual jobs. Source storage, quotas and other service costs remain between builds.', [4, 5, 7]),
        ('github', 'Git & GitHub', 'Changes, reviews and checks',
         'Git records code changes. GitHub hosts the repositories and runs tests, builds and deployment workflows through Actions.',
         'Code, decisions and automated checks stay together. Production deployment requires approval; the Play upload is a separate step.', [6]),
        ('', 'Open-source tools', 'Routing, maps and shared code',
         'BRouter calculates routes, MapLibre draws maps, and TeaVM brings shared Kotlin code to the browser. Planetiler creates map tiles; PMTiles packages them.',
         'These components support on-device routing and a shared code base for the app and browser.', [8, 9]),
    ]
    from pathlib import Path
    marks = (Path(__file__).parent / 'assets/service-marks.svg').read_text()
    marks = marks.replace('<svg xmlns=', '<svg class="hood-mark-defs" aria-hidden="true" focusable="false" width="0" height="0" xmlns=').replace('id="', 'id="hood-service-mark-')
    rows=[]
    for mark, name, job, use, why, indices in groups:
        logo=(f'<svg class="hood-service-mark" viewBox="0 0 24 24" aria-hidden="true"><use href="#hood-service-mark-{mark}"/></svg>' if mark else '<span class="hood-code-mark" aria-hidden="true">&lt;/&gt;</span>')
        details=''.join(f'<div class="hood-service-detail"><h4>{BLOCKS[i][0]}</h4><p>{BLOCKS[i][1]}</p><p><b>In OnPath:</b> {BLOCKS[i][2]}</p><p><b>Why:</b> {BLOCKS[i][3]}</p></div>' for i in indices)
        rows.append(f'<article class="hood-service-row"><div class="hood-service-name">{logo}<h4>{name}</h4></div><div><h5>{job}</h5><p>{use}</p></div><div><h5>Why it fits</h5><p>{why}</p></div><details class="hood-service-more"><summary>Services and decisions</summary><div>{details}</div></details></article>')
    return marks + '<section class="hood-technology" aria-labelledby="building-blocks"><h3 id="building-blocks">Technology choices</h3><p>What each part does, and why it is here.</p><div>'+''.join(rows)+'</div><p class="hood-marks-credit">Service marks: <a href="https://simpleicons.org/">Simple Icons</a> (CC0).</p></section>'


def architecture_page(lang):
    """Editorial overview first, directly composed technical reference second. No HTML re-parsing."""
    reference = _reference_sections(lang)
    note = ('<p class="arch-note" lang="de">Dieser Einblick in die Entwicklung ist auf Englisch.</p>' if lang == 'de' else '')
    about = '/idee/' if lang == 'de' else '/about/'
    # The German idea route is named /idee/ in the shared site navigation.
    contribute = '/mitmachen/' if lang == 'de' else '/contribute/'
    docs = '<ul class="arch-docs">' + ''.join(f'<li><a href="{G}{path}">{label}</a></li>' for label, path in DOCS) + '</ul>'
    preview = _shot('/assets/help/fertig-en.webp', 'OnPath: a planned hike, its elevation profile and available offline status', 540, 1200, 'hood-phone')
    example = _shot('/assets/help/mehrtage-uebersicht-en.webp', 'The browser planner: five daily stages of the Meraner Höhenweg, overnight stops and elevation profile', 1200, 750)
    toc = ''.join(f'<li><a href="#{key}">{title}</a></li>' for key, title in [
        ('team', 'The workflow'), ('tools', 'The tools'), ('architecture', 'The architecture'), ('shipping', 'Testing & releases')])
    disclosures = ''.join([
        _disclosure('privacy', 'Encryption, pairing and privacy', 'What stays on the device, what is shared and what servers can see.', reference['privacy']),
        _disclosure('principles', 'The design principles', 'The trade-offs behind local routing, open code and maps on demand.', reference['principles']),
    ])
    release_details = ''.join([
        _disclosure('apps', 'Two apps, separate environments', 'OnPath from Google Play and OnPath Test for development.', reference['apps']),
        _disclosure('release', 'The release and GitHub diagrams', 'Checks, deployment order and production approval.', reference['release']),
        _disclosure('playbook', 'The release playbook', 'The practical steps, including internal and closed testing on Google Play.', reference['playbook']),
    ])
    return f'''
<article class="arch hood" lang="en">
  <section class="page-hero hood-hero">
    <div class="wrap">
      {note}
      <div class="hood-hero-grid">
        <div class="hood-hero-copy">
          <p class="eyebrow">An independent open-source project</p>
          <h1>Under the hood</h1>
          <p class="hood-deck">How I build OnPath<br>with an AI team.</p>
          <p>On a hike in Tirol, my planned route disappeared in another app. Without reception, I could not plan a new one. OnPath started with that problem. This is how I build it.</p>
          <div class="hood-author"><img src="/assets/christian.webp" alt="" width="400" height="400"><p><b>Christian Neuhaus</b><span>Developer & product owner · <a href="https://44-2.de/">My background</a></span></p></div>
          <p class="hood-meta">Development notes · Reviewed 28 December 2026</p>
        </div>
        <figure class="hood-product">
          <div class="hood-product-label"><b>What all this work is for</b><span>Plan. Check. Go.</span></div>
          {preview}
          <figcaption>A real OnPath screen. The technical work serves the tour.</figcaption>
        </figure>
      </div>
    </div>
  </section>
  <nav class="hood-toc" aria-label="On this page"><div class="wrap"><ul>{toc}</ul></div></nav>

  <section class="section" aria-labelledby="team">
    <div class="wrap">
      <div class="hood-section-heading"><p class="eyebrow">The working method</p><h2 id="team">One product owner.<br>Several AI roles.</h2><p>I set the vision, decide what belongs in the app and test it outdoors. AI sessions help turn that direction into code, reviews and documentation. Clear roles make the work easier to follow.</p></div>
      {responsive_diagram('team', 'Responsibilities, not autonomous authority: the project lead relays assignments. Christian retains product decisions and production approval.')}
      {_disclosure('team-method', 'How assignments and approvals work', 'The questions used to check a change before it moves on.', '<h3>Three questions before a change moves on</h3><ul><li>Does it fit the vision?</li><li>Did we ask for it?</li><li>Was it built as agreed?</li></ul><p>A technically correct feature can still make the app more complicated. That needs a product decision.</p><p><a href="'+G+'VISION.md">Read the product vision</a></p>')}

    </div>
  </section>

  <section class="section hood-tools" aria-labelledby="tools">
    <div class="wrap">
      <div class="hood-section-heading"><p class="eyebrow">Finding a workable setup</p><h2 id="tools">Local execution.<br>Remote direction.</h2><p>I tried working mainly in the terminal, then mainly in cloud sessions. The useful setup turned out to be a mix: local machines for builds and devices, cloud sessions for coordination and work that does not need that hardware.</p></div>
      <dl class="hood-tool-list">
        <div><dt>Claude Code</dt><dd>Implementation and debugging on my own computers, with the Android toolchain, emulators and a phone connected by cable.</dd></div>
        <div><dt>Claude Remote Control</dt><dd>I can continue those local coding sessions from a browser or my phone. Execution and file access stay on the host computer, which must remain running.</dd></div>
        <div><dt>Claude models</dt><dd>I have tried Claude Opus, Sonnet and Fable in different roles, including Opus and Fable as Captain. Sonnet has also handled focused implementation and supporting tasks. The model choice has changed as I learn what works.</dd></div>
        <div><dt>GitHub & ChatGPT</dt><dd>GitHub holds the code, decisions, handoffs and automated checks. I also use ChatGPT to challenge ideas, review design and work on how the project is explained.</dd></div>
      </dl>
      <p class="hood-tools-foot">The repository carries the context between sessions. A role name alone does not give an agent the tools, access or hardware needed to do the job.</p>
    </div>
  </section>

  <section class="section" aria-labelledby="example">
    <div class="wrap">
      <div class="hood-example-layout">
        <div class="hood-example-copy"><p class="eyebrow">A concrete example</p><h2 id="example">A multi-day tour.<br>Several pieces of work.</h2><p>One long route has to become manageable days: daily limits, overnight stops, an elevation profile and a plan that reaches the phone.</p><p>Separate sessions can work on the daily stages, the shared planning logic and the phone handoff. The review brings them back to one question: does the whole journey make sense to the person planning it?</p><p>That is why sharing code is only part of the answer. The browser flow and the experience on the phone still need to be tried together.</p></div>
        <figure class="hood-example-figure">{example}<figcaption>The Meraner Höhenweg in the planner: daily stages, overnight stops and the full elevation profile. Select the image to inspect the details.</figcaption></figure>
      </div>
      <aside class="hood-lesson"><p class="eyebrow">What I learned</p><p>The work is more than asking AI to write code. It is keeping the problem, the decisions and the result connected.</p></aside>
    </div>
  </section>

  <section class="section alt" aria-labelledby="architecture">
    <div class="wrap">
      <div class="hood-section-heading"><p class="eyebrow">The engineering behind the experience</p><h2 id="architecture">The route runs on your device.</h2><p>The architecture follows a practical goal: change a route on the trail without needing a routing server. Downloading a new area still needs a connection; offline use depends on fully loaded maps and routing data.</p></div>
      <div class="hood-decisions">
        <div><h3>One shared routing core</h3><p>Kotlin and BRouter calculate routes on Android. TeaVM compiles shared code to WebAssembly for the browser planner. MapLibre draws the maps on both.</p></div>
        <div><h3>Maps built when needed</h3><p>A Cloudflare Worker manages requests and serves files from R2. Google Cloud Run Jobs build requested areas from open map data. A new build can take several minutes; retained versions can be reused.</p></div>
        <div><h3>Our own place search</h3><p>Online search runs on OnPath’s own service, with an index built from OpenStreetMap and town data from Overture Maps. Search on the phone still works without it in downloaded areas.</p></div>
        <div><h3>Sharing by choice</h3><p>Tours are stored locally. Optional pairing and live sharing encrypt their content on the device. Servers still handle metadata and connection data; links and devices need to be kept secure.</p></div>
      </div>
      <section class="hood-serverless" aria-labelledby="serverless">
        <h3 id="serverless">Serverless by design</h3>
        <p>OnPath has no server that waits around the clock. Map delivery, place search, the planner host and sync run as small programs that a request or a timer starts. A build job starts when a map is needed and stops when it is finished.</p>
        <ul>
          <li><b>Less to maintain.</b> There is no machine of our own to patch, restart or replace. The time goes into the app.</li>
          <li><b>Room for busy days.</b> Requests are handled side by side, and several map areas can be built at once. Fixed limits protect against overload.</li>
          <li><b>Separate parts.</b> Maps, search and planner are services of their own. A tour with its maps on the phone needs none of them.</li>
          <li><b>A way back.</b> New maps and search indexes are uploaded beside the current ones and go online only when complete. The search can return to its previous version within seconds.</li>
        </ul>
        <h4>Example: the place search</h4>
        <p>OnPath started out with Photon, the open search service run by komoot. Now it has its own: a small program answers each question from an index prepared in advance. It reads only the pieces a question needs and stores neither the search text nor the position.</p>
        <p>With our own index we can fix weak spots ourselves: typos, words such as “hut” or “cable car”, or missing villages. Fixed sets of questions show whether a new version finds more. We hope this will make the search better and better over the long term.</p>
      </section>
      <div class="hood-map-heading"><h3 id="runtime">Complete system map</h3><p>Devices calculate routes locally. The services supply maps, build new areas and handle optional sharing.</p></div>
      {responsive_diagram('system', 'The main connections between devices and services. App and browser load routing data from the planner host, which passes the files on from brouter.de. Place search runs on OnPath’s own search service.')}
      {_technology_choices()}
      <div class="hood-reference" aria-label="Architecture details">{disclosures}</div>
    </div>
  </section>

  <section class="section" aria-labelledby="shipping">
    <div class="wrap">
      <div class="hood-section-heading"><p class="eyebrow">From code to a tour</p><h2 id="shipping">A change needs more than a green check.</h2><p>Code review, automated checks, device testing and a deliberate release decision each cover a different part of the risk. They help find problems; they cannot guarantee that a release has no defects.</p></div>
      <ol class="hood-release-steps"><li><b>Check the change</b><p>Review the scope and code. Run the relevant tests and compare shared behaviour in app and browser.</p></li><li><b>Try the whole journey</b><p>Use the test app and test services. Check real interactions, including the phone and browser together.</p></li><li><b>Release deliberately</b><p>Update compatible services first. Try the Play build in internal testing before promoting it to the closed test.</p></li></ol>
      <div class="hood-reference" aria-label="Release details">{release_details}</div>
      <div class="hood-source-index" id="details"><h3>Explore the source</h3><p>This is a snapshot of an evolving project. The implementation and maintained documents live on GitHub.</p>{docs}<p class="hood-tool-docs">Tool documentation: <a href="https://code.claude.com/docs/en/remote-control">Claude Remote Control</a> · <a href="https://platform.claude.com/docs/en/models/overview">Claude models</a>.</p></div>
    </div>
  </section>

  <section class="section hood-outro"><div class="wrap"><div><p class="eyebrow">From the idea to the implementation</p><h2>Explore OnPath. Or help shape it.</h2><p>A small open-source project, with room for other perspectives and contributions.</p></div><div class="hood-outro-links"><a href="{about}">The idea behind OnPath</a><a href="{contribute}">Contribute to the project</a><a href="https://github.com/happychriss/OnPath">Browse the source on GitHub</a></div></div></section>
</article>
'''
