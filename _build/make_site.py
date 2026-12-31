"""Builds the Northwest Instruments site into ./site from the data files and geo.json.

site/
  index.html              home page (map, moving photo row, numbers)
  about.html, press-media.html, partners.html, contact.html, non-profit.html
  schools/<slug>.html     one page per school
  assets/site.css         every style
  assets/schools.js       the school list the home page map reads
  assets/home.js          map, instrument buttons, counting numbers
  assets/count.js         the numbers that count up
  assets/hero.js          the moving music staff behind the home page headline
  assets/photos.js        click a photo to see it big
  404.html                the page people see when an address does not exist
  blank-1.html and others one small page per old Wix address, each sends the visitor to the new page
  get_photos.sh           run once: copies the photos from Wix into photos/
  photos/                 the photos (made by get_photos.sh)
"""
import json, os, shutil, html
from schools_data import SCHOOLS
from pages_data import ABOUT_BIO, ABOUT_PHOTO, CONTACT_PHOTO, PRESS, NONPROFIT, PARTNERS, DONORS

OUT = "../_preview"  # run this from inside _build. It writes a fresh copy of the site next to this folder
MEDIA = "https://static.wixstatic.com/media/"
LOGO = "36740c_31d0704542584c329128ebfd96f5b7bf~mv2.png"
PHONE = "206-465-3676"
EMAIL = "northwestinstruments@yahoo.com"
geo = json.load(open("geo.json"))
e = html.escape


# ---- Photos. Every photo is a file in the site's photos folder (get_photos.sh downloads them from Wix once).
# photos/<name>.jpg is the big copy (up to 1600 wide). photos/small/<name>.jpg is the small copy (up to 1000 wide).
ROOT = ""      # "" for pages at the top of the site, "../" for the school pages
NAMES = {}     # wix media id -> file name


def name_photos():
    def add(pid, name):
        NAMES.setdefault(pid, name)          # a photo used in two places keeps its first name
    for s in SCHOOLS:
        add(s["hero"][0], f'{s["slug"]}-top')
        for n, g in enumerate(s["gallery"]):
            add(g[0], f'{s["slug"]}-{n + 2}')
    add(ABOUT_PHOTO, "preston")
    add(CONTACT_PHOTO[0], "contact")
    for n, (pid, _) in enumerate(PRESS):
        add(pid, f"press-{n + 1}")
    for n, (pid, _) in enumerate(NONPROFIT):
        add(pid, f"non-profit-{n + 1}")
    for p in PARTNERS:
        for n, pid in enumerate(p["photos"]):
            add(pid, f'{p["name"].lower().replace(" ", "-")}-{n + 1}')


def photo(pid, size):
    """Path to a photo file. Small copy for anything shown 1000 pixels wide or less."""
    if pid == LOGO:
        return f"{ROOT}photos/logo.png"
    return f'{ROOT}photos/{"small/" if size <= 1000 else ""}{NAMES[pid]}.jpg'


def shot(pid, alt, thumb=900, style="", cls="shot"):
    """A photo you can click to see big (photos.js does the clicking part)."""
    return (f'<button class="{cls}" type="button" data-full="{photo(pid, 1600)}">'
            f'<img src="{photo(pid, thumb)}" alt="{e(alt)}" loading="lazy"{style}></button>')


VIEWER = ('<dialog class="viewer" id="viewer"><img id="viewimg" alt="">'
          '<button type="button" id="viewprev" aria-label="Previous photo">&larr;</button>'
          '<button type="button" id="viewnext" aria-label="Next photo">&rarr;</button>'
          '<button type="button" id="viewclose" aria-label="Close">Close</button></dialog>')

NAV = [("Home", "index.html"), ("About", "about.html"), ("Schools", "index.html#schools"),
       ("Press/Media", "press-media.html"), ("Partners", "partners.html"), ("Contact", "contact.html")]


def top(root, here):
    nav = "".join(f'<a href="{root}{u}"{" aria-current=\"page\"" if n == here else ""}>{n}</a>' for n, u in NAV)
    return f"""<header class="top"><div class="in">
  <a class="brand" href="{root}index.html"><img src="{photo(LOGO, 200)}" alt="" onerror="this.remove()">Northwest Instruments</a>
  <nav class="nav">{nav}</nav>
  <a class="cta" href="{root}non-profit.html">Non-Profit 501(c)(3)</a>
</div></header>"""


