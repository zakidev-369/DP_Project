"""Optional Chromium alignment check on individually approved HTTPS pages."""
import json,sys
from urllib.parse import urlsplit
from probe import EvidenceLinker,FusedDetector,LocalStore,gate,fitz
from playwright.sync_api import sync_playwright

def validate(rows):
    if len(rows)!=20 or len({r['url'] for r in rows})!=20 or len({r['group'] for r in rows})!=5:
        raise ValueError('Require twenty distinct URLs and five independent groups')
    for r in rows:
        url=urlsplit(r['url'])
        if (url.scheme!='https' or not url.hostname or url.username or url.password or
            url.query or url.fragment or not r['permission_ref'].strip() or not r['group'].strip()
            or r['outside_dataset'] is not True or not r['selector'] or not r['expected_text']):
            raise ValueError('Check permission, group, URL, selector, text and exclusion')
class ChromiumCapture:
    @staticmethod
    def check(browser,r,store,k):
        ctx=browser.new_context(viewport={'width':1366,'height':768},device_scale_factor=1,
                                service_workers='block',accept_downloads=False)
        try:
            page=ctx.new_page()
            page.set_default_timeout(6500)
            def allow(route):
                q=route.request
                if q.method!='GET' or q.url!=r['url'] and (q.is_navigation_request() or
                    urlsplit(q.url).netloc!=urlsplit(r['url']).netloc):
                    route.abort()
                else: route.continue_()
            ctx.route('**/*',allow)
            page.goto(r['url'],wait_until='load',timeout=15000)
            el=page.locator(r['selector'])
            if el.count()!=1 or not el.is_visible(): return dict(aligned=False,error='target')
            js="""e=>{const b=e.getBoundingClientRect();return {box:[b.left,b.top,b.right,b.bottom],
            tag:e.localName,text:e.innerText.trim(),color:getComputedStyle(e).color,
            hit:e.contains(document.elementFromPoint(b.left+b.width/2,b.top+b.height/2))}}"""
            a=el.evaluate(js)
            raw=page.screenshot(animations='disabled')
            sha=store.save(f'{k}.png',raw)
            pix=fitz.Pixmap(raw)
            pixels=EvidenceLinker.crop(pix,a['box'])
            ref=fitz.Pixmap(el.screenshot(animations='disabled'))
            b=el.evaluate(js)
            # Verify the browser's own element bitmap against the viewport crop.
            x,y,right,bottom=map(round,a['box'])
            same=(ref.width,ref.height)==(right-x,bottom-y) and pixels==ref.samples
            score=FusedDetector.score(a['text'],a['tag'],pixels)
            return dict(aligned=a==b and a['hit'] and a['text']==r['expected_text'] and same and score==3,
                        evidence=a,stable=a==b,pixel_match=same,score=score,sha256=sha)
        finally: ctx.close()
def main(path):
    rows=json.load(open(path,encoding='utf8'))
    validate(rows)
    store=LocalStore('private-field')
    results=[]
    with sync_playwright() as p:
        browser=p.chromium.launch()
        for i,r in enumerate(rows):
            try: result=ChromiumCapture.check(browser,r,store,i)
            except Exception as ex: result=dict(aligned=False,error=type(ex).__name__)
            results.append(dict(page=r['url'],group=r['group'],**result))
            store.save('field.json',json.dumps(results,indent=2).encode())
        browser.close()
    print(sum(r['aligned'] for r in results),'of 20 pass. Gate:',gate(results))
if __name__=='__main__': main(sys.argv[1])
