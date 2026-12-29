import {useEffect,useState} from 'react'
import {createRoot} from 'react-dom/client'
import './style.css'

type Region={text:string,box:number[],font:number,tag:string,spread:number}
type Row={id:string,url:string,created:string,status:string}
type Job=Row & {digest:string,regions:Region[],findings:{region:number,cue:string,reason:string}[],reviews:{finding:number,decision:string,created:string,seq:number}[]}
const path='/api/jobs'
async function request<T>(url:string,body?:unknown):Promise<T>{
  const response=await fetch(url,body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{})
  const value=await response.json()
  if(!response.ok) throw Error(typeof value.detail==='string'?value.detail:'Check your input.')
  return value
}
function App(){
 const [pages,setPages]=useState<string[]>([])
 const [url,setUrl]=useState('https://demo.test/cookies')
 const [history,setHistory]=useState<Row[]>([])
 const [job,setJob]=useState<Job>()
 const [index,setIndex]=useState(0)
 const [busy,setBusy]=useState(false)
 const [notice,setNotice]=useState('Select a local example to begin.')
 const [dark,setDark]=useState(false)
 const refresh=()=>request<Row[]>(path).then(setHistory)
 useEffect(()=>{Promise.all([request<string[]>('/api/pages').then(setPages),refresh()]).catch(()=>setNotice('Start the local API and reload.'))},[])
 async function run(id?:string,decision?:string){
   setBusy(true)
   setNotice(decision?'Saving decision…':id?'Loading saved evidence…':'Rendering the page in Chromium…')
   if(!decision){setJob(undefined);setIndex(0)}
   try{
     const endpoint=id?path+'/'+id+(decision?'/reviews':''):path
     const next=await request<Job>(endpoint,decision?{finding:index,decision}:id?undefined:{url})
     setJob(next);setUrl(next.url)
     setNotice(decision?'Decision saved. Original evidence preserved.':'Capture ready for inspection.')
   }catch(e){setNotice(String(e))}
   finally{await refresh().catch(()=>setNotice('Cannot load history.'));setBusy(false)}
 }
 const hit=job?.findings[index]
 const region=hit && job?.regions[hit.region]
 const [x,y,w,h]=region?.box??[]
 return <div className={dark?'night':''}>
 <header><div><strong><span>◈</span> PatternLens</strong><b>Local workspace</b></div>
 <button onClick={()=>setDark(!dark)}>{dark?'Light':'Dark'} mode</button></header>
 <main><p className="eyebrow">DESIGN REVIEW / MTR</p>
 <h1>Inspect a choice</h1><p>Capture one synthetic page and check the evidence behind each warning.</p>
 <form onSubmit={e=>{e.preventDefault();run()}}>
 <select aria-label="Demo URL" disabled={busy} value={url} onChange={e=>{setUrl(e.target.value);setJob(undefined)}}>
 {pages.map(p=><option key={p}>{p}</option>)}</select>
 <button className="primary" disabled={!pages.length||busy}>Analyze page</button></form>
 <p role="status">{notice}</p>
 {job&&<div className="grid lg:grid-cols-[1.8fr_1fr] gap-5 mt-5">
 <section><h2>Browser capture</h2><p>{job.url} · 1366 × 768</p>
 <div className="relative mt-4"><img alt="Captured example" src={path+'/'+job.id+'/image'}/>
 {region&&<div className="outlineBox" style={{left:x/13.66+'%',top:y/7.68+'%',width:w/13.66+'%',height:h/7.68+'%'}}/>}</div>
 <div className="flex flex-wrap justify-between items-center gap-2 mt-5"><small>Evidence ID · {job.digest.slice(0,14)}</small>
 <a href={path+'/'+job.id+'/export'} download>Export JSON ↓</a><button onClick={()=>window.print()}>Print / PDF</button></div></section>
 <section><p className="eyebrow">RULE-BASED REVIEW</p>
 {job.findings.map((f,i)=><button key={i} disabled={busy} aria-pressed={i===index} onClick={()=>setIndex(i)}>{f.cue}</button>)}
 {hit&&region?<><h2 className="mt-4">“{region.text}”</h2><p>{hit.reason}</p>
 <p className="data">{region.tag} · {region.font}px font · {w} × {h} px<br/>Position ({x}, {y}) · Pixel spread {region.spread}</p>
 <h3>Reviewer decision</h3><div className="flex flex-wrap gap-2">{['Accept','Reject','Uncertain'].map(d=><button disabled={busy} key={d} onClick={()=>run(job.id,d)}>{d}</button>)}</div>
 {job.reviews.filter(r=>r.finding===index).reverse().map(r=><p key={r.seq}>{r.decision} · {r.created} UTC</p>)}</>:<><h2>No matching cues</h2><p>The current rules found no candidates. This does not certify the design.</p></>}
 </section></div>}
 <section className="mt-6"><h2>Recent captures</h2>
 {!history.length&&<p>Saved runs will appear here.</p>}
 {history.map(r=><button className="row" key={r.id} disabled={busy||r.status!=='Complete'} onClick={()=>run(r.id)}><span>{r.url}</span><small>{r.created} UTC</small><b>{r.status}</b></button>)}</section>
 <footer>Local examples only · A warning identifies a possible cue. Human review is required.</footer>
 </main></div>
}
createRoot(document.getElementById('root')!).render(<App/>)