def foot(root):
    nav = "".join(f'<a href="{root}{u}">{n}</a>' for n, u in NAV + [("Non-Profit 501(c)(3)", "non-profit.html")])
    return f"""<footer class="foot"><div class="in">
  <div><b>Northwest Instruments</b><br>&copy; 2026 | Northwest Instruments | All Rights Reserved</div>
  <div>Tel. (206)-465-3676<br><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  <nav>{nav}</nav>
</div></footer>"""


def page(title, root, here, main, scripts=(), viewer=False, head=""):
    tags = "\n".join(f'<script src="{root}assets/{s}"></script>' for s in scripts)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<link rel="stylesheet" href="{root}assets/site.css">{head}
</head>
<body id="top">
{top(root, here)}
{main}
{VIEWER if viewer else ""}
{foot(root)}
{tags}
</body>
</html>
"""


def paras(text):
    """Blank-line separated text into <p> tags. A line starting with "Q: " is a question."""
    out = []
    for p in text.split("\n\n"):
        p = p.strip()
        out.append(f'<p class="q">{e(p[3:])}</p>' if p.startswith("Q: ") else f"<p>{e(p)}</p>")
    return "\n".join(out)


NUMS = """<section class="nums" id="nums">
  <div><b data-to="150" data-end="+">150+</b>instruments donated</div>
  <div><b data-to="500" data-end="+">500+</b>students reached</div>
  <div><b data-to="11" data-end="">11</b>rural Washington school districts</div>
</section>"""


# ---------------------------------------------------------------- home page
def home():
    global ROOT
    ROOT = ""
    cards = "".join(
        f'<a href="schools/{s["slug"]}.html"><img src="{photo(s["hero"][0], 900)}" alt="Students at {e(s["school"])} with the donated instruments" loading="lazy"><span>{e(s["name"])}</span></a>'
        for s in SCHOOLS)
    # The second copy is what lets the row loop without a jump. Screen readers skip it.
    cards2 = cards.replace("<a ", '<a tabindex="-1" aria-hidden="true" ')
    about = next(s for s in SCHOOLS if s["slug"] == "thorp")
    main = f"""<main>
<section class="hero">
  <canvas id="staff" aria-hidden="true"></canvas>
  <p class="eyebrow">For Underfunded Schools</p>
  <h1>Procuring Instruments</h1>
  <p class="sub">We procure instruments for underfunded schools to advance their music programs and allow all students to experience the joys of music.</p>
  <div class="btns"><a class="btn dark" href="#schools">See the schools</a><a class="btn light" href="contact.html">Get in touch</a></div>
</section>

<div class="reel" aria-label="Photos from the schools"><div class="track">{cards}{cards2}</div></div>

{NUMS}

<section class="where" id="schools">
  <div class="pick">
    <h2>School Partnerships</h2>
    <p class="lead">We have partnered with 11 rural Washington school districts, procuring various band instruments according to the needs of the students.</p>
    <div class="switch" id="switch" role="group" aria-label="Show an instrument"></div>
    <p class="hint" id="hint" aria-live="polite"></p>
    <div class="rows" id="rows"></div>
  </div>
  <div class="mapbox" id="mapbox">
    <svg viewBox="0 0 {geo['W']} {geo['H']}" role="group" aria-label="Map of Washington with the schools">
      <path class="land" d="{geo['d']}"/>
      <g class="ref" aria-hidden="true">
        <circle cx="{geo['pts']['Seattle'][0]}" cy="{geo['pts']['Seattle'][1]}" r="5"/><text x="{geo['pts']['Seattle'][0]}" y="{geo['pts']['Seattle'][1]}" dx="12" dy="8">Seattle</text>
        <circle cx="{geo['pts']['Spokane'][0]}" cy="{geo['pts']['Spokane'][1]}" r="5"/><text x="{geo['pts']['Spokane'][0]}" y="{geo['pts']['Spokane'][1]}" dx="-12" dy="-12" text-anchor="end">Spokane</text>
      </g>
      <g id="dots"></g>
    </svg>
    <a class="tip" id="tip" hidden><img id="tipimg" alt="" onerror="this.style.display='none'" onload="this.style.display=''"><span><b id="tipname"></b><i id="tipsub"></i><em>Open page &rarr;</em></span></a>
  </div>
