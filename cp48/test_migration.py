import argparse, csv, json, pathlib

parser = argparse.ArgumentParser()
parser.add_argument("--out", type=pathlib.Path, default=pathlib.Path(__file__).parent)
P = parser.parse_args().out
j=json.loads((P/'candidate.json').read_text(encoding='utf-8')); b=j['L1']['db']; c={(r['id'],t['dimension'],t['tag']):t for r in j['L2'] for t in r['traits']}; a={(r['characterId'],r['tag']):r for r in j['L3'] if not r.get('supersededBy') and r['characterId'] is not None}; ids={r['id'] for r in b['characters']}; tests=[]
def check(name, condition):
    tests.append({'name':name,'pass':bool(condition)})
def cv(i,d,t,v): return (i,d,t) in c and c[i,d,t]['candidateValue']==v
def av(i,t,v): return (i,t) in a and a[i,t]['value']==v
check('65 unique roster IDs',len(ids)==65 and len(j['L2'])==65 and {r['id'] for r in j['L2']}==ids)
check('baseline memberships preserved',sum(len(ts) for r in b['characters'] for ts in r['fuzzy'].values())==1312 and all(c[r['id'],d,t]['baselineValue']==v for r in b['characters'] for d,ts in r['fuzzy'].items() for t,v in ts.items()))
check('32 baseline questions',len(b['questions'])==32)
check('unique matrix keys',len(c)==sum(len(r['traits']) for r in j['L2']))
check('L2 legal values',all(t['candidateValue'] is None or 0<=t['candidateValue']<=1 for t in c.values()))
check('L3 legal values',all(r['value'] is None or 0<=r['value']<=1 for r in j['L3']))
check('L3 no independent scoring',all(r['scoring'] is False for r in j['L3']))
check('L3 valid subject IDs',all((r['characterId'] in ids or r['characterId'] is None and r['crewIds']) and all(i in ids for i in (r['crewIds'] or [])) for r in j['L3']))
check('unique detail IDs',len({r['detailId'] for r in j['L3']})==len(j['L3']))
check('33 sources',len(j['dispositions'])==33)
check('CP17 Erwin',all(cv(13,d,t,v) for d,t,v in [('p','loyal',.3),('p','enthusiasm',.25),('a','resilience',.15),('v','bookish',.05),('p','hobby',1),('p','individual',1),('p','skill',.9),('a','showcase',.9),('a','teamwork',.85)]))
check('CP24 Yuzu/Yukari/Miho',cv(6,'p','talent',None) and cv(6,'a','showcase',None) and cv(3,'p','skill',.65) and cv(3,'a','showcase',.65) and av(3,'tank_knowledge',1) and cv(0,'a','sacrifice',.25))
check('CP42 Chihatan',cv(49,'a','showcase',.75) and cv(49,'a','growth',1) and cv(50,'a','showcase',.7) and cv(48,'p','energy',.65) and cv(48,'p','enthusiasm',.7) and av(48,'polite_manner',1) and av(51,'polite_manner',.65) and av(51,'modern_period_beauty',.95) and av(51,'classical_beauty',None))
check('CP38 maternal/caretaking',all(cv(i,'p','maternal_personality',.95) and cv(i,'a','caretaking',.4) for i in [44,45]))
check('CP37 GIRI withdrawal',all(av(i,'giri',None) and a[i,'giri']['state']=='withdrawn' for i in [40,41,42]) and av(32,'giri',1))
check('CP40 Maho/Koume',cv(46,'a','reveal',.35) and av(63,'expressing_gratitude',.95))
check('CP45 Bermuda',all(cv(i,'v','mature',.95) and av(i,'older_sister_appearance',.95) and av(i,'specific_captain_doting',.95) and av(i,'maternal_candidate',.6) and av(i,'general_caretaking',None) and a[i,'cute_small_things_preference']['state']=='hypothesis_not_scoring' for i in [57,58,59]))
check('CP46 Mary/Ando/Oshida',cv(60,'a','reveal',.65) and all(av(60,t,.95) for t in ['physical_ability','body_control_balance','graceful_movement']) and all(cv(i,'a','chemistry',None) and c[i,'a','chemistry']['state']=='withdrawn' and av(i,'bickering_chemistry',1) for i in [61,62]))
check('CP20/33/43 personal highlights',cv(29,'a','showcase',1) and cv(38,'a','showcase',1) and av(53,'multiple_professional_roles',.95) and av(54,'driving',1))
check('all candidate changes traceable',all(t['history'] for t in c.values() if t['state'] in ('candidate','withdrawn')))
check('L5 references valid',all(set(r['detailRefs'])<={d['detailId'] for d in j['L3']} for r in j['L5']))
check('no detected unresolved numeric conflict',not j['conflicts'])
report=json.loads((P/'report.json').read_text(encoding='utf-8'));report.update(tests=tests,passed=sum(t['pass'] for t in tests),failed=sum(not t['pass'] for t in tests),currentDetails=sum(not r.get('supersededBy') for r in j['L3']),intents=len(j['L4']),evidence=len(j['L5']),changedCells=sum(t['baselineValue']!=t['candidateValue'] for t in c.values()),withdrawnCells=sum(t['state']=='withdrawn' for t in c.values()),limitations=['L4 and L5 remain pending mapping, not ready for live use','Scope and source claims not independently reverified; unspecified scope remains unresolved','Remaining unmapped fields preserved in dispositions; not a complete semantic audit','CP49 horizontal calibration not performed'])
(P/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
with (P/'matrix.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f, lineterminator='\n');w.writerow(['id','name','dimension','tag','baseline','candidate','state','source_cp']);
    for r in j['L2']:
        for t in sorted(r['traits'],key=lambda t:(t['dimension'],t['candidateValue'] is None,-(t['candidateValue'] or 0),t['tag'])): w.writerow([r['id'],r['name'],t['dimension'],t['tag'],t['baselineValue'],t['candidateValue'],t['state'],','.join(str(h['cp']) for h in t['history'])])
print(json.dumps(report,ensure_ascii=False,indent=2))
if report['failed']:
    raise SystemExit(1)
