"""Bilingual overview of OnPath’s tour features."""

def icon(name):
    paths = {
        'profiles': '<path d="m2 19 6-12 5 9 3-6 6 9H2Z"/><path d="m6 11 2 2 2-1"/>',
        'round': '<path d="M19 8a8 8 0 1 0 1 7M19 3v5h-5"/>',
        'computer': '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8m-4-4v4"/>',
        'gpx': '<path d="M14 3H5v18h14V8l-5-5Zm0 0v5h5M8 13h8m-8 4h5"/>',
        'check': '<path d="m5 12 4 4 10-10"/>',
    }
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+paths[name]+'</svg>'


def overview(lang):
    de = lang == 'de'
    title = 'Passt OnPath<br>zu deinen Touren?' if de else 'Does OnPath fit<br>your kind of tour?'
    profiles = ['Wandern', 'Fahrrad', 'Gravelbike', 'E-Bike', 'MTB', 'E-MTB'] if de else ['Hike', 'Bike', 'Gravelbike', 'E-bike', 'MTB', 'E-MTB']
    p_title = 'Wandern und Radfahren.' if de else 'Hiking and cycling.'
    p_text = ('Sechs Tourenprofile stimmen die Wegwahl auf deine Aktivität ab – mit Blick auf Untergrund und Wegschwierigkeiten.' if de else
              'Six activity profiles adapt route choices to your activity, taking surfaces and path difficulty into account.')
    p_note = 'Beim Wandern wählst du die Schwierigkeit von T1 bis T5.' if de else 'For hiking, choose your difficulty from T1 to T5.'
    map_title = 'Eine Karte fürs Draußensein.' if de else 'A map made for the outdoors.'
    map_text = ('Ausgeschilderte Wander- und Radwege, interessante Orte und Wegschwierigkeiten. Damit du vor dem Start genauer hinschauen kannst.' if de else
                'Waymarked hiking and cycling routes, places to explore and path difficulty. Take a closer look before setting off.')
    cards = [
        ('round', 'Eine Runde machen.' if de else 'Go for a round trip.',
         'Vorschläge nach deiner Zeit und den gewünschten Höhenmetern – mit Rückkehr zum Ausgangspunkt.' if de else 'Suggestions based on your time and preferred elevation gain, returning to where you started.',
         '#rundtouren', 'So findest du deine Runde' if de else 'Find your round trip'),
        ('computer', 'Browser- und Mehrtagesplanung.' if de else 'Browser and multi-day planning.',
         'Plane Tages- und Mehrtagestouren bequem im Browser – mit Höhenprofil, Tagesetappen und Übernachtungen. Auf dem Handy bearbeiten und navigieren.' if de else 'Plan day trips and multi-day tours in your browser, with an elevation profile, daily stages and overnight stops. Edit and navigate them on your phone.',
         '#browser', 'So funktioniert der Browserplaner' if de else 'How the browser planner works'),
        ('gpx', 'Deine Touren mitnehmen.' if de else 'Keep your tours with you.',
         'GPX-Dateien importieren, eigene Touren aufzeichnen und exportieren. Tourenpläne per Link teilen.' if de else 'Import GPX files, record and export your own tours. Share route plans with a link.',
         '/hilfe/gpx/' if de else '/help/gpx/', 'Touren nutzen und teilen' if de else 'Use and share your tours'),
    ]
    items=''.join(f'<article class="tour-detail"><div class="tour-icon">{icon(key)}</div><h3>{head}</h3><p>{text}</p><a class="text-link" href="{href}">{label}</a></article>' for key,head,text,href,label in cards)
    labels=''.join(f'<li>{p}</li>' for p in profiles)
    return f'''<section class="section tour-fit" id="touren" aria-labelledby="tour-fit-title">
 <span id="vergleich" class="anchor-alias"></span>
 <div class="wrap">
  <div class="tour-intro"><h2 id="tour-fit-title">{title}</h2></div>
  <div class="tour-lead-grid">
   <article class="tour-profiles">
    <div class="tour-icon">{icon('profiles')}</div>
    <h3>{p_title}</h3><p>{p_text}</p>
    <ul class="tour-profile-list" aria-label="{'Tourenprofile' if de else 'Activity profiles'}">{labels}</ul>
    <p class="tour-profile-note">{p_note}</p>
   </article>
   <article class="tour-map">
    <a class="tour-map-visual" href="{'/hilfe/route-planen/' if de else '/help/planning/'}" aria-label="{'Mehr über die Outdoor-Karte' if de else 'More about the outdoor map'}">
     <img src="/assets/app/karte-einkehr.webp" alt="{'OnPath-Karte oberhalb von Algund mit Wanderroute und zwei markierten Einkehrmöglichkeiten' if de else 'OnPath map above Algund showing a hiking route and two marked places to eat'}" loading="lazy" width="704" height="749">
    </a>
    <div class="tour-map-copy"><h3>{map_title}</h3><p>{map_text}</p></div>
   </article>
  </div>
  <div class="tour-details">{items}</div>
  <p class="tour-included">{icon('check')}<strong>{'Diese Funktionen bleiben kostenlos.' if de else 'These features will remain free.'}</strong></p>
 </div>
</section>'''