</section>

<section class="about">
  <a href="schools/{about['slug']}.html"><img src="{photo(about['hero'][0], 1400)}" alt="Students at {e(about['school'])} with the donated instruments" loading="lazy"></a>
  <div>
    <h2>About</h2>
    <p>We procure instruments for underfunded schools to advance their music programs and allow all students to experience the joys of music.</p>
    <a class="btn dark" href="about.html">Learn More</a>
  </div>
</section>

<section class="closing">
  <div>
    <h2>Donors</h2>
    <p>Our progress and success would not be possible without our generous donors. Thank you to everyone that has supported us! We have featured previous donors on our Partners page.</p>
    <a class="btn light" href="partners.html">Take Action</a>
  </div>
  <div>
    <h2>Connect With Us</h2>
    <p>Tel. (206)-465-3676<br>{EMAIL}</p>
    <a class="btn light" href="contact.html">Get in Touch</a>
  </div>
</section>
</main>"""
    return page("Northwest Instruments", "", "Home", main, ("schools.js", "home.js", "count.js", "hero.js"))


# ---------------------------------------------------------------- school pages
def school(i):
    global ROOT
    ROOT = "../"
    s = SCHOOLS[i]
    prev, nxt = SCHOOLS[i - 1], SCHOOLS[(i + 1) % len(SCHOOLS)]
    hid, hw, hh = s["hero"]
    big = hw >= 1000                                    # a small original would look blurry stretched across the page
    meta = f'<span><b>Band leader</b>{e(s["leader"])}</span>'
    if s["title"] != s["school"]:
        meta = f'<span><b>School</b>{e(s["school"])}</span>' + meta
    if s["program"]:
        meta += f'<span><b>Program</b>{e(s["program"])}</span>'
    heroimg = shot(hid, f'Students at {s["school"]} with the donated instruments', 1600, f' style="aspect-ratio:{hw}/{hh}"', "shot heroshot").replace(' loading="lazy"', "")
    head = f"""<a class="back" href="../index.html#schools">&larr; All schools</a>
<h1>{e(s["title"])}</h1>
<div class="meta">{meta}</div>"""
    lead = f'<div class="intro big">{head}{heroimg}</div>' if big else f'<div class="intro small"><div>{head}</div>{heroimg}</div>'
    got = ""
    if s["got"]:
        got = '<aside class="got"><h2>Instruments donated</h2><ul>' + "".join(f"<li>{e(g[0])}</li>" for g in s["got"]) + "</ul></aside>"
    shots = "".join(shot(pid, f'{s["name"]} photo {n + 1}', 1200, f' style="aspect-ratio:{w}/{h}"') for n, (pid, w, h) in enumerate(s["gallery"]))
    main = f"""<main class="page">
{lead}
<div class="cols{'' if got else ' one'}">
  <div class="story">
{paras(s["text"])}
  </div>
  {got}
</div>
<section class="gallery">
  <h2>Photos</h2>
  <div class="pair">{shots}</div>
</section>
<nav class="pager">
  <a href="{prev['slug']}.html"><small>&larr; Previous school</small>{e(prev['name'])}</a>
  <a href="{nxt['slug']}.html"><small>Next school &rarr;</small>{e(nxt['name'])}</a>
</nav>
</main>"""
    return page(f'{s["title"]} | Northwest Instruments', "../", "Schools", main, ("photos.js",), viewer=True)


# ---------------------------------------------------------------- the other pages
def about():
    global ROOT
    ROOT = ""
    main = f"""<main class="page">
<section class="who">
  <div>
    <h1>About Us</h1>
    <p class="name">Preston Takayama</p>
    {paras(ABOUT_BIO)}
  </div>
  <img src="{photo(ABOUT_PHOTO, 900)}" alt="Preston Takayama">
</section>
<section class="done">
  <h2>What We've Achieved</h2>
  {NUMS}
  <div class="btns left"><a class="btn dark" href="index.html#schools">See the schools</a></div>
