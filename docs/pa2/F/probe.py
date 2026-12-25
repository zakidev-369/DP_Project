"""Controlled alignment probe. No network or learned weights."""
from io import BytesIO
from pathlib import Path
import json, re, hashlib, statistics
from xml.etree import ElementTree as ET
import fitz

class EvidenceLinker:
    @staticmethod
    def crop(image, box):
        x,y,r,b=map(round,box)
        if not (0<=x<r<=image.width and 0<=y<b<=image.height):
            raise ValueError("outside viewport")
        return bytes(v for j in range(y,b) for v in image.samples_mv[(j*image.width+x)*3:(j*image.width+r)*3])

class FusedDetector:
    """Engineering smoke rule for controlled controls only."""
    @staticmethod
    def score(text, tag, pixels):
        words=bool(re.search(r'only|decline|continue|miss out',text,re.I))
        return int(words)+int(tag in ('p','button','a'))+int(statistics.pstdev(pixels)>18)

class LocalStore:
    def __init__(self,path):
        self.root=Path(path)
        self.root.mkdir(exist_ok=True,parents=True)
    def save(self,stem,data):
        (self.root/stem).write_bytes(data)
        return hashlib.sha256(data).hexdigest()

def fixture(group,case,output,offset=0):
    label=['No thanks, I prefer to miss out','Decline to opt out','Continue','Only two seats left'][case]
    filler='<p>Plan details and terms</p>'*group
    html=f'''<html><body><h2>Practice layout {group+1}</h2>{filler}
    <p id="neutral">View options</p>
    <p id="offer" style="background-color:#174765;color:white;padding:10px;margin-left:{group*41}px;font-size:{14+case*2}px">{label}</p>
    <p>Read the policy</p></body></html>'''
    xml=ET.fromstring(html)
    stream=BytesIO()
    writer=fitz.DocumentWriter(stream)
    area=fitz.Rect(0,0,1366,768)
    device=writer.begin_page(area)
    story=fitz.Story(html)
    more,_=story.place(area)
    if more: raise ValueError("overflow")
    boxes={}
    story.element_positions(lambda item: boxes.update({item.id:item.rect}) if item.id else None)
    story.draw(device)
    writer.end_page()
    writer.close()
    doc=fitz.open(stream=stream.getvalue(),filetype="pdf")
    page=doc[0]
    image=page.get_pixmap(alpha=False)
    stem=f'layout{group+1}-{case+1}'
    digest=output.save(stem+'.png',image.tobytes('png'))
    output.save(stem+'.html',html.encode())
    hits=[]
    for node in xml.findall('.//p[@id]'):
        x,y,r,b=boxes[node.attrib['id']]
        box=[x,y+offset,r,b+offset]
        pixels=EvidenceLinker.crop(image,box)
        if FusedDetector.score(node.text,node.tag,pixels)==3:
            hits.append((node.attrib['id'],box,node.text))
    # Independent text coordinates from the rendered PDF's display list.
    words=page.search_for(label)
    ok=len(hits)==len(words)==1 and hits[0][0]=='offer' and hits[0][2]==label
    if ok:
        rect=fitz.Rect(hits[0][1])
        ok=rect.contains((words[0].tl+words[0].br)*0.5)
    return dict(page=stem,sha256=digest,aligned=bool(ok),hits=hits,rendered_text_boxes=[list(w) for w in words])

def gate(rows):
    return len(rows)==20 and len({r['page'] for r in rows})==20 and sum(r['aligned'] for r in rows)>=18

def run():
    store=LocalStore('evidence')
    rows=[fixture(g,c,store) for g in range(5) for c in range(4)]
    store.save('results.json',json.dumps(rows,indent=2).encode())
    print('Offline HTML layout checks:',sum(r['aligned'] for r in rows),'/ 20. Controlled gate:',gate(rows))
    print('Chromium public page gate: pending')
if __name__=='__main__': run()
