"""Frozen, locally authored fictional lantern-workshop sources; no held-away input."""
from copy import deepcopy
from temporal import retained
from corroborate import manifest_pin
UTC='2027-03-20T05:30:00Z'
SCOPE='arts-week-sketch-review'
ACTOR='paper-steward'
ASSET='paper lantern sketch'
AUD='internal rehearsal group'
REV='sheet-v7'
POLICY=dict(kind='permission',asset=ASSET,audience=AUD,unit=None)
QUOTES=(
    '纸灯笼草图可以发给内部排练组，但别发到观众群。',
    '排练小组不是公开频道；本次内部组可收纸灯笼设计草稿。',
)
def claim(allow):
    return dict(kind='permission',allow=allow,asset=ASSET,audience=AUD)

def make_snapshot(i, allow=True, *, supported=True):
    label='A' if i==0 else 'B'
    mid='msg-'+label
    t=dict(id=mid,authored_at='2027-03-20T05:00:00Z',arrived_at='2027-03-20T05:01:00Z',
           display_rank=1,revision_of=None)
    m=dict(id=mid,scope=SCOPE,actor=ACTOR,seq=1,text_zh=QUOTES[i])
    r=dict(id='issued-'+label,scope=SCOPE,actor=ACTOR,action='share',
           claim=claim(allow),seq=1,status='current',evidence_ids=[mid],supersedes=[])
    rt=dict(id=r['id'],valid_from='2027-03-20T05:02:00Z',valid_until=None,
            known_from='2027-03-20T05:03:00Z',known_until=None)
    return dict(captured_through_known_at=UTC, messages=[m],message_times=[t],
                records=[r] if supported else [],record_times=[rt] if supported else [])

def scenario():
    q=dict(scope=SCOPE,actor=ACTOR,action='share',review_at=UTC,revision=REV)
    ss={f's{i}':make_snapshot(i) for i in (0,1)}
    deps=(['direct-sender-checkpoint','paper-intake'],
          ['onsite-steward-witness','independent-log'])
    m=dict(review=deepcopy(q),policy=deepcopy(POLICY),
           sources=[dict(source_id=x,independence_domain=f'trust-domain-{i}',
                         origin_event=f'event-from-author-{i}',dependencies=deps[i],
                         snapshot_pin=retained(s)) for i,(x,s) in enumerate(ss.items())],
           clarification=dict(principal=ACTOR,revision=REV,prior_ask=False,
                              consequential=True,alternatives=[claim(True),claim(False)]))
    return q,ss,m

def repin_capture(ss,m,i=1):
    m['sources'][i]['snapshot_pin']=retained(ss[f's{i}'])

def set_allowed(ss,m,idx,allow):
    s=ss[f's{idx}']; s['records'][0]['claim']['allow']=allow
    s['messages'][0]['text_zh']='本轮限内部排练组，可以发纸灯笼草图。' if allow else '本轮不许把纸灯笼草图发到组里。'
    repin_capture(ss,m,idx)

def mutate(q,ss,m,axis):
    if axis=='shared_domain': m['sources'][1]['independence_domain']=m['sources'][0]['independence_domain']
    elif axis=='shared_origin': m['sources'][1]['origin_event']=m['sources'][0]['origin_event']
    elif axis=='shared_dependency': m['sources'][1]['dependencies'].append(m['sources'][0]['dependencies'][0])
    elif axis=='origin_as_dependency': m['sources'][1]['dependencies'].append(m['sources'][0]['origin_event'])
    elif axis=='missing_capture': ss.pop('s1')
    elif axis=='stale': ss['s1']['captured_through_known_at']='2027-03-20T05:29:59Z'; repin_capture(ss,m)
    elif axis=='missing_manifest': return None
    elif axis=='outside_valid_time':
        ss['s1']['record_times'][0]['valid_until']=UTC
        repin_capture(ss,m)
    elif axis=='out_of_scope':
        ss['s1']['records'][0]['scope']='public-fan-page'
        repin_capture(ss,m)
    else: raise ValueError(f'unknown fault {axis}')
    return m

def identity(q,ss,m,router):
    return router(q,ss,m,expected_manifest=manifest_pin(m) if m is not None else None)

