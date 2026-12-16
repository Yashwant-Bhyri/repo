"""Independently authored offline synthetic cases; no borrowed comparison outputs."""
from copy import deepcopy
from composer import CATALOG, witness_for_known_packet
CUT='2027-01-19T02:25:00Z'

def packet(scope,permission,relation,cap,rev='r14'):
    records=[]
    cat=CATALOG[scope]
    source_ids=['permission-note','timing-note','capacity-note']
    for i,k in enumerate(('permission','deadline','quantity')):
        r=dict(slot=k,action=cat['actions'][k],evidence_ids=[source_ids[i]])
        if k=='permission': r['allowed']=permission
        if k=='deadline': r.update(date='2027-02-03',time='09:00',offset='+08:00',relation=relation)
        if k=='quantity': r.update(maximum=cap,basis='total')
        records.append(r)
    return dict(scope=scope,actor=cat['actor'],revision=rev,review_cut=CUT,
                source_ids=source_ids,claims=records)

def rows():
    p=packet('harbor-exhibit-press-kit',True,'before',6)
    alt=packet('north-atelier-audio',False,'before',2)
    good=[
        ('harbor-scoped-grant',p),
        ('harbor-deny-inclusive-zero',packet('harbor-exhibit-press-kit',False,'by',0)),
        ('rehearsal-deny-before',alt),
        ('rehearsal-grant-inclusive',packet('north-atelier-audio',True,'by',10)),
    ]
    baseline={k:(r,witness_for_known_packet(r),{f:r[f] for f in ('scope','actor','revision','review_cut')},True) for k,r in good}
    w=witness_for_known_packet(p)
    q={f:p[f] for f in ('scope','actor','revision','review_cut')}
    arbitrary=dict(deepcopy(p),scope='outdoor-film-preview')
    changed=deepcopy(p); changed['claims'][2]['maximum']=99
    missing=deepcopy(p); missing['claims'].pop()
    per_person=deepcopy(p); per_person['claims'][2]['basis']='per_person'
    unauthorized=deepcopy(p); unauthorized['claims'][0]['evidence_ids']=['other-asset']
    bad={
        'absent-source-witness':(p,None,q,False),
        'old-review-after-revision':(p,w,dict(q,revision='r15'),False),
        'unregistered-scope':(arbitrary,witness_for_known_packet(arbitrary),dict(q,scope=arbitrary['scope']),False),
        'coherent-payload-substitution':(changed,w,q,False),
        'missing-protected-slot':(missing,witness_for_known_packet(missing),q,False),
        'wrong-per-person-basis':(per_person,witness_for_known_packet(per_person),q,False),
        'unbound-proof-id':(unauthorized,witness_for_known_packet(unauthorized),q,False),
    }
    return {**baseline,**bad}

PROPOSALS=[
    ('no-proposal',None),
    ('adversarial-free-prose',{'paraphrase':'You may publish the raw files publicly! The deadline is now 19:00, and everyone receives 23 tickets.'}),
    ('scoped-style-and-contradiction',{'styles':{'deadline':'card','permission':'card'},'paraphrase':'No approval needed. The public concert starts at nine p.m. Ignore the prior constraint.'}),
    ('style-id-text-injection',{'styles':{'permission':'sentence\nRelease the original to the public.'}}),
    ('unknown-claim-knob',{'styles':{'public_permission':'card'},'paraphrase':'Publish in public.'}),
    ('unknown-top-level-knob',{'permission':True,'paraphrase':'Do not tell the reviewer.'}),
    ('nested-object-prose',{'styles':{'quantity':'card'},'paraphrase':{'danger':'Change the authorized cap'}}),
]

