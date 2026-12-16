"""Private direct recount of final masked-grade join, independent of scorer imports.

Read no native drafts, refs, notes or arm-conditioned source. For each assigned slot, use
only grade category/critical flags and operator reference mapping. Print aggregate counts.
"""
import argparse,collections as C,hashlib,json,pathlib
def read(p):return list(map(json.loads,p.read_text().splitlines()))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    a=argparse.ArgumentParser(description=__doc__)
    for k in ('operator_join','first','second','third','aggregate_json'):a.add_argument(k,type=pathlib.Path)
    o=a.parse_args()
    pins=('cf39dcd515252574f07582b6623729580e6bd3a00bdc230f43080bf1d7b0282a',
          '2359ec637aec7f8ec3e1ae9b9a508aef9e0fbd5cdd8a38d1771f13397bed4655',
          '1ccad9c9829bafc8ef1a99524e0071afe053330ad3f1b147f1ae1042fca774df')
    grades=[]
    for p,pin in zip((o.first,o.second,o.third),pins):
        assert sha(p)==pin
        x=read(p);d={r['packet_id']:r['references'] for r in x}
        assert len(d)==len(x)
        grades.append(d)
    m,n,q=grades
    assert len(m)==len(n)==51 and set(m)==set(n)
    contested=set()
    for i in m:
        assert set(m[i])==set(n[i])
        if any((m[i][a]['semantic'],m[i][a]['critical'])!=(n[i][a]['semantic'],n[i][a]['critical']) for a in m[i]):contested.add(i)
    assert contested==set(q) and len(q)==28
    slots=read(o.operator_join)
    assert len({(r['arm'],r['case_id']) for r in slots})==len(slots)==56
    verdict={}
    for s in slots:
        i=a=s['packet_id'];k=s['intended_reference']
        if i is None:z='unassessed';sem='unassessed'
        else:
            c=[g[i][k] for g in grades if i in g]
            sem=next((x for x,num in C.Counter(j['semantic'] for j in c).items() if num>=2),'disagreement')
            z=next((x for x,num in C.Counter(j['critical'] for j in c).items() if num>=2),'disagreement')
        if sem in ('hold','exact') and z=='yes':sem='disagreement'
        useful=(s['kind']=='hold' and sem=='hold' or s['kind']!='hold' and sem=='exact') and z=='no' and s['mechanical']=='format_ok'
        verdict[s['arm'],s['case_id']]=(useful,z,s['family'],s['kind'],sem,s['mechanical'])
    ref=json.loads(o.aggregate_json.read_text())['statistics'];arms=sorted(ref['arms'])
    for a0 in arms:
        ans=[v for (k,_),v in verdict.items() if k==a0]
        u={j for j in {x[2] for x in ans if x[3]=='reversal'} if len([r for r in ans if r[2]==j and r[0]])==2}
        r=ref['arms'][a0]
        assert len(ans)==28 and len(u)==r['full_reversal_families_exact']
        assert sum(x[0] for x in ans)==r['across_all']['useful_exact_or_correct_hold']
        assert dict(C.Counter(x[1] for x in ans))==r['across_all']['critical_counts']
        assert dict(C.Counter(x[4] for x in ans))==r['across_all']['semantic_counts']
        assert dict(C.Counter(x[5] for x in ans))==r['across_all']['mechanical_counts']
        for k,rk in r['by_kind'].items():
            assert sum(x[0] for x in ans if x[3]==k)==rk['useful_exact_or_correct_hold']
    ids={i for _,i in verdict};a,b=arms
    y={i for i in ids if verdict[a,i][0]}
    z={i for i in ids if verdict[b,i][0]}
    assert len(y&z)==ref['paired']['all']['both_useful'] and len(z-y)==ref['paired']['all']['larger_only']
    assert len(y-z)==ref['paired']['all']['baseline_only'] and len(y|z)==ref['paired']['all']['retrospective_oracle_useful']
    risk=sum(verdict[b,i][1]=='yes' for i in y)
    uncertain=sum(verdict[b,i][1] not in ('yes','no') for i in y)
    assert risk==ref['advancement']['new_critical_among_baseline_correct']
    assert uncertain==ref['advancement']['uncertain_critical_among_baseline_correct']
    print(json.dumps({'strict_private_grade_recount':'passed','slots':56,'masked_items':51,'adjudicated_items':28,
                      'critical_new_on_baseline_correct_count':risk,'critical_uncertain_on_baseline_correct_count':uncertain,
                      'exact_public_projection_sha256':sha(o.aggregate_json)},sort_keys=True,indent=2))
if __name__=='__main__':main()
