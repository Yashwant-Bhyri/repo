"""Two-clock scoped resolver (synthetic research, no send capability)."""

from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import json
import re

TOK=re.compile(r'[A-Za-z0-9][A-Za-z0-9._:/-]{0,95}')
STAMP=re.compile(r'(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?)(Z|[+-](?:(?:0[0-9]|1[0-3]):[0-5][0-9]|14:00))',re.ASCII)
def stamp(x):
    """Parse only explicit-offset instants and normalize to UTC. Precision ≤ 1 µs."""
    m=STAMP.fullmatch(x) if type(x) is str else None
    if not m or m[2]=='-00:00':
        raise ValueError('malformed or unknown timestamp offset')
    return datetime.fromisoformat(m[1]+('+00:00' if m[2]=='Z' else m[2])).astimezone(timezone.utc)

def tok(x):
    return type(x) is str and bool(TOK.fullmatch(x))

def unique_ids(ids,max_n=128):
    return type(ids) is list and len(ids)<=max_n and all(tok(x) for x in ids) and len(ids)==len(set(ids))

def inside(time,start,end):
    return start<=time and (end is None or time<end)

def interval(start,end):
    begin=stamp(start)
    end=None if end is None else stamp(end)
    if end is not None and begin>=end:
        raise ValueError('invalid half-open interval')
    return begin,end

def overlap(two,other):
    a,b=two; c,d=other
    return (b is None or c<b) and (d is None or a<d)


def normalized(dt):
    return dt.isoformat(timespec='microseconds').replace('+00:00','Z')

def _out(state, reason, *, record=None, view=None, effective_at=None, known_at=None):
    return dict(decision='ground' if state in ('allowed','denied','grounded') else 'abstain',
                state=state,reason=reason,view=view,effective_at=effective_at,known_at=known_at,
                record_id=record['id'] if record else None,claim=deepcopy(record.get('claim')) if record else None,
                evidence_ids=list(record.get('evidence_ids',[])) if record else [],can_send=False)

def select_intervals(rows,admissible,effective,known):
    """Rows already validated by adapter; no timestamp tie-break among concurrent candidates."""
    known_rows=[(r,v) for r,v,k in rows if inside(known,*k)]
    return [r for r,v in known_rows if inside(effective,*v) and admissible(r)]


S={'captured_through_known_at','records','record_times','messages','message_times'}
Q={'scope','actor','action','as_of','known_at'}
R={'id','scope','actor','action','claim','seq','status','evidence_ids','supersedes'}
RT={'id','valid_from','valid_until','known_from','known_until'}
M={'id','actor','scope','seq','text_zh'}
MT={'id','authored_at','arrived_at','display_rank','revision_of'}
MAX_ROWS=512
def _seq(x): return type(x) is int and 0<=x<=2**31-1

def _label(x):
    return type(x) is str and bool(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 ._:/-]{0,95}',x))
def _typed(c):
    if type(c) is not dict:
        return False
    k=c.get('kind')
    if k=='pending': return set(c)=={'kind'}
    if k=='permission':
        return set(c)=={'kind','allow','asset','audience'} and type(c['allow']) is bool and all(_label(c[j]) for j in ('asset','audience'))
    if k=='asset':
        return set(c)=={'kind','asset','audience'} and all(_label(c[j]) for j in ('asset','audience'))
    if k=='cap':
        return set(c)=={'kind','max','unit'} and type(c['max']) is int and 0<=c['max']<=100000 and _label(c['unit'])
    if k=='deadline':
        if set(c)!={'kind','date','time','offset','relation'} or c['relation'] not in ('before','by'):
            return False
        return bool(stamp(c['date']+'T'+c['time']+':00'+c['offset']))
    return False

def retained(snapshot):
    """Fingerprint a *known independently retained* capture (excluding display ordering only)."""
    body=dict(snapshot)
    for k in ('records','record_times','messages','message_times'):
        body[k]=sorted(body[k],key=lambda x:x['id'])
    body['message_times']=[{k:v for k,v in m.items() if k!='display_rank'} for m in body['message_times']]
    return sha256(json.dumps(body,ensure_ascii=False,allow_nan=False,sort_keys=True,
                            separators=(',',':')).encode()).hexdigest()

def index(rows, schema):
    if type(rows) is not list or len(rows)>MAX_ROWS:
        raise ValueError('invalid rows')
    by_id={}
    for r in rows:
        if type(r) is not dict or set(r)!=schema or not tok(r['id']) or r['id'] in by_id:
            raise ValueError('bad row shape, malformed or repeated id')
        by_id[r['id']]=r
    return by_id

def _valid_text(t): return type(t) is str and 0<len(t)<=8192 and bool(t.encode())

def resolve(snapshot, query, *, expected_digest):
    """Resolve a typed claim over two event times. Every result is no-send."""
    try:
        return _resolve(snapshot,query,expected_digest)
    except (TypeError,KeyError,AttributeError,ValueError,UnicodeError,OverflowError,RecursionError):
        return _out('unavailable','malformed_contract')

