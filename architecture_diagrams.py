"""Readable native SVG diagrams. The desktop and narrow versions carry the same facts."""
from html import escape

GREEN='#3C7C66'
BLUE='#50788E'
VIOLET='#797693'
INK='#294338'
MUTED='#52685D'


def start(key,w,h,title,description):
    return (f'<svg class="hood-flow-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{key}-title {key}-desc">'
            f'<title id="{key}-title">{escape(title)}</title><desc id="{key}-desc">{escape(description)}</desc>'
            '<defs>'+''.join(f'<marker id="{key}-{i}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>' for i,c in enumerate([GREEN,BLUE,VIOLET]))+'</defs>'
            f'<rect width="{w}" height="{h}" rx="20" fill="#F1F5F3"/>')


def text(x,y,value,size=18,color=INK,bold=False):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}"'+(' font-weight="700"' if bold else '')+'>'+escape(value)+'</text>'


def card(x,y,w,h,title,lines,color=GREEN,dark=False,large=False):
    fill='#245F46' if dark else '#FFFFFF'
    fg='#FAFAF6' if dark else INK
    s=f'<rect x="{x+3}" y="{y+5}" width="{w}" height="{h}" rx="16" fill="#DCE6DF" opacity=".65"/>'
    s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{color if dark else "#D3DFD7"}"/>'
    s+=text(x+20,y+35,title,26 if large else 22,fg,True)
    for i,line in enumerate(lines):s+=text(x+20,y+68+i*(28 if large else 25),line,22 if large else 18,fg if dark else MUTED)
    return '<g class="hood-flow-node" data-x="'+str(x)+'" data-w="'+str(w)+'">'+s+'</g>'