</section>
</main>"""
    return page("About | Northwest Instruments", "", "About", main, ("count.js",))


def press():
    global ROOT
    ROOT = ""
    shots = "".join(shot(pid, alt, 1000) for pid, alt in PRESS)
    main = f"""<main class="page">
<h1>Press / Media</h1>
<div class="shots c3">{shots}</div>
</main>"""
    return page("Press/Media | Northwest Instruments", "", "Press/Media", main, ("photos.js",), viewer=True)


def partners():
    global ROOT
    ROOT = ""
    people = ""
    for p in PARTNERS:
        pics = "".join(shot(pid, p["name"], 900) for pid in p["photos"])
        text = paras(p["text"]).replace("littlebigtone@gmail.com", '<a href="mailto:littlebigtone@gmail.com">littlebigtone@gmail.com</a>')
        if pics:
            people += f'<section class="person"><div class="pics n{len(p["photos"])}">{pics}</div><div><h3>{e(p["name"])}</h3>{text}</div></section>'
        else:
            people += f'<section class="person nopic"><div><h3>{e(p["name"])}</h3>{text}</div></section>'
    names = "".join(f"<li>{e(n)}</li>" for n in DONORS)
    main = f"""<main class="page">
<header class="headline">
  <h1>Become a Partner</h1>
  <a class="btn dark" href="contact.html">Start the Partnership Journey</a>
</header>
<h2 class="section">Our Donors</h2>
{people}
<ul class="names">{names}</ul>
<section class="band">
  <h2>Start the Partnership Journey</h2>
  <a class="btn light" href="contact.html">Get Started Now</a>
</section>
</main>"""
    return page("Partners | Northwest Instruments", "", "Partners", main, ("photos.js",), viewer=True)


def contact():
    global ROOT
    ROOT = ""
    main = f"""<main class="page">
<h1>Contact Us</h1>
<section class="reach">
  <div>
    <h2>Contact Information</h2>
    <dl>
      <dt>Phone</dt><dd>{PHONE}</dd>
      <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
    </dl>
  </div>
  <img src="{photo(CONTACT_PHOTO[0], 1400)}" alt="{e(CONTACT_PHOTO[1])}" loading="lazy">
</section>
</main>"""
    return page("Contact | Northwest Instruments", "", "Contact", main)


def nonprofit():
    global ROOT
    ROOT = ""
    shots = "".join(shot(pid, alt, 1200) for pid, alt in NONPROFIT)
    main = f"""<main class="page">
<h1>Non-Profit 501 (c)(3)</h1>
<div class="docs">{shots}</div>
</main>"""
    return page("Non-Profit 501 (c)(3) | Northwest Instruments", "", "", main, ("photos.js",), viewer=True)


# ---------------------------------------------------------------- old Wix addresses and the not-found page
SITE = "https://northwestinstruments.org"
# Old Wix address -> new page. The old site named most school pages blank-1, blank-2 and so on.
MOVED = [(s["old"], f'schools/{s["slug"]}.html') for s in SCHOOLS] + [
    ("blank", "index.html#schools"),                                    # the old Donations page (list of schools)
    ("donations/mcfarland-middle-school", "schools/othello.html"),      # McFarland Middle School is in Othello
    ("non-profit501", "non-profit.html"),
]


def moved(old, new):
    """A small page that sits at an old address and sends the visitor to the new page."""
    up = "../" * old.count("/")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Northwest Instruments</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}/{new.split('#')[0]}">
<meta http-equiv="refresh" content="0; url={up}{new}">
<script>location.replace("{up}{new}");</script>
</head>
<body>
<p>This page has moved. <a href="{up}{new}">Open the new page.</a></p>
</body>
</html>
"""


