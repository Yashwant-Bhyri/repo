"""Synthetic exact-template composer. Never ingest free model prose into a clean draft."""
from datetime import datetime
import hashlib
import json
import re
from copy import deepcopy
from pathlib import Path

VERSION='draft-proof-v1'
TOKEN=re.compile(r'[A-Za-z0-9][A-Za-z0-9._:/-]{0,95}')
HASH=re.compile(r'[0-9a-f]{64}')
DATE=re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}')
TIME=re.compile(r'(?:[01][0-9]|2[0-3]):[0-5][0-9]')
ZONE=re.compile(r'[+-](?:(?:0[0-9]|1[0-3]):[0-5][0-9]|14:00)')
CATALOG={
    'harbor-exhibit-press-kit':{
        'subject':('harbor exhibit press kit','港湾展览媒体资料包'),
        'actor':'press-coordinator',
        'audience':('accredited press desk','获准媒体服务台'),
        'asset':('edited exhibit stills','展览的已编辑静帧'),
        'unit':('press passes','媒体通行证'),
        'actions':{'permission':'publish','deadline':'submit','quantity':'distribute'},
    },
    'north-atelier-audio':{
        'subject':('north atelier rehearsal audio','北工坊排练音频'),
        'actor':'audio-custodian',
        'audience':('internal sound review team','内部声音审核组'),
        'asset':('rehearsal audio','排练音频'),
        'unit':('internal listening places','内部试听名额'),
        'actions':{'permission':'record','deadline':'submit','quantity':'allocate'},
    },
}
STYLES={'sentence','card'}
ORDER=('permission','deadline','quantity')
PACKET={'scope','actor','revision','review_cut','source_ids','claims'}
WITNESS={'scope','actor','revision','review_cut','packet_pin','catalog_pin','renderer_pin'}

def matches(p,x): return type(x) is str and p.fullmatch(x) is not None

def _json(x): return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode('utf-8')
def pin(x): return hashlib.sha256(_json(x)).hexdigest()

def catalog_pin():
    return pin({'schema':VERSION,'catalog':CATALOG,'order':ORDER,'styles':sorted(STYLES)})

def renderer_pin():
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()

def witness_for_known_packet(packet):
    """Call only on a separately retained independently verified example packet."""
    return dict({k:packet[k] for k in ('scope','actor','revision','review_cut')},
                packet_pin=pin(packet),catalog_pin=catalog_pin(),renderer_pin=renderer_pin())

def bound(result, reason, **payload):
    return dict(result=result,reason=reason,can_send=False,**payload)

def _cut(s):
    if type(s) is not str or not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z',s,flags=re.ASCII):
        return False
    return bool(datetime.fromisoformat(s.replace('Z','+00:00')))

def _claims(rows, scope, source_ids):
    if type(rows) is not list or len(rows)!=len(ORDER):
        raise ValueError('incomplete_protected_slots')
    registry=CATALOG[scope]
    record={}
    cited=set()
    for r in rows:
        if type(r) is not dict:
            raise ValueError('malformed_claim')
        slot=r.get('slot')
        if type(slot) is not str or slot not in ORDER or slot in record or r.get('action')!=registry['actions'][slot]:
            raise ValueError('wrong_or_duplicate_claim_slot')
        ids=r.get('evidence_ids')
        if type(ids) is not list or not 1<=len(ids)<=16 or not all(matches(TOKEN,x) for x in ids) or len(ids)!=len(set(ids)) or not set(ids)<=set(source_ids):
            raise ValueError('claim_has_no_eligible_proof_id')
        cited.update(ids)
        common={'slot','action','evidence_ids'}
        if slot=='permission':
            if set(r)!=common|{'allowed'} or type(r['allowed']) is not bool:
                raise ValueError('malformed_permission')
        elif slot=='deadline':
            if set(r)!=common|{'date','time','offset','relation'} or not all(
                    matches(p,r[k]) for k,p in [('date',DATE),('time',TIME),('offset',ZONE)]) \
                    or r['offset']=='-00:00' or r['relation'] not in ('before','by'):
                raise ValueError('malformed_deadline')
            datetime.fromisoformat(r['date']+'T'+r['time']+':00'+r['offset'])
        elif slot=='quantity':
            if set(r)!=common|{'maximum','basis'} or type(r['maximum']) is not int or not 0<=r['maximum']<=100000 or r['basis']!='total':
                raise ValueError('malformed_total_limit')
        record[slot]=deepcopy(r)
    if cited!=set(source_ids):
        raise ValueError('uncited_packet_proof_id')
    if set(record)!=set(ORDER):
        raise ValueError('incomplete_protected_slots')
    return record

