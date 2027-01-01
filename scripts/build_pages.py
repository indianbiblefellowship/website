#!/usr/bin/env python3
"""Generate the static HTML pages for Indian Bible Fellowship."""

from pathlib import Path
import json
import html

ROOT = Path(__file__).resolve().parents[1]
GALLERY = json.loads(Path("/tmp/gallery-meta.json").read_text())
BELIEFS = (
    Path("/tmp/ibf-beliefs-block.html")
    .read_text()
    .split("<script>")[0]
    .replace('<main class="ibf-main">', '<div class="ibf-main">')
    .replace("</main>", "</div>")
    .rstrip()
    + "\n"
)

SITE = "https://indianbiblefellowship.org"
OG_IMAGE = SITE + "/assets/brand/IBF-social-share-lockup-1200x630.png"

NAV = [
    ("/", "Home", "home"),
    ("/what-we-believe", "What We Believe", "beliefs"),
    ("https://app.exchangemessage.org/intro.html?translation=esv", "The Gospel", "gospel"),
    ("/fellowship", "Fellowships", "fellowship"),
    ("/events", "Annual Events", "events"),
    ("/pictures", "Gallery", "gallery"),
    ("/contact", "Contact Us", "contact"),
]

JSONLD = """
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "url": "https://indianbiblefellowship.org",
    "name": "Indian Bible Fellowship",
    "image": "https://indianbiblefellowship.org/assets/brand/IBF-header-lockup.png"
  }
  </script>
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Organization",
    "legalName": "Indian Bible Fellowship",
    "name": "Indian Bible Fellowship",
    "url": "https://indianbiblefellowship.org",
    "address": "910 Twyla Road\\nCary, NC, 27519\\nUnited States",
    "email": "indianbiblefellowship@gmail.com",
    "telephone": "9195345689",
    "sameAs": [
      "https://x.com/IBFCary",
      "https://www.youtube.com/@IndianBibleFellowship",
      "https://www.facebook.com/p/Indian-Bible-Fellowship-Cary-NC-61570493698700/"
    ]
  }
  </script>
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "LocalBusiness",
    "name": "Indian Bible Fellowship",
    "image": "https://indianbiblefellowship.org/assets/brand/IBF-header-lockup.png",
    "address": "910 Twyla Road\\nCary, NC, 27519\\nUnited States",
    "telephone": "9195345689",
    "email": "indianbiblefellowship@gmail.com",
    "openingHours": "Mo 00:00-00:00, Tu 00:00-00:00, We 00:00-00:00, Th 00:00-00:00, Fr 00:00-00:00, Sa 00:00-00:00, Su 00:00-00:00"
  }
  </script>
"""


def nav_html(active, mobile=False):
    items = []
    for href, label, key in NAV:
        current = ' aria-current="page"' if key == active else ""
        extra = ' target="_blank" rel="noopener"' if key == "gospel" else ""
        items.append(f'      <a href="{href}"{current}{extra}>{label}</a>')
    return "\n".join(items)


def header(active):
    return f"""  <a class="skip-link" href="#page">Skip to Content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="logo-link" href="/">
        <img src="/assets/brand/IBF-header-lockup.png" alt="Indian Bible Fellowship" width="2500" height="758">
      </a>
      <nav class="nav-desktop" aria-label="Primary">
{nav_html(active)}
      </nav>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Open Menu">
        <span></span>
      </button>
    </div>
    <nav class="nav-mobile" id="mobile-nav" aria-label="Mobile">
{nav_html(active, True)}
    </nav>
  </header>"""


FOOTER = """  <footer class="site-footer">
    <div class="footer-inner">
      <a class="footer-logo" href="/">
        <img src="/assets/brand/IBF-footer-lockup-white.png" alt="Indian Bible Fellowship" width="2500" height="758">
      </a>
      <div>
        <h2>Location</h2>
        <p>910 Twyla Road</p>
        <p>Cary, NC 27519</p>
        <p><a href="https://maps.app.goo.gl/RWFDKLPLD6JXDCrp9" target="_blank" rel="noopener">Maps and Directions →</a></p>
      </div>
      <div>
        <h2>Contact</h2>
        <p><a href="tel:9195345689">919-534-5689</a></p>
        <p><a href="mailto:indianbiblefellowship@gmail.com">indianbiblefellowship@gmail.com</a></p>
        <p><a href="/contact">Contact Us →</a></p>
      </div>
    </div>
  </footer>"""


