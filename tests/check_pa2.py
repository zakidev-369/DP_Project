"""Check proposed PA2 links, capacity, risk arithmetic and recorded fixtures offline."""
from pathlib import Path
import json,hashlib,struct
root=Path(__file__).resolve().parents[1]
p=root/'docs/pa2'
def rows(file):
    return [[x.strip() for x in line.strip('|').split('|')] for line in (p/file).read_text(encoding='utf8').splitlines() if line.startswith('|')][2:]
srs=rows('A-SRS.md')[:20]
backlog=rows('B-backlog.md')
trace=rows('H-trace.md')
expected={f'FR-{i}' for i in range(1,16)}|{f'NFR-{i}' for i in range(1,6)}
assert len(srs)==len(backlog)==len(trace)==20
assert expected=={x[0] for x in srs}=={x[1] for x in backlog}=={x[0] for x in trace}
assert len({x[0] for x in backlog})==len({x[3] for x in trace})==20
for req,item,component,test,criterion in trace:
    spec=next(x for x in srs if x[0]==req)
    task=next(x for x in backlog if x[1]==req)
    assert component and task[0]==item and task[3]==spec[2] and test in spec and criterion in spec,req
assert sum(int(x[4]) for x in backlog if x[3]=='Must')==60
plan=rows('G-plan.md')
assert len(plan)==8
for week,dates,goal,items,hours,support,extra,team,total in plan:
    tasks=[x for x in backlog if 'W'+x[6]==week]
    assert all(t[0] in items for t in tasks)
    assert sum(int(t[4]) for t in tasks)==int(hours)
    allocations=[int(a) for a in team.split('/')]
    for owner,limit in zip(['Zaki','Akbar'],allocations):
        assert sum(int(x[4]) for x in tasks if x[5]==owner)<=limit<=10
    assert int(hours)+int(extra)==sum(allocations)==int(total.split('/')[0])<=20
risks=rows('C-risks.md')
assert len(risks)==8
costs=[int(r[3].strip('%'))*int(r[4].split()[0])*20 for r in risks]
assert sum(costs)==81000 and all(int(r[6].split('=')[-1].replace(',',''))==c for r,c in zip(risks,costs))
ev=p/'F/evidence'
data=json.loads((ev/'results.json').read_text())
assert len(data)==len({x['page'] for x in data})==20
for x in data:
    raw=(ev/(x['page']+'.png')).read_bytes()
    assert struct.unpack('>II',raw[16:24])==(1366,768)
    assert x['aligned'] and x['sha256']==hashlib.sha256(raw).hexdigest()
print('Verified 20 requirement links, 8 sprints, 8 risk costs and 20 synthetic fixture digests.')