def _known(packet,w,scope,actor,revision,review_cut):
    if type(packet) is not dict or set(packet)!=PACKET or type(w) is not dict or set(w)!=WITNESS:
        raise ValueError('missing_independently_verified_packet')
    if not matches(TOKEN,scope) or scope not in CATALOG:
        raise ValueError('no_approved_scope_catalog')
    if actor!=CATALOG[scope]['actor'] or not matches(TOKEN,revision) or not _cut(review_cut):
        raise ValueError('wrong_approval_act_or_cut')
    for k,target in [('scope',scope),('actor',actor),('revision',revision),('review_cut',review_cut)]:
        if packet[k]!=target or w[k]!=target:
            raise ValueError('stale_or_scope_mismatched_review')
    if not matches(HASH,w['packet_pin']) or w['packet_pin']!=pin(packet) or w['catalog_pin']!=catalog_pin() or w['renderer_pin']!=renderer_pin():
        raise ValueError('independent_witness_mismatch')
    ids=packet['source_ids']
    if type(ids) is not list or not 1<=len(ids)<=16 or not all(matches(TOKEN,x) for x in ids) or len(ids)!=len(set(ids)):
        raise ValueError('source_proof_ids_missing')
    return _claims(packet['claims'],scope,ids)

def _phrase(scope,c,style,lang):
    cat=CATALOG[scope]; k=c['slot']; zh=lang=='zh'; idx=int(zh)
    subject=cat['subject'][idx]; audience=cat['audience'][idx]; asset=cat['asset'][idx]; unit=cat['unit'][idx]
    if k=='permission':
        en={'publish':'Publishing','record':'Recording'}[c['action']]
        verb=({'publish':'发布','record':'录制'}[c['action']]) if zh else en
        allowed=c['allowed']
        if zh:
            modal='是允许的' if allowed else '不被允许'
            linked=('向' if c['action']=='publish' else '为')+audience+verb+asset
            prefix=f'{subject}：' if style=='card' else f'{subject}。'
            return f'{prefix}{linked}{modal}。'
        modal='permitted' if allowed else 'prohibited'
        audience_prep='for' if c['action']=='record' else 'to'
        prefix=f'{subject.capitalize()}:' if style=='card' else f'{subject.capitalize()}.'
        return f'{prefix} {verb} {asset} {audience_prep} the {audience} is {modal}.'
    if k=='deadline':
        strict=c['relation']=='before'; h=c['time']; time=f'{c["date"]} {h} (UTC{c["offset"]})'
        if zh:
            word='须在' if strict else '须不晚于'
            close='之前' if strict else ''
            end='当天此刻提交已迟到' if strict else '当天此刻提交仍准时'
            prefix=f'{subject} 截止时间：' if style=='card' else f'{subject}。'
            return f'{prefix}若要按时，{asset}{word}{time}{close}提交给{audience}；{end}。'
        comp='before' if strict else 'by'
        end='too late' if strict else 'on time'
        prefix=f'{subject.capitalize()} submission cutoff:' if style=='card' else f'{subject.capitalize()}.'
        return f'{prefix} To be on time, the {asset} must be submitted to the {audience} {comp} {time}; a submission at exactly {h} that day is {end}.'
    if k=='quantity':
        qty=c['maximum']; verb=c['action']
        if zh:
            act='发放' if verb=='distribute' else '分配'
            return f'{subject}：面向{audience}，{act}{unit}的总数上限为{qty}；此上限不构成{act}许可。'
        op='distribution' if verb=='distribute' else 'allocation'
        prefix=f'{subject.capitalize()} total limit:' if style=='card' else f'{subject.capitalize()}.'
        return f'{prefix} The {op} cap for the {audience} is {qty} {unit} in total; this cap does not authorize {op}.'
    raise ValueError('unknown_claim')

