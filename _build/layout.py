"""Shared page shell for the Amityville FGT site (header, footer, head tags)."""
import os

SITE = "https://www.amityvillefgt.com"
YOUTUBE = "https://www.youtube.com/@AFGTINC"
# Bump VERSION whenever site.css, site.js or church.js change, so browsers load the new copy.
VERSION = "20261129b"
NAV = [
    ("Welcome", ""),
    ("About us", "Pages/About/"),
    ("New here", "Pages/About-You/"),
    ("Counseling", "Pages/Counseling/"),
    ("Outreach", "Pages/Outreach/"),
    ("Events", "Pages/Events/"),
    ("Messages", "Pages/Messages/"),
    ("Give", "Pages/Give/"),
]


def rel(depth):
    return "../" * depth if depth else ""


def page(path, title, desc, body, depth):
    r = rel(depth)
    a = r + "Pages/assets/"
    items = []
    for label, href in NAV:
        cur = ' aria-current="page"' if href == path else ""
        items.append(f'<li><a href="{r}{href or "index.html"}"{cur}>{label}</a></li>')
    nav = "\n          ".join(items)
    foot_links = "\n            ".join(
        f'<li><a href="{r}{h or "index.html"}">{l}</a></li>' for l, h in NAV)
    full_title = "Amityville Full Gospel Tabernacle" + (f" | {title}" if title else "")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full_title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{full_title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{SITE}/{path}">
  <meta property="og:image" content="{SITE}/Pages/assets/img/afgt-seal.png">
  <link rel="icon" href="{r}favicon.ico">
  <link rel="icon" type="image/png" sizes="32x32" href="{r}favicon-32x32.png">
  <link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
  <link rel="preload" href="{a}fonts/cinzel-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{a}site.css?v={VERSION}">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-head">
    <div class="wrap">
      <a class="brand" href="{r}index.html">
        <img src="{a}img/afgt-seal.png" alt="Amityville Full Gospel Tabernacle seal" width="52" height="52">
        <span>Amityville Full Gospel Tabernacle<small>Amityville, New York</small></span>
      </a>
      <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav class="nav" id="site-nav" aria-label="Main">
        <ul>
          {nav}
        </ul>
      </nav>
    </div>
  </header>
  <main id="main">
{body}
  </main>
  <footer class="site-foot">
    <div class="wrap">
      <div class="cols">
        <div>
          <div class="foot-brand">
            <img src="{a}img/afgt-seal.png" alt="" width="72" height="72">
            <p>Amityville Full Gospel Tabernacle</p>
          </div>
          <p class="motto">Reach the heart, save the soul.</p>
          <p>Organized 1961</p>
        </div>
        <div>
          <h2>Visit</h2>
          <p>30 Brefni Street<br>Amityville, NY 11701</p>
          <p><a data-church-email href="#"></a></p>
          <p><a href="{YOUTUBE}" rel="noopener">Watch us on YouTube</a></p>
        </div>
        <div>
          <h2>Pages</h2>
          <ul>
            {foot_links}
          </ul>
        </div>
      </div>
      <p class="legal">Senior Pastor Bishop William H. Walker II and Lady Peggy L. Walker.</p>
    </div>
  </footer>
  <script src="{a}data/church.js?v={VERSION}"></script>
  <script src="{a}site.js?v={VERSION}"></script>
</body>
</html>
"""


def write(root, path, title, desc, body):
    depth = path.count("/")
    out = os.path.join(root, path, "index.html") if path else os.path.join(root, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(page(path, title, desc, body, depth))