def notfound():
    """404.html. Links start with / because this page shows up at any address that does not exist."""
    global ROOT
    ROOT = "/"
    rows = "".join(
        f'<a href="/schools/{s["slug"]}.html"><span class="w"><span class="n">{e(s["name"])}</span>'
        f'<span class="s">{e(s["leader"])}</span></span><span class="go">View page &rarr;</span></a>' for s in SCHOOLS)
    table = json.dumps({"/" + old: "/" + new for old, new in MOVED}, indent=1)
    head = f"""
<meta name="robots" content="noindex">
<script>
// Old Wix addresses. Someone who lands here from one is sent to the new page.
var MOVED = {table};
var to = MOVED[location.pathname.replace(/\\/+$/, "").toLowerCase()];
if (to) location.replace(to);
</script>"""
    main = f"""<main class="page">
<section class="lost">
  <h1>Page not found</h1>
  <p>This address is not on the site. It may be an old link from before the site was rebuilt.</p>
  <div class="btns"><a class="btn dark" href="/index.html">Go to the home page</a><a class="btn light" href="/contact.html">Contact us</a></div>
</section>
<h2 class="section">Schools</h2>
<div class="rows">{rows}</div>
</main>"""
    return page("Page not found | Northwest Instruments", "/", "", main, head=head)


# ---------------------------------------------------------------- write everything
name_photos()
if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(f"{OUT}/schools")
os.makedirs(f"{OUT}/assets")
for name, build in [("index", home), ("about", about), ("press-media", press), ("partners", partners), ("contact", contact), ("non-profit", nonprofit)]:
    open(f"{OUT}/{name}.html", "w").write(build())
for i, s in enumerate(SCHOOLS):
    open(f"{OUT}/schools/{s['slug']}.html", "w").write(school(i))
open(f"{OUT}/404.html", "w").write(notfound())
for old, new in MOVED:
    os.makedirs(os.path.dirname(f"{OUT}/{old}.html"), exist_ok=True)
    open(f"{OUT}/{old}.html", "w").write(moved(old, new))

ROOT = ""
data = [dict(name=s["name"], slug=s["slug"], school=s["school"], leader=s["leader"], side=s["side"],
             x=geo["pts"][s["name"]][0], y=geo["pts"][s["name"]][1], got=s["got"], thumb=photo(s["hero"][0], 500))
        for s in SCHOOLS]
open(f"{OUT}/assets/schools.js", "w").write(
    "// The schools on the home page map. Built by make_site.py from schools_data.py.\n"
    "// x and y are where the town sits on the map. got is [text, kind, count].\n"
    f"const MAP_W = {geo['W']}, MAP_H = {geo['H']};\n"
    "const SCHOOLS = " + json.dumps(data, indent=1, ensure_ascii=False) + ";\n")
for f in ("site.css", "home.js", "count.js", "hero.js", "photos.js"):
    shutil.copy(f"src/{f}", f"{OUT}/assets/{f}")
# ---- get_photos.sh: run once in Terminal. It copies every photo from Wix into the photos folder.
lines = [f'get "{pid}" "{name}"' for pid, name in NAMES.items()]
open(f"{OUT}/get_photos.sh", "w").write(f"""#!/bin/bash
# Copies every photo this site uses from Wix into the photos folder, so the site does not need Wix.
# Run it once from Terminal:   bash get_photos.sh
# It is safe to run again. Photos that are already there are skipped.

cd "$(dirname "$0")" || exit 1
mkdir -p photos/small
MEDIA="{MEDIA.rstrip('/')}"
failed=0

get() {{   # get <wix media id> <file name>
  if [ -s "photos/$2.jpg" ] && [ -s "photos/small/$2.jpg" ]; then echo "have  $2"; return; fi
  if curl -fsSL --retry 2 -o "photos/$2.jpg" "$MEDIA/$1/v1/fit/w_1600,h_1600,q_82/photo.jpg" \\
  && curl -fsSL --retry 2 -o "photos/small/$2.jpg" "$MEDIA/$1/v1/fit/w_1000,h_1000,q_80/photo.jpg"; then
    echo "saved $2"
  else
    echo "FAILED $2"; failed=$((failed + 1)); rm -f "photos/$2.jpg" "photos/small/$2.jpg"
  fi
}}

curl -fsSL --retry 2 -o photos/logo.png "$MEDIA/{LOGO}/v1/fit/w_240,h_240,q_90/logo.png" && echo "saved logo" || {{ echo "FAILED logo"; failed=$((failed + 1)); }}
""" + "\n".join(lines) + f"""

echo
echo "$(ls photos/*.jpg 2>/dev/null | wc -l | tr -d ' ') of {len(NAMES)} photos are in the photos folder. $failed failed."
""")
print("built", len(SCHOOLS), "school pages and 6 others,", len(MOVED), "old addresses, a not-found page,", len(NAMES), "photos")