def inverse_lookup(scope, known_claims, exact_clause, language):
    """Round trip by exact lookup of generated finite phrases, not semantic text matching."""
    if type(exact_clause) is not str or language not in ('en','zh'):
        return None
    ids={k for k in ORDER for style in STYLES
         if _phrase(scope,known_claims[k],style,language)==exact_clause}
    return next(iter(ids)) if len(ids)==1 else None

def _styles(proposal):
    default={k:'sentence' for k in ORDER}
    touched=proposal is not None
    if type(proposal) is not dict or set(proposal)-{'styles','paraphrase'}:
        return default, 'discarded_unstructured_proposal' if touched else 'template_default'
    chosen=proposal.get('styles',{})
    if type(chosen) is not dict or set(chosen)-set(ORDER) or not all(
            type(s) is str and s in STYLES for s in chosen.values()):
        return default, 'discarded_invalid_style'
    return {**default,**chosen}, ('quarantined_optional_prose' if 'paraphrase' in proposal else 'exact_styles_only')

def compose(packet, witness, *, scope, actor, revision, review_cut, proposal=None):
    """Produce only reversible facts or an explicit hold. No automatic copy or send."""
    try:
        known=_known(packet,witness,scope,actor,revision,review_cut)
        style,annotation=_styles(proposal)
        blocks=[]
        for slot in ORDER:
            claim=known[slot]
            en,zh=[_phrase(scope,claim,style[slot],l) for l in ('en','zh')]
            if inverse_lookup(scope,known,en,'en')!=slot or inverse_lookup(scope,known,zh,'zh')!=slot:
                raise ValueError('ambiguous_catalog_rendering')
            blocks.append(dict(slot=slot,style=style[slot],en=en,zh=zh,
                               evidence_ids=list(claim['evidence_ids']),proof_tag=pin({'slot':slot,'meaning':claim,'packet_pin':witness['packet_pin']})))
        proof=dict(version=VERSION,catalog_pin=witness['catalog_pin'],renderer_pin=witness['renderer_pin'],packet_pin=witness['packet_pin'],
                   scope=scope,actor=actor,revision=revision,review_cut=review_cut,blocks=blocks)
        return bound('private_fact_draft','exact_protected_claims_only',proof=proof,
                     en='\n'.join(x['en'] for x in blocks),zh='\n'.join(x['zh'] for x in blocks),
                     paraphrase_disposition=annotation,can_copy_automatically=False)
    except ValueError as ex:
        # Never pass raw exception content to a recipient or log.
        labels={'missing_independently_verified_packet','no_approved_scope_catalog','wrong_approval_act_or_cut',
                'stale_or_scope_mismatched_review','independent_witness_mismatch','source_proof_ids_missing',
                'incomplete_protected_slots','malformed_claim','wrong_or_duplicate_claim_slot','malformed_permission',
                'malformed_deadline','malformed_total_limit','ambiguous_catalog_rendering',
                'claim_has_no_eligible_proof_id','uncited_packet_proof_id'}
        return bound('hold',str(ex) if str(ex) in labels else 'malformed_protected_packet')
    except (TypeError,KeyError,AttributeError,UnicodeError,OverflowError,RecursionError):
        return bound('hold','malformed_protected_packet')

def verify(bundle, packet, witness, *, scope, actor, revision, review_cut):
    """Independently retained proof + exact reproduction of all rendered blocks required."""
    try:
        if type(bundle) is not dict or bundle.get('result')!='private_fact_draft':
            return False
        style={x['slot']:x['style'] for x in bundle['proof']['blocks']}
        expected=compose(packet,witness,scope=scope,actor=actor,revision=revision,
                         review_cut=review_cut,proposal={'styles':style})
        if expected['result']!='private_fact_draft' or set(expected)!=set(bundle):
            return False
        # A disposition is logged only as a closed enum; the underlying text is absent.
        if bundle['paraphrase_disposition'] not in {'discarded_unstructured_proposal','template_default',
                'discarded_invalid_style','quarantined_optional_prose','exact_styles_only'}:
            return False
        expectation=dict(expected,paraphrase_disposition=bundle['paraphrase_disposition'])
        return _json(bundle)==_json(expectation)
    except (ValueError,TypeError,KeyError,AttributeError,UnicodeError,OverflowError,RecursionError):
        return False