def path(key,d,tone=0):
    c=[GREEN,BLUE,VIOLET][tone]
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.5" marker-end="url(#{key}-{tone})"/>'


def team(mobile=False):
    key='team-narrow' if mobile else 'team-wide'
    desc='Christian owns product decisions and production releases. The project lead coordinates assignments. The Captain plans and reviews. App, planner and cloud sessions implement and test the work. Assignments are relayed through the project lead.'
    if mobile:
        s=start(key,400,1050,'Product owner and AI roles',desc)
        roles=[('Product owner',['Christian: priorities,','tests and release approval.'],GREEN,True),('Project lead',['Coordinates conversations','and relays assignments.'],GREEN,False),('Captain',['Splits work; checks scope','and the product vision.'],GREEN,False),('App sessions',['Local builds, emulator','and a phone over cable.'],GREEN,False),('Planner sessions',['Browser implementation','and app / planner checks.'],BLUE,False),('Cloud sessions',['Website, documentation','and additional reviews.'],VIOLET,False)]
        s+=path(key,'M200 468 C200 510 28 500 28 522')
        s+='<path d="M28 522 V924" stroke="#B6C7BD" stroke-width="2.5" fill="none"/>'
        for i,(title,lines,c,dark) in enumerate(roles):
            y=24+i*156 if i<3 else 546+(i-3)*156
            if 0<i<3:s+=path(key,f'M200 {y-24} C200 {y-10} 200 {y-10} 200 {y}')
            if i>=3:s+=path(key,f'M28 {y+66} C38 {y+66} 42 {y+66} 56 {y+66}',i-3)
            s+=card(20 if i<3 else 56,y,360 if i<3 else 324,132,title,lines,c,dark,True)
        s+=text(24,1000,'The Captain plans the work.',22)+text(24,1030,'The project lead relays it.',22)
    else:
        s=start(key,1200,535,'Product owner and AI roles',desc)
        s+=path(key,'M370 100 C395 100 405 100 430 100')+path(key,'M770 100 C795 100 805 100 830 100')
        s+=path(key,'M1000 168 C1000 230 200 215 200 288')
        s+=path(key,'M1000 168 C1000 220 600 215 600 288',1)
        s+=path(key,'M1000 168 C1000 220 1000 230 1000 288',2)
        s+=card(30,34,340,134,'Product owner',['Christian sets priorities, tests','outdoors and approves releases.'],dark=True)
        s+=card(430,34,340,134,'Project lead',['Coordinates conversations','and relays assignments.'])
        s+=card(830,34,340,134,'Captain',['Splits the work and checks it','against scope and vision.'])
        s+=card(30,288,340,134,'App sessions',['Local builds, emulator and','a phone connected by cable.'])
        s+=card(430,288,340,134,'Planner sessions',['Browser implementation and','app / planner checks.'],BLUE)
        s+=card(830,288,340,134,'Cloud sessions',['Website, documentation','and additional reviews.'],VIOLET)
        s+=text(32,475,'The Captain plans the work; the project lead relays assignments to the specialist sessions.',18)
        s+=text(32,507,'Code review and tests support the decision. Christian retains product and release responsibility.',18)
    return s+'</svg>'


def system():
    key='system-wide'
    desc='The app and browser calculate routes locally. The app downloads maps from the map service and uses the planner host for optional encrypted sync and live sharing. The browser uses its host for maps and routing data. Cloudflare Workers coordinate map requests, R2 stores built maps, and Cloud Run builds new areas from source data. Online place search runs on OnPath’s own search service. Routing data originally comes from brouter.de and is passed on by the planner host.'
    s=start(key,1200,860,'Complete system map',desc)
    # Quiet service boundaries; every connection remains visible above the surfaces.
    s+='<rect x="390" y="18" width="420" height="604" rx="18" fill="#E6EFE9"/>'
    s+='<rect x="870" y="18" width="306" height="434" rx="18" fill="#E9EFF3"/>'
    s+=text(26,53,'Devices',19,bold=True)+text(412,53,'Cloudflare',19,bold=True)+text(892,53,'Google Cloud',19,bold=True)
    s+=path(key,'M284 162 C340 162 356 162 416 162')
    s+=path(key,'M284 418 C340 418 356 499 416 499',1)
    s+=path(key,'M70 240 C70 298 330 270 330 312 C330 400 330 482 416 482',2)
    s+=path(key,'M780 138 C835 138 845 138 896 138')
    s+=path(key,'M1035 250 C1035 270 849 267 849 335 C849 346 814 346 782 346',2)
    s+=path(key,'M570 394 C570 415 570 414 570 438',1)
    s+=path(key,'M510 280 C510 265 510 262 510 244')
    s+=path(key,'M742 439 C839 412 839 263 742 242',1)
    s+=path(key,'M1035 300 C1035 285 1035 275 1035 252',1)
    s+=text(301,146,'maps',15)+text(300,430,'host',15,color=BLUE)+text(294,320,'sync / live',15,color=VIOLET)
    s+=text(803,116,'build request',14)+text(816,287,'publish',14,color=VIOLET)
    s+=text(524,267,'read files',14)+text(583,421,'tiles',14,color=BLUE)
    s+=card(24,90,260,150,'Android app',['Kotlin · Compose · MapLibre','BRouter runs on the phone','Offline in loaded areas'])
    s+=card(24,344,260,150,'Browser planner',['TypeScript · MapLibre','Shared Kotlin as Wasm','Routes run in the browser'],BLUE)
    s+=card(420,90,360,152,'Map service (“doorman”)',['Worker: requests, limits, builds','D1: queue and request state','Serves versioned files from R2'])
    s+=card(420,280,360,114,'R2 map storage',['Maps, terrain, contours, paths','POIs and offline search data'])
    s+=card(420,438,360,152,'Planner host',['Page, map tiles and routing data','D1: encrypted sync mailbox','and optional live sharing'],BLUE)
    s+=card(900,90,270,160,'Cloud Run Jobs',['Build a requested map area','Planetiler and other tools.','Publishes result and status.'],VIOLET)
    s+=card(900,300,270,126,'Cloud Storage',['OSM extracts and','map-building source files.'],BLUE)
    s+=text(26,668,'Place search and source data',19,bold=True)
    s+=card(24,690,354,142,'brouter.de',['Source of the routing data;','passed on by the planner host.'],BLUE)
    s+=card(422,690,354,142,'OnPath search',['Own Worker with its index in R2.','Text and rough position, not stored.'],VIOLET)
    s+=card(820,690,354,142,'Open map sources',['OSM extracts and elevation data;','water polygons and Natural Earth.'])
    return s+'</svg>'


def responsive_diagram(kind,caption):
    if kind=='system':
        return ('<figure class="hood-live-diagram"><div class="hood-system-scroll" tabindex="0" '
                'role="region" aria-label="Complete system map. Scroll horizontally to see the full diagram.">'
                +system()+'</div><figcaption>'+caption+
                '<span class="hood-system-scroll-hint">Scroll sideways to view the full system map.</span>'
                '</figcaption></figure>')
    renderer=team
    return ('<figure class="hood-live-diagram"><div class="hood-diagram-wide">'+renderer()+'</div>'
            '<div class="hood-diagram-narrow">'+renderer(True)+'</div><figcaption>'+caption+'</figcaption></figure>')
