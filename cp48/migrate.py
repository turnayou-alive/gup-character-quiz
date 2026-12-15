#!/usr/bin/env python3
"""CP48A candidate-only migration. Run from a checkout with Python 3.10+.
Outputs are written outside the repository by default. No HTML is edited.
"""
import argparse, copy, hashlib, json, pathlib, subprocess, tempfile
ROOT=pathlib.Path(__file__).resolve().parent.parent
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def dump(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True)+"\n",encoding="utf-8")
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def migrate(base, sources):
    db=base["db"]
    chars={c["id"]:c for c in db["characters"]}
    assert len(chars)==len(db["characters"])==65 and len(db["questions"])==32
    cells={}
    conflicts=[]; holds=[]; atomic=[]; intents=[]; evidence=[]; dispositions=[]
    for i,c in chars.items():
        for d,ts in c["fuzzy"].items():
            for t,v in ts.items():
                assert 0<=v<=1
                cells[i,d,t]=dict(characterId=i,dimension=d,tag=t,baselineValue=v,candidateValue=v,state="baseline",history=[])
    assert len(cells)==1312
    def patch(i,d,t,v,cp,path,record):
        if i not in chars or d not in ("p","v","a") or (v is not None and (isinstance(v,bool) or not isinstance(v,(int,float)) or not 0<=v<=1)):
            conflicts.append(dict(cp=cp,path=path,issue="invalid patch",record=record)); return
        key=(i,d,t)
        c=cells.setdefault(key,dict(characterId=i,dimension=d,tag=t,baselineValue=None,candidateValue=None,state="unknown",history=[]))
        old=c["candidateValue"]
        expected=record.get("previous",record.get("old",old))
        if expected!=old and v!=old and not (cp==22 and i==3 and d=="p" and t=="skill" and "覆蓋CP15" in record.get("reason","")):
            conflicts.append(dict(cp=cp,path=path,issue="old mismatch",expected=expected,actual=old,proposed=v))
            holds.append(dict(cp=cp,path=path,record=record)); return
        if v is None and not (record.get("operation","").startswith("withdraw") or cp in (24,31)):
            holds.append(dict(cp=cp,path=path,record=record,issue="null semantics not adjudicated")); return
        c["history"].append(dict(cp=cp,path=path,old=old,value=v,record=record))
        c.update(candidateValue=v,state="withdrawn" if v is None else "candidate")
    def details(obj,cp,path,i=None):
        if isinstance(obj,list):
            for j,r in enumerate(obj):
                if isinstance(r,dict): details(r,cp,f"{path}/{j}",i)
                elif isinstance(r,list) and len(r)==2: details({r[0]:r[1]},cp,f"{path}/{j}",i)
                else: holds.append(dict(cp=cp,path=f"{path}/{j}",record=r))
        elif isinstance(obj,dict):
            if ("tag" in obj or "t" in obj) and ("value" in obj or "e" in obj):
                obj=dict(obj,tag=obj.get("tag",obj.get("t")),value=obj.get("value"))
                ids=obj.get("ids"); cid=obj.get("id",i)
                if ids is not None and any(x not in chars for x in ids) or cid is not None and cid not in chars:
                    conflicts.append(dict(cp=cp,path=path,issue="orphan detail",record=obj)); return
                atomic.append(dict(detailId=f"{cp}:{path}:{cid}:{obj['tag']}",characterId=cid,crewIds=ids,scope=obj.get("scope","crew" if ids else "unspecified"),dimension=obj.get("dimension",obj.get("d")),tag=obj["tag"],value=obj["value"],scoring=False,sourceCP=cp,sourcePath=path,record=obj))
            elif i is not None:
                for t,v in obj.items():
                    if v is None or isinstance(v,(int,float)) and not isinstance(v,bool): details(dict(tag=t,value=v),cp,f"{path}/{t}",i)
                    else: holds.append(dict(cp=cp,path=f"{path}/{t}",record=v))
            else: holds.append(dict(cp=cp,path=path,record=obj))
    def adapt(obj,cp,path,i=None):
        if isinstance(obj,list):
            for j,r in enumerate(obj): adapt(r,cp,f"{path}/{j}",i)
        elif isinstance(obj,dict):
            i=obj.get("id",i)
            if "d" in obj and ("t" in obj or "tag" in obj) and "value" in obj:
                patch(i,obj["d"],obj.get("t",obj.get("tag")),obj["value"],cp,path,obj); return
            for d in ("p","v","a"):
                if isinstance(obj.get(d),dict):
                    for t,v in obj[d].items(): patch(i,d,t,v,cp,f"{path}/{d}/{t}",obj)
            for k in ("changes","overrides","candidateOverrides","candidateChanges"):
                if k in obj: adapt(obj[k],cp,f"{path}/{k}",i)
            for k in ("details","atomic_details","detailOverrides","crewEvidence","crewOverride","detailCandidates","proposedDetailed"):
                if k in obj: details(obj[k],cp,f"{path}/{k}",i)
            if "withdraw" in obj:
                for n,tag in enumerate(obj["withdraw"]):
                    details({"tag":tag.split(" ")[0],"value":None,"operation":"withdraw"},cp,f"{path}/withdraw/{n}",i)
    erwin_dims={"bookish":"v","loyal":"p","enthusiasm":"p","resilience":"a","showcase":"a","teamwork":"a","hobby":"p","individual":"p","skill":"p"}
    for cp,j in sources:
        before=sum(len(c["history"]) for c in cells.values())
        handled=set()
        def take(k,fn):
            if k in j: fn(j[k]); handled.add(k)
        if cp==11:
            for r in j["changes"]:
                c=cells.get((r["id"],"v","military"))
                if not c or c["candidateValue"]!=r["new"]: conflicts.append(dict(cp=cp,issue="military baseline mismatch",record=r))
            handled.add("changes")
        if cp==12:
            r=j["erwin"]
            for t,v in r["proposed"].items():
                if t in ("hobby","individual"): patch(13,"p",t,v,cp,"/erwin/proposed/"+t,r)
                else: details({t:v},cp,"/erwin/proposed",13)
            handled.add("erwin")
        if cp==29: take("saemonza",lambda r:details(r,cp,"/saemonza"))
        if cp==32: intents.append(dict(cp=cp,path="/assam/mappingCoverage",status="pending_mapping",record=j["assam"]["mappingCoverage"]))
        if cp in (33,36):
            for sid,r in j["retained"].items():
                if cp==36: adapt(dict(r,id=int(sid)),cp,"/retained/"+sid)
                else:
                    for t,v in r.items(): patch(int(sid),"a" if t=="showcase" else "p",t,v,cp,"/retained/"+sid+"/"+t,r)
        if cp==45:
            r=j["prior_user_calibration"]
            for i in r["bermuda_ids"]:
                patch(i,"v","mature",r["v_mature"],cp,"/prior_user_calibration/v_mature",r)
                for t in ("older_sister_appearance","specific_captain_doting","maternal_candidate","general_caretaking"):
                    details({"tag":t,"value":r[t],"status":"candidate"},cp,"/prior_user_calibration/"+str(i)+"/"+t,i)
                details({"tag":"cute_small_things_preference","value":r["cute_small_things_preference"]["candidate"],"status":"hypothesis_not_scoring"},cp,"/prior_user_calibration/"+str(i)+"/cute_small_things_preference",i)
            intents.append(dict(cp=cp,path="/prior_user_calibration",status="pending_mapping",record=r))
        if cp==13:
            r=j["character"]
            for t,v in r["proposedExisting"].items(): patch(13,erwin_dims[t],t,v,cp,"/character/proposedExisting/"+t,r)
            details(r["proposedDetailed"],cp,"/character/proposedDetailed",13); handled.add("character")
        if cp in (14,17):
            r=j["erwin"]; k="proposedOverrides" if cp==14 else "pendingCandidateOverrides"
            for t,v in r[k].items(): patch(13,erwin_dims[t],t,v,cp,"/erwin/"+k+"/"+t,r)
            if "detailCandidates" in r: details(r["detailCandidates"],cp,"/erwin/detailCandidates",13)
            handled.add("erwin")
        if cp!=11:
            for k in ("changes","overrides","characters","yuzuRecovery","nekonya","leopon","ogin","rosehip","assam"):
                if k=="ogin" and cp==30: continue
                take(k,lambda r,k=k:adapt(r,cp,"/"+k))
        for k in ("details","atomic_details","detailOverrides","crewEvidence","crewOverride"):
            take(k,lambda r,k=k:details(r,cp,"/"+k))
        if cp==37: take("members",lambda r:adapt(r,cp,"/members"))
        if cp==30:
            r=j["ogin"]; details({"tag":"giri","value":r["value"],"id":r["id"],"evidence":r["evidence"]},cp,"/ogin"); handled.add("ogin")
        if cp==34:
            for n,r in enumerate(j["members"]): details(dict(r,tag="overconfidence_comic_setback"),cp,f"/members/{n}")
            handled.add("members")
        for k in ("options","option","acceptedOptions","mappingRules","constraints","mapping_policy","clusters","maternalMapping","integration_required","recoveredCP35","trait"):
            take(k,lambda r,k=k:intents.append(dict(cp=cp,path="/"+k,status="pending_mapping",record=r)))
        for k in ("holds","review","rows","pending_evidence","prior_user_calibration","retained"):
            take(k,lambda r,k=k:holds.append(dict(cp=cp,path="/"+k,record=r)))
        # Preserve every original field, including nested fields not yet mapped.
        dispositions.append(dict(cp=cp,updates=sum(len(c["history"]) for c in cells.values())-before,handledTopLevel=sorted(handled),unmappedTopLevel=sorted(set(j)-handled),original=j))
    # Preserve historical records; current view uses last explicit record per subject and tag.
    latest={}
    for a in atomic:
        key=(a["characterId"],tuple(a["crewIds"] or []),a["tag"])
        prev=latest.get(key)
        a["state"]=a["record"].get("status","candidate")
        if a["value"] is None:
            a["state"]="withdrawn" if a["record"].get("operation")=="withdraw" or (a["sourceCP"]==37 and a["tag"]=="giri") else "superseded" if a["record"].get("status","").startswith("superseded") else "unknown"
        if a["sourceCP"]==37 and a["tag"]=="crew_daily_chemistry": a["scope"]="crew"
        if a["sourceCP"]==29 and a["tag"] in ("crew_hospitality_comedy","voluntary_risk_for_allies","repaying_debt_to_momo"): a["scope"]="crew"
        if a["tag"]=="bermuda_team_coordination": a["scope"]="crew"
        if prev:
            if "previous" in a["record"] and a["record"]["previous"]!=prev["value"]:
                conflicts.append(dict(cp=a["sourceCP"],path=a["sourcePath"],issue="detail previous mismatch",expected=a["record"]["previous"],actual=prev["value"]))
            prev["supersededBy"]=a["detailId"]
            a["supersedes"]=prev["detailId"]
        latest[key]=a
    for a in atomic:
        r=a["record"]
        if not a.get("supersededBy") and a["state"] not in ("withdrawn","superseded") and any(k in r for k in ("evidence","source","sources","why","e")):
            evidence.append(dict(characterId=a["characterId"],crewIds=a["crewIds"],dimension=None,intentId=None,detailRefs=[a["detailId"]],reasonText=None,status="pending_mapping",sourceCP=a["sourceCP"]))
    return dict(L1=base,L2=[dict(id=i,name=chars[i]["name"],traits=[c for k,c in sorted(cells.items()) if k[0]==i]) for i in sorted(chars)],L3=atomic,L4=intents,L5=evidence,conflicts=conflicts,holds=holds,dispositions=dispositions)