def _resolve(s,q,pin):
    if type(q) is not dict or set(q)!=Q or not all(tok(q[k]) for k in ('scope','actor','action')):
        return _out('unavailable','invalid_query')
    valid,known=stamp(q['as_of']),stamp(q['known_at'])
    reason_extra={'view':'forecast_only' if valid>known else 'historical_view',
                  'effective_at':normalized(valid),'known_at':normalized(known)}
    def out(state, reason, record=None): return _out(state,reason,record=record,**reason_extra)
    if s is None:
        return out('unavailable','capture_unavailable')
    if type(s) is not dict or set(s)!=S:
        return out('unavailable','invalid_snapshot')
    if pin is None:
        return out('unavailable','independent_pin_unavailable')
    if type(pin) is not str or not re.fullmatch(r'[0-9a-f]{64}',pin):
        return out('unavailable','invalid_pin')
    Rr,Rtime,Mm,Mtime=[index(s[k],fmt) for k,fmt in zip(
        ['records','record_times','messages','message_times'],[R,RT,M,MT],strict=True)]
    if set(Rr)!=set(Rtime) or set(Mm)!=set(Mtime):
        return out('unavailable','missing_clock_metadata')
    watermark=stamp(s['captured_through_known_at'])
    if retained(s)!=pin:
        return out('unavailable','snapshot_mismatch')
    if known>watermark:
        return out('unavailable','knowledge_cut_after_capture')
    times={}
    for i,m in Mm.items():
        t=Mtime[i]
        if not all(tok(m[x]) for x in ('actor','scope')) or not _seq(m['seq']) or not _seq(t['display_rank']) or not _valid_text(m['text_zh']):
            return out('unavailable','malformed_message')
        author,arrival=stamp(t['authored_at']),stamp(t['arrived_at'])
        if author>arrival or arrival>watermark:
            return out('unavailable','inconsistent_acquisition_times')
        times[i]=(author,arrival)
    for i,t in Mtime.items():
        p=t['revision_of']
        if p is None: continue
        if not tok(p) or p==i or p not in Mm or times[p][1]>=times[i][1] or times[p][0]>times[i][0] or \
                (Mm[p]['actor'],Mm[p]['scope'])!=(Mm[i]['actor'],Mm[i]['scope']):
            return out('unavailable','malformed_message_revision')
    rows=[]
    def tuple_key(r): return tuple(r[x] for x in ('scope','actor','action'))
    query_key=tuple_key(q)
    for rid,r in Rr.items():
        t=Rtime[rid]
        if not all(tok(r[x]) for x in ('scope','actor','action')) or not _seq(r['seq']) or \
                r['status'] not in ('current','superseded','pending') or not _typed(r['claim']):
            return out('unavailable','malformed_record')
        # Pending is a normative withholding marker, unlike current/superseded
        # archival lineage. A contradictory type cannot provide affirmative
        # or negative authority even when both time windows and pin match.
        if r['status']=='pending' and r['claim']['kind']!='pending':
            return out('unavailable','incoherent_pending_status')
        if not unique_ids(r['evidence_ids']) or not r['evidence_ids'] or not unique_ids(r['supersedes']):
            return out('unavailable','malformed_evidence_links')
        valid_range=interval(t['valid_from'],t['valid_until'])
        known_range=interval(t['known_from'],t['known_until'])
        if known_range[0]>watermark or (known_range[1] is not None and known_range[1]>watermark):
            return out('unavailable','catalog_after_capture')
        # Validate graph identity only; archival edges do not change interval membership.
        for prev in r['supersedes']:
            if prev==rid or prev not in Rr or tuple_key(Rr[prev])!=tuple_key(r) or \
                    stamp(Rtime[prev]['known_from'])>known_range[0]:
                return out('unavailable','malformed_lineage')
        rows.append((r,valid_range,known_range))
    active=set()
    visited=set()
    def trace(i):
        if i in active:
            raise ValueError('cycle')
        if i in visited: return
        active.add(i)
        for prev in Rr[i]['supersedes']:
            trace(prev)
        active.remove(i);visited.add(i)
    try:
        for i in Rr: trace(i)
    except ValueError:
        return out('unavailable','malformed_lineage')
    if valid>known:
        return out('pending','future_query_requires_review')
    # Bound to this scope only; no substitutions across scopes, actors or actions.
    matching=select_intervals(rows,lambda r:tuple_key(r)==query_key,valid,known)
    if not matching:
        return out('pending','no_applicable_record_in_view')
    if len(matching)>1:
        return out('conflict','overlapping_visible_records')
    record=matching[0]
    for i in record['evidence_ids']:
        if i not in Mm or Mm[i]['scope']!=q['scope'] or Mm[i]['actor']!=q['actor']:
            return out('unavailable','missing_or_foreign_evidence')
        if times[i][1]>known:
            return out('unavailable','evidence_not_received_at_cut')
    if record['claim']['kind']=='pending':
        return out('pending','explicit_pending')
    if record['claim']['kind']=='permission':
        state='allowed' if record['claim']['allow'] else 'denied'
    else:
        state='grounded'
    return out(state,'exact_bitemporal_match',record)

