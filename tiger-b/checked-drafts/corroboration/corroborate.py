"""Private no-send current-review router over separately attested synthetic sources."""
import hashlib
import json
import re
from copy import deepcopy
from temporal import stamp, normalized, retained, resolve

Q={'scope','actor','action','revision','review_at'}
POL={'kind','asset','audience','unit'}
MAN={'review','policy','sources','clarification'}
SOURCE={'source_id','independence_domain','origin_event','dependencies','snapshot_pin'}
CLAR={'principal','revision','prior_ask','alternatives','consequential'}
ACTS={'send': 'Send', 'share': 'Share', 'repost': 'Repost', 'record': 'Record',
      'submit': 'Submit', 'visit':'Arrive','distribute':'Distribute','print':'Print','publish':'Publish'}
TOKEN=re.compile(r'[A-Za-z0-9][A-Za-z0-9._:/-]{0,95}')
LABEL=re.compile(r'[A-Za-z0-9][A-Za-z0-9 ._:/-]{0,95}')
HASH=re.compile(r'[0-9a-f]{64}')

def match(pat,x):
    return type(x) is str and bool(pat.fullmatch(x))

def manifest_pin(x):
    """Fingerprint an independently retained trusted registry; do not self-pin."""
    return hashlib.sha256(json.dumps(x,ensure_ascii=False,allow_nan=False,
                                     sort_keys=True,separators=(',',':')).encode()).hexdigest()

def out(route,reason, *, fact=None, preview=None, source_ids=None, proposed_question=None):
    return dict(route=route, reason=reason, fact=fact, preview=preview, source_ids=source_ids or [],
                question_proposal=proposed_question, can_send=False, can_issue_question=False)

def claim_tuple(c,p):
    """Exact typed equality after datetime normalization, never free-text equivalence."""
    if type(c) is not dict or c.get('kind')!=p['kind']:
        return None
    kind=c['kind']
    if kind=='permission':
        if set(c)=={'kind','allow','asset','audience'} and type(c['allow']) is bool and c['asset']==p['asset'] and c['audience']==p['audience']:
            return kind,c['allow'],c['asset'],c['audience']
    if kind=='asset':
        if set(c)=={'kind','asset','audience'} and c['asset']==p['asset'] and c['audience']==p['audience']:
            return kind,c['asset'],c['audience']
    if kind=='cap':
        if set(c)=={'kind','max','unit'} and type(c['max']) is int and 0<=c['max']<=100000 and c['unit']==p['unit']:
            return kind,c['max'],c['unit']
    if kind=='deadline':
        if set(c)=={'kind','date','time','offset','relation'} and c['relation'] in ('before','by'):
            return kind,normalized(stamp(c['date']+'T'+c['time']+':00'+c['offset'])),c['relation']
    return None

def exact_line(t,p,q):
    kind,*parts=t
    action=ACTS[q['action']]
    if kind=='permission':
        allow,asset,audience=parts
        phrasing={'send':('Sending','to'),'share':('Sharing','with'),'repost':('Reposting','for'),
                  'record':('Recording','for'),'print':('Printing','for'),'publish':('Publishing','for')}
        verb,link=phrasing[q['action']]
        modal='permitted' if allow else 'prohibited'
        return f'{verb} the {asset} {link} the {audience} is {modal}.'
    if kind=='asset':
        asset,audience=parts
        return f'{action} only the {asset} for the {audience}.'
    if kind=='cap':
        limit,unit=parts
        return f'{action} no more than {limit} {unit} in total for the {p["audience"]}.'
    if kind=='deadline':
        instant,relation=parts
        at=instant.replace('T',' ').replace(':00.000000Z',' UTC')
        return f'{action} the {p["asset"]} {relation} {at}; exactly then is {"on time" if relation=="by" else "too late"}.'
    raise ValueError('unsupported scoped claim')

def _policy(p,q):
    if type(p) is not dict or set(p)!=POL or not all(match(LABEL,p[k]) for k in ('asset','audience')):
        return False
    if p['kind']=='cap':
        return q['action']=='distribute' and match(LABEL,p['unit'])
    if p['unit'] is not None: return False
    if p['kind']=='deadline': return q['action']=='submit'
    if p['kind'] not in ('permission','asset'): return False
    return q['action'] in ('send','share','repost','record','print','publish')

