"""404 page. Run from _build: python p_404.py
Uses <base href=BASE> so links work from any missing URL.
BASE is "/AmityvilleFGT/" while the site is on amityvillefgt.github.io;
change it to "/" once www.amityvillefgt.com is connected."""
BASE = "/AmityvilleFGT/"
import layout

BODY = """
    <section class="page-head">
      <div class="wrap">
        <h1>Page not found</h1>
        <p>We could not find that page, but you are always welcome here.</p>
      </div>
    </section>

    <section>
      <div class="wrap">
        <p class="lede">The link may be old or mistyped. Try one of these instead.</p>
        <div class="actions">
          <a class="btn btn-wine" href="index.html">Go to the welcome page</a>
          <a class="btn btn-gold" href="Pages/Events/">See events</a>
          <a class="btn btn-wine" href="Pages/About-You/">Plan your visit</a>
        </div>
      </div>
    </section>
"""

if __name__ == "__main__":
    html = layout.page("404", "Page not found", "Page not found.", BODY, 0)
    html = html.replace("<head>\n", '<head>\n  <base href="' + BASE + '">\n  <meta name="robots" content="noindex">\n', 1)
    with open("../404.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("built 404.html")
