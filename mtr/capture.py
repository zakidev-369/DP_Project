"""Browser sees a single virtual URL backed by a local fixture. All network requests are intercepted."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from .detect import inspect_regions

ROOT = Path(__file__).resolve().parent
PAGES = {f"https://demo.test/{p.stem}": p for p in sorted((ROOT/"demo-sites").glob("*.html"))}
VIEW = {"width":1366,"height":768}
EXTRACT = """() => Array.from(document.querySelectorAll('button, a, p, h1, h2')).flatMap(el => {
    const b=el.getBoundingClientRect(), style=getComputedStyle(el);
    if(!el.checkVisibility({opacityProperty:true,visibilityProperty:true}) || b.width<1 || b.height<1 ||
       b.left<0 || b.top<0 || b.right>innerWidth || b.bottom>innerHeight || !el.innerText.trim()) return [];
    return [{text:el.innerText.trim(),tag:el.localName,font:parseFloat(style.fontSize),
      color:style.color,background:style.backgroundColor,
      box:[Math.floor(b.x),Math.floor(b.y),Math.ceil(b.right)-Math.floor(b.x),Math.ceil(b.bottom)-Math.floor(b.y)]}];
})"""


def capture(url):
    source = PAGES[url].read_text(encoding="utf8")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(timeout=10000)
        try:
            page = browser.new_page(viewport=VIEW, device_scale_factor=1, service_workers="block")
            page.route("**/*", lambda r: r.fulfill(status=200,content_type="text/html; charset=utf-8",body=source)
                       if r.request.url == url and r.request.resource_type == "document" else r.abort())
            page.goto(url, timeout=5000)
            regions = page.evaluate(EXTRACT)
            png = page.screenshot(animations="disabled",timeout=5000)
        finally:
            browser.close()
    return png, regions, inspect_regions(png, regions)