def _ask(trust,q,reason,observed):
    p=trust['policy']; c=trust['clarification']
    # Unauthenticated, stale, privacy-sensitive or structurally corrupted evidence never asks.
    if reason not in ('verified_sources_disagree','verified_source_pending','verified_source_conflict'):
        return out('hold',reason)
    if type(c) is not dict or set(c)!=CLAR or c['principal']!=q['actor'] or c['revision']!=q['revision'] \
            or c['prior_ask'] is not False or c['consequential'] is not True:
        return out('hold',reason)
    if type(c['alternatives']) is not list or len(c['alternatives'])!=2:
        return out('hold',reason)
    a,b=(claim_tuple(x,p) for x in c['alternatives'])
    # For this restricted claim ontology, a distinct canonical value means a materially
    # different action or boundary. Two equivalent wordings are one choice.
    if a is None or b is None or a==b or not set(observed)<={a,b}:
        return out('hold',reason)
    aa,bb=sorted((a,b))
    key=manifest_pin({k:q[k] for k in ('scope','actor','action','revision')})
    question=dict(principal=q['actor'],scope=q['scope'],revision=q['revision'],
                  prompt_key=key,copy_allowed=False,choices=[exact_line(t,p,q) for t in (aa,bb)],
                  allow_no_answer=True)
    return out('ask_private_proposal',reason,proposed_question=question)

def route(q, snapshots, manifest, *, expected_manifest):
    try:
        return _route(q,snapshots,manifest,expected_manifest)
    except (TypeError,KeyError,AttributeError,ValueError,UnicodeError,OverflowError,RecursionError):
        return out('hold','malformed_review_input')

def _route(q, ss, m, pin):
    if type(q) is not dict or set(q)!=Q or not all(match(TOKEN,q[k]) for k in Q-{'review_at'}) \
            or q['action'] not in ACTS:
        return out('hold','invalid_review_target')
    tick=stamp(q['review_at'])
    if not match(HASH,pin) or type(m) is not dict or set(m)!=MAN or manifest_pin(m)!=pin:
        return out('hold','independent_manifest_unavailable_or_mismatched')
    mq=m['review']
    if type(mq) is not dict or set(mq)!=Q or not all(mq[k]==q[k] for k in Q-{'review_at'}) \
            or tick!=stamp(mq['review_at']):
        return out('hold','wrong_target_or_review_cut')
    if not _policy(m['policy'],q):
        return out('hold','unsupported_typed_rendering')
    if type(ss) is not dict or type(m['sources']) is not list or len(m['sources'])!=2:
        return out('hold','two_source_contract_missing')
    srcs=m['sources']
    for src in srcs:
        if type(src) is not dict or set(src)!=SOURCE or not all(match(TOKEN,src[k]) for k in
                ('source_id','independence_domain','origin_event')) or not match(HASH,src['snapshot_pin']):
            return out('hold','invalid_attested_source')
        p=src['dependencies']
        if type(p) is not list or not 1<=len(p)<=64 or not all(match(TOKEN,x) for x in p) or len(p)!=len(set(p)):
            return out('hold','missing_source_dependency_attestation')
    a,b=srcs
    if any(a[k]==b[k] for k in ('source_id','independence_domain','origin_event','snapshot_pin')) or \
            (set(a['dependencies'])|{a['origin_event'],a['source_id']})& \
            (set(b['dependencies'])|{b['origin_event'],b['source_id']}):
        return out('hold','shared_or_nonindependent_provenance')
    if set(ss)!={a['source_id'],b['source_id']}:
        return out('hold','missing_or_unregistered_capture')
    good=[]
    statuses=[]
    for src in srcs:
        s=ss[src['source_id']]
        if s is None:
            return out('hold','missing_or_unregistered_capture')
        if stamp(s['captured_through_known_at'])!=tick:
            return out('hold','capture_not_current_at_review')
        view=dict(scope=q['scope'],actor=q['actor'],action=q['action'],as_of=q['review_at'],known_at=q['review_at'])
        r=resolve(s,view,expected_digest=src['snapshot_pin'])
        if r['state']=='unavailable':
            return out('hold','unavailable_or_invalid_snapshot')
        if r['state'] in ('pending','conflict'):
            statuses.append(r['state'])
            continue
        t=claim_tuple(r['claim'],m['policy'])
        if t is None:
            return out('hold','claim_outside_exact_review_policy')
        good.append(t)
    if statuses:
        issue='verified_source_conflict' if 'conflict' in statuses else 'verified_source_pending'
        return _ask(m,q,issue,good)
    if len(good)!=2 or good[0]!=good[1]:
        return _ask(m,q,'verified_sources_disagree',good)
    common=good[0]
    return out('private_fact_preview','scoped_typed_claim_corroborated',fact=list(common),
               preview=exact_line(common,m['policy'],q),source_ids=sorted(s['source_id'] for s in srcs))