def main():
    p=argparse.ArgumentParser(); p.add_argument("--out",type=pathlib.Path,default=pathlib.Path(tempfile.gettempdir())/"gup-cp48"); args=p.parse_args()
    m=read(ROOT/"cp48/source-manifest.json"); b=read(ROOT/"cp48/baseline.json")
    def get(path,sha):
        raw=(ROOT/path).read_bytes()
        assert blob(raw)==sha,(path,"blob mismatch")
        return raw
    raw=get(m["baseline"]["path"],m["baseline"]["blob"]).decode()
    assert json.loads(raw.split("const DB=",1)[1].split(";\nconst D=",1)[0])==b["db"]
    src=[(r["cp"],json.loads(get(r["path"],r["blob"]))) for r in m["sources"]]
    assert len(src)==33
    get(m["handoff"]["path"],m["handoff"]["blob"])
    result=migrate(b,src); assert result==migrate(b,src)
    assert len(result["L2"])==65 and all(not a["scoring"] for a in result["L3"])
    args.out.mkdir(parents=True,exist_ok=True); dump(args.out/"candidate.json",result)
    dump(args.out/"report.json",dict(status="partial_adapter_requires_review",characters=len(result["L2"]),memberships=sum(len(c["traits"]) for c in result["L2"]),conflicts=len(result["conflicts"]),holds=len(result["holds"]),details=len(result["L3"]),sources=len(src),deterministic=True))
if __name__=="__main__": main()