def page(path, title, description, canonical, active, body, extra_head="", extra_js="", body_class=""):
    og_title = html.escape(title, quote=True)
    desc = html.escape(description, quote=True)
    cls = f' class="{body_class}"' if body_class else ""
    doc = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" type="image/x-icon" href="/favicon.ico">
  <link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
  <meta property="og:site_name" content="Indian Bible Fellowship">
  <meta property="og:title" content="{og_title}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="{og_title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{OG_IMAGE}">
  <meta name="twitter:url" content="{canonical}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Nunito+Sans:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/site.css">
  {extra_head}
  {JSONLD}
</head>
<body{cls}>
{header(active)}
  <main id="page">
{body}
  </main>
{FOOTER}
  <script src="/js/site.js"></script>
  {extra_js}
</body>
</html>
"""
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(doc)
    print("wrote", path)


HOME_BODY = """    <section class="welcome wrap">
      <h1>welcome to ibf</h1>
      <p>We are a gospel-centered community of Indian Christians in the Research Triangle area, meeting since our first Christmas service in 2015. Our desire is to grow in Christ as we study God's Word, pray, worship and fellowship together, encouraging one another in our walk with the Lord.</p>
      <p>We are a diverse family representing different Indian states, languages and backgrounds, united by our faith in Jesus Christ. We gather on the third Saturday of each month at College Park Baptist Church in Cary, North Carolina.</p>
      <p>Whether you are a longtime follower of Christ or exploring faith for the first time and seeking Christ-centered community with fellow Indian believers, we warmly invite you to join us!</p>
    </section>
    <section class="upcoming wrap" aria-labelledby="upcoming-title">
      <!-- Monthly update: change the month, day, year, weekday, time, and study copy in this card. -->
      <article class="invite-card">
        <div class="invite-date">
          <p class="invite-month">JAN</p>
          <p class="invite-day">16</p>
          <p class="invite-year">2027</p>
          <p class="invite-when">Saturday, 6:00 PM</p>
        </div>
        <div class="invite-body">
          <p class="invite-eyebrow">UPCOMING</p>
          <h2 id="upcoming-title">Family Fellowship</h2>
          <div class="invite-copy">
            <p>Join us as we continue to explore Paul's letter to the Romans through Scripture study, worship, and prayer. Afterward, we will enjoy fellowship over a delicious Indian potluck dinner, a wonderful opportunity to connect with fellow Indian believers.</p>
            <p>We look forward to seeing you!</p>
          </div>
          <div class="invite-actions">
            <a class="btn" href="/contact">RSVP</a>
          </div>
        </div>
      </article>
    </section>"""

# Use the live curly apostrophe in God's by replacing after write if needed.
HOME_BODY = HOME_BODY.replace("God's Word", "God’s Word")

FELLOWSHIP_BODY = """    <section class="fellowships-page">
      <h1>Our Fellowships</h1>
      <p class="fellowships-lead">Families, men and women gather monthly to study God’s Word, pray, and share a meal together.</p>
      <div class="card-grid">
        <article class="fellow-card">
          <img src="/assets/fellowship/family.webp" alt="Family Fellowship gathering" width="1800" height="1200">
          <div class="body">
            <h2>Family Fellowship</h2>
            <p class="schedule">3rd Saturday · 6:00 PM</p>
            <p>An evening for the whole family, where we sing hymns, do a systematic study of God’s Word (currently studying the book of Romans) to deepen our understanding of His truth, and conclude with a delicious Indian potluck dinner filled with home-cooked flavors, warm conversations, and joyful fellowship.</p>
          </div>
        </article>
        <article class="fellow-card">
          <img src="/assets/fellowship/mens.webp" alt="Men’s Bible Study gathering" width="1800" height="1200">
          <div class="body">
            <h2>Men’s Bible Study</h2>
            <p class="schedule">2nd Saturday · 8:00 AM</p>
            <p>A time for brothers in Christ to encourage one another in godly living. We start with a hearty Indian breakfast, then dive into a discipleship-focused book to equip us to be faithful at home, work and in the community.</p>
          </div>
        </article>
        <article class="fellow-card">
          <img src="/assets/fellowship/ladies.webp" alt="Ladies’ Bible Study gathering" width="1800" height="1200">
          <div class="body">
            <h2>Ladies’ Bible Study</h2>
            <p class="schedule">Last Friday · 6:00 PM</p>
            <p>A Christ-centered gathering for women to study a discipleship-focused book, share testimonies, pray, and offer mutual encouragement.</p>
          </div>
        </article>
      </div>
    </section>"""

EVENTS_BODY = """    <section class="events-page">
      <header class="page-hero">
        <h1>Annual Events</h1>
      </header>
      <article class="event-card tone-light" data-date="2027-12-31">
        <img src="/assets/events/new-years-eve.webp" alt="New Year’s Eve Service" width="1536" height="1024">
        <div class="overlay">
          <h2>New Year’s Eve Service</h2>
          <p>December 31, 2027, 10:00 PM</p>
        </div>
      </article>
      <article class="event-card tone-light" data-date="2027-03-26">
        <img src="/assets/events/good-friday.webp" alt="Good Friday Service" width="1376" height="768">
        <div class="overlay">
          <h2>Good Friday Service</h2>
          <p>March 26, 2027, 6:00 PM</p>
        </div>
      </article>
      <article class="event-card tone-light" data-date="2027-06-19">
        <img src="/assets/events/jordan-lake.webp" alt="Annual Family Picnic at Jordan Lake" width="1095" height="388">
        <div class="overlay">
          <h2>Annual Family Picnic @ Jordan Lake</h2>
          <p>June 19, 2027</p>
        </div>
      </article>
      <article class="event-card tone-light" data-date="2027-09-05">
        <div class="wilds-collage" role="img" aria-label="Weekend Family Camp at WILDS">
          <img class="wilds-mountains" src="/assets/events/wilds-mountains.webp" alt="" width="2000" height="1498">
          <img class="wilds-swing" src="/assets/events/wilds-swing.webp" alt="" width="1800" height="1200">
          <img class="wilds-rafting" src="/assets/events/wilds-rafting.webp" alt="" width="1600" height="1067">
        </div>
        <div class="overlay">
          <h2>Weekend Family Camp @ WILDS</h2>
          <p>September 3-5, 2027</p>
        </div>
      </article>
      <article class="event-card tone-dark" data-date="2027-12-25">
        <img src="/assets/events/christmas.webp" alt="Christmas Service" width="1536" height="1024">
        <div class="overlay">
          <h2>Christmas Service</h2>
          <p>December 25, 2027, 11:00 AM</p>
        </div>
      </article>
    </section>"""

gallery_buttons = []
for item in GALLERY:
    ar = round(item["w"] / item["h"], 4)
    alt = html.escape(item["alt"], quote=True)
    gallery_buttons.append(
        f'      <button type="button" style="--ar:{ar}" aria-label="{alt}">'
        f'<img src="{item["src"]}" alt="{alt}" width="{item["w"]}" height="{item["h"]}" loading="lazy"></button>'
    )

GALLERY_BODY = (
    '    <section class="gallery-page">\n'
    '      <header class="page-hero">\n'
    '        <h1>Gallery</h1>\n'
    '      </header>\n'
    '      <div class="gallery-strips">\n'
    + "\n".join(gallery_buttons)
    + "\n      </div>\n"
    "    </section>\n"
    '    <div class="lightbox" id="lightbox" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Photo viewer">\n'
    '      <button class="lightbox-close" type="button" aria-label="Close photo">×</button>\n'
    '      <button class="lightbox-prev" type="button" aria-label="Previous photo">‹</button>\n'
    '      <img alt="">\n'
    '      <button class="lightbox-next" type="button" aria-label="Next photo">›</button>\n'
    '      <p class="lightbox-caption"></p>\n'
    "    </div>"
)

CONTACT_BODY = """    <section class="contact-page">
      <header class="page-hero">
        <h1>Contact Us</h1>
      </header>
      <div class="contact-card">
        <p class="intro">Interested in learning more about Indian Bible Fellowship? Share a few details below and we will be in touch soon. We look forward to welcoming you.</p>
        <p class="form-status" id="form-status" role="status" aria-live="polite"></p>
        <form id="contact-form" novalidate>
          <div class="hp" aria-hidden="true">
            <label for="company">Company</label>
            <input id="company" name="company" type="text" tabindex="-1" autocomplete="off">
          </div>
          <fieldset class="field">
            <legend>Name</legend>
            <div class="name-row">
              <div class="field">
                <label for="first-name">First Name <span class="req">(required)</span></label>
                <input id="first-name" name="first_name" type="text" autocomplete="given-name" required>
                <p class="error">Please enter your first name.</p>
              </div>
              <div class="field">
                <label for="last-name">Last Name <span class="req">(required)</span></label>
                <input id="last-name" name="last_name" type="text" autocomplete="family-name" required>
                <p class="error">Please enter your last name.</p>
              </div>
            </div>
          </fieldset>
          <div class="field">
            <label for="phone">Phone <span class="req">(required)</span></label>
            <input id="phone" name="phone" type="tel" autocomplete="tel" required>
            <p class="error">Please enter a valid phone number.</p>
          </div>
          <div class="field">
            <label for="email">Email <span class="req">(required)</span></label>
            <input id="email" name="email" type="email" autocomplete="email" required>
            <p class="error">Please enter a valid email address.</p>
          </div>
          <div class="field">
            <label for="message">Message</label>
            <textarea id="message" name="message"></textarea>
          </div>
          <button class="btn" type="submit">SEND</button>
        </form>
      </div>
    </section>"""

NOT_FOUND_BODY = """    <section class="not-found wrap">
      <h1>Page not found</h1>
      <p>We couldn't find the page you were looking for.</p>
      <a class="btn" href="/">Home</a>
    </section>"""

BELIEFS_BODY = "    " + BELIEFS.replace("\n", "\n    ")


def main():
    page(
        "index.html",
        "Indian Bible Fellowship | Connect, Study the Word, Grow in Faith",
        "Indian Bible Fellowship is a gospel-centered Indian church in Cary and Raleigh, NC. Christians from Telugu, Tamil, Hindi, Malayalam and other Indian languages gather monthly for Bible study, worship and fellowship.",
        SITE,
        "home",
        HOME_BODY,
    )
    page(
        "what-we-believe/index.html",
        "What We Believe | Bible-Based Teaching - Indian Bible Fellowship",
        "Our Bible-based teaching rests on Scripture alone. See what Indian Bible Fellowship in Cary, NC believes about God, Christ, the gospel and the church.",
        SITE + "/what-we-believe",
        "beliefs",
        BELIEFS_BODY,
        extra_head='<link rel="stylesheet" href="/css/beliefs.css">',
        extra_js='<script src="/js/beliefs.js"></script>',
        body_class="page-white",
    )
    page(
        "fellowship/index.html",
        "Indian Bible Study Fellowship in Cary & Raleigh, NC - Indian Bible Fellowship",
        "Join our monthly family fellowship every third Saturday for Bible study, prayer, worship and an Indian potluck. All Indian Christians in the Research Triangle are welcome.",
        SITE + "/fellowship",
        "fellowship",
        FELLOWSHIP_BODY,
    )
    page(
        "events/index.html",
        "Christian Gatherings & Annual Events in Cary, NC | IBF - Indian Bible Fellowship",
        "Explore IBF’s upcoming gatherings, Indian Christmas and Good Friday services, New Year’s Eve service, Family Camps and Picnics. Find dates, locations and details.",
        SITE + "/events",
        "events",
        EVENTS_BODY,
        extra_js='<script src="/js/events.js"></script>',
        body_class="page-white",
    )
    page(
        "pictures/index.html",
        "Fellowship Photos & Celebrations | Indian Bible Fellowship - Indian Bible Fellowship",
        "See Indian Bible Fellowship families gathering for Christmas celebrations, Bible studies, hymn singing and picnics in Cary and the Research Triangle.",
        SITE + "/pictures",
        "gallery",
        GALLERY_BODY,
        extra_js='<script src="/js/gallery.js"></script>',
    )
    page(
        "contact/index.html",
        "Contact & Directions | Indian Bible Fellowship, Cary NC - Indian Bible Fellowship",
        "Looking for Indian Christian fellowship near Raleigh? Contact IBF, meeting at College Park Church, 910 Twyla Road, Cary, NC. Visitors are welcome.",
        SITE + "/contact",
        "contact",
        CONTACT_BODY,
        extra_js='<script src="/js/form-config.js"></script>\n  <script src="/js/contact.js"></script>',
        body_class="page-white",
    )
    page(
        "404.html",
        "Page not found - Indian Bible Fellowship",
        "The page you requested could not be found on the Indian Bible Fellowship website.",
        SITE + "/404.html",
        "",
        NOT_FOUND_BODY,
        body_class="page-white",
    )

    home_redirect = """<!DOCTYPE html>
<html lang="en-US">
<head>
  <meta charset="utf-8">
  <title>Indian Bible Fellowship</title>
  <link rel="canonical" href="https://indianbiblefellowship.org/">
  <meta http-equiv="refresh" content="0;url=/">
  <script>window.location.replace("/");</script>
</head>
<body>
  <p><a href="/">Continue to Indian Bible Fellowship</a></p>
</body>
</html>
"""
    (ROOT / "home").mkdir(exist_ok=True)
    (ROOT / "home" / "index.html").write_text(home_redirect)
    print("wrote home/index.html")


if __name__ == "__main__":
    main()
