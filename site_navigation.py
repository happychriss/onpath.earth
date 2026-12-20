"""Shared, bilingual navigation for the website's existing pages."""

GITHUB = 'https://github.com/happychriss/OnPath'


def brand(lang):
    home = '/de/' if lang == 'de' else '/'
    label = 'OnPath Startseite' if lang == 'de' else 'OnPath home'
    return (f'<a class="brand" href="{home}" aria-label="{label}">'
            '<img src="/assets/brand.svg" alt="" width="44" height="44">'
            '<span>OnPath</span></a>')


def header(lang, language_switch, current_path):
    de = lang == 'de'
    home = '/de/' if de else '/'
    help_path = '/de/hilfe/' if de else '/help/'
    labels = ('Die App', 'Touren', 'Routenplaner', 'Hilfe') if de else (
        'The app', 'Your tours', 'Route planner', 'Help')
    paths = (home + '#so-gehts', home + '#touren', home + '#browser', help_path)
    links = ''.join(
        f'<a href="{path}"' + (' aria-current="page"' if current_path == help_path and path == help_path else '')
        + f'>{label}</a>' for path, label in zip(paths, labels))
    return (
        f'<a class="skip" href="#inhalt">{"Zum Inhalt" if de else "Skip to content"}</a>'
        f'<header><div class="wrap header-row">{brand(lang)}'
        '<button class="menu" aria-expanded="false" aria-controls="navigation">'
        f'{"Menü" if de else "Menu"} <span aria-hidden="true">☰</span></button>'
        f'<nav id="navigation" aria-label="{"Hauptnavigation" if de else "Main navigation"}">'
        f'{links}{language_switch}</nav></div></header>')


def footer(lang):
    de = lang == 'de'
    groups = [
        ('OnPath nutzen', [('/de/wandern/', 'Wandern'), ('/de/radfahren/', 'Radfahren'),
                           ('https://plan.onpath.earth/', 'Routenplaner'), ('/de/ausprobieren/', 'Android-App testen'), ('/de/app-vergleich/', 'Navigations-Apps im Vergleich')]),
        ('Hilfe &amp; Kontakt', [('/de/hilfe/', 'Hilfe &amp; erste Schritte'),
                                ('mailto:info@onpath.earth', 'Kontakt'), (GITHUB + '/issues', 'Fehler melden ↗')]),
        ('Das Projekt', [('/de/idee/', 'Die Idee hinter OnPath'),
                         ('/de/unter-der-haube/', 'So funktioniert OnPath · EN'),
                         ('/de/mitmachen/', 'OnPath mitgestalten'), (GITHUB, 'Quellcode auf GitHub ↗')]),
    ] if de else [
        ('Use OnPath', [('/hiking/', 'Hiking'), ('/cycling/', 'Cycling'),
                        ('https://plan.onpath.earth/', 'Route planner'), ('/try/', 'Try the Android app'), ('/compare/', 'Navigation apps compared')]),
        ('Help &amp; contact', [('/help/', 'Help &amp; first steps'),
                               ('mailto:info@onpath.earth', 'Contact'), (GITHUB + '/issues', 'Report a problem ↗')]),
        ('The project', [('/about/', 'The idea behind OnPath'), ('/under-the-hood/', 'How OnPath works'),
                         ('/contribute/', 'Help shape OnPath'), (GITHUB, 'Source code on GitHub ↗')]),
    ]
    columns = ''.join(
        f'<nav aria-labelledby="footer-group-{i}"><h2 id="footer-group-{i}">{title}</h2>'
        + ''.join(f'<a href="{path}">{label}</a>' for path, label in links) + '</nav>'
        for i, (title, links) in enumerate(groups))
    tagline = ('Deine Tour. Einfach.<br>Wandern und Radfahren.' if de
               else 'Your route. Made simple.<br>Hiking and cycling.')
    founder = ('Ein unabhängiges Open-Source-Projekt von Christian Neuhaus.' if de
               else 'An independent open-source project by Christian Neuhaus.')
    legal_links = [('/de/datenschutz/', 'Datenschutz'), ('/de/impressum/', 'Impressum'),
                   ('/de/projekt/', 'Bild- und Datennachweise')] if de else [
                       ('/privacy/', 'Privacy'), ('/legal/', 'Legal notice'), ('/project/', 'Image &amp; data credits')]
    legal = ''.join(f'<a href="{path}">{label}</a>' for path, label in legal_links)
    project = '/de/projekt/#abschnitt-4' if de else '/project/#section-4'
    return (
        f'<footer><div class="wrap"><div class="footer-grid"><div>{brand(lang)}'
        f'<p>{tagline}</p><p class="fine">{founder}</p></div>{columns}</div>'
        '<div class="footer-bottom"><div class="footer-utility">'
        '<span>© 2026 OnPath · Christian Neuhaus</span>'
        f'<nav aria-label="{"Rechtliches und Nachweise" if de else "Legal information and credits"}">{legal}</nav></div>'
        f'<p class="footer-attribution">{"Kartenbilder" if de else "Map images"} '
        '<a href="https://www.openstreetmap.org/copyright">© OpenStreetMap'
        f'{"-Mitwirkende" if de else " contributors"}</a> · '
        '<a href="https://openmaptiles.org/">© OpenMapTiles</a> · '
        f'<a href="{project}">{"Höhendaten" if de else "Elevation data"}</a></p>'
        '</div></div></footer>'
        f'<button class="backtop" aria-label="{"Nach oben" if de else "Back to top"}" hidden>↑</button>')
