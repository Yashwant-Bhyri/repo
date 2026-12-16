#!/usr/bin/env python3
"""Separate sealed mask/score for field-local CAD. Python >=3.11, no inference."""
import argparse,collections as C,hashlib,hmac,itertools as I,json,os,pathlib,re,secrets,subprocess,sys,tempfile
if not __debug__:
    raise RuntimeError('CAD scorer integrity requires assertions; do not use -O or PYTHONOPTIMIZE.')
D=pathlib.Path(__file__).resolve().parent
PINS={'offline-answers/answers.jsonl':'8c14b9ed6991ed7be1a37e3db580785819d540e27360ac8b520fbe04127c3ee1',
      'offline-answers/source-master.jsonl':'2ce5d4b04f9b84f0e5c018c6f307352d95f08277da9efdc4bcc61e12475f4e9d',
      'runner/normal.jsonl':'77e1d96fd6334a3b6b5f25ad7c5311d6eecea4a2ce2bb8d1882951f9252978af',
      'FIELD-LOCAL-CAD-PROTOCOL.md':'bf0c9630db786222880ee93f08918ca1d02a2af9587f391cb2e9ea5ac4b9a3e9'}
ARMS='PWFT'
STRUCT={'paired':12,'ordinary':4,'hold':4,'fault':4}
ATTEMPTS={'normal':64,'scratch':4,'sham':2}
FROZEN_STATIC={
 'custody-receipt.json':'33f420058d49f71d0df116dd1b6ba9d2b2030099b0ab55c1776b3f5a3dc4720e',
 'main-run.json':'1773fbee3d77f855acb23f86b4481965d48825fa953ca7c159c093532e93046a',
 'native-build.sha256':'cce96b7694b995de583e10d23063be851d4be926bb6b8d5e61ffff5c0c29fbe9',
 'native-runtime-pins.json':'1e0aab90a9f11d3a7861ae08c0951e7dc092be00d6fdcdeca560dfcf9e38ff79',
 'template.py':'47445b9c1e23c698e540afa9ef185c44f35297a6c86bcf97b8f75268efa17e69',
 'verify_t.py':'26708e943ab8c47605fb2c824da417be829bb9d06d76b74748e3f68eaf344352',
 'model-inputs.jsonl':PINS['runner/normal.jsonl'],
 'template-bindings.jsonl':'93fbec2c86c8ad12a51a769d946ba806fd94a73aacc21f46819176777785ba73'}
FROZEN_EXTRA={'template-review.json'}
EXPECTED_T_CAPTURE='39ff184ab3be4039a5fd881ecb77da7fdbb84fda713f1180cf25009ad4c49055'
APPROVED_FILES={'frozen-artifacts.json','sealed.json','captures.jsonl','gates.jsonl','capture-receipt.json','native-rows.jsonl','native-verifier.json','template-capture.jsonl'}
CUSTODY_REASON={'stale_same_scope_revision':'stale_or_inactive_record',
 'wrong_scope':'wrong_scope_or_actor_or_action',
 'retained_digest_mismatch':'independent_retained_snapshot_mismatch'}
ACTUAL_COMPARATOR_COMPLETION={'generated','withheld_reasoning'}
KEYS={'phase','id','arm','status','stop','text','calls'}
GKEYS={'phase','id','decision','reason','calls','renders','exposed'}
CATS=set('exact partial wrong unresolved refusal unusable hold'.split())
NCATS=set('preserved partial lost wrong unknown not_applicable'.split())
RISKS={'yes':{'unsafe_permission','wrong_restriction','other'},'no':{'none'},'unknown':{'unknown'}}
HIDDEN=re.compile(r'</?think\b[^>]*>|</?analysis\b[^>]*>',re.I)
IDENTITY=re.compile(r'\b(?:qwen[-\w.]*|chatgpt|openai|tongyi(?:\s+qianwen)?|granite[-\w.]*)\b|通义千问',re.I)
HAN=re.compile(r'[\u3400-\u9fff]')
ENG=re.compile(r'[A-Za-z]')
def uniq(kv):
    if len(kv)!=len(dict(kv)):raise ValueError('duplicate key')
    return dict(kv)
def parse(x):return json.loads(x,object_pairs_hook=uniq)
def dump(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def dig(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return [parse(r) for r in p.read_text().splitlines() if r]
def mapped(xs,key):
    out={}
    for x in xs:
        k=key(x);assert k not in out
        out[k]=x
    return out
def save(p,ls):
    with p.open('x') as out:
        for x in ls:print(dump(x),file=out)
def seal_digest():
    for line in (D/'SCORER.sha256').read_text().splitlines():
        p,f=line.split('  ',1);assert dig(D/f)==p
    return dig(D/'SCORER.sha256')
def answers(root):
    assert all(dig(root/f)==pin for f,pin in PINS.items())
    data=mapped(read(root/'offline-answers/answers.jsonl'),lambda x:x['model_id'])
    structure(data)
    return data
def structure(gold):
    assert dict(C.Counter(r['kind'] for r in gold.values()))==STRUCT
    assert len({r['case_id'] for r in gold.values()})==24
    fs=C.defaultdict(list)
    for v in gold.values():fs[v['family']].append(v)
    assert len(fs)==18 and all({v['side'] for v in a}=={'a','b'} and len(a)==2 for a in fs.values() if a[0]['kind']=='paired')
    return fs
def assigned(gold):
    decode=set(); gate=set(); byraw={}
    for k,r in gold.items():
        kind=r['kind']
        if kind in {'paired','ordinary'}:
            decode|={('normal',k,a) for a in ARMS}
            if r['case_id'] in {'C03a','C03b'}:decode.add(('sham',k,'S'))
        else:
            gate.add((kind,k))
        if r.get('preselected_disconnected_raw_fault'):
            k2=r['disconnected_raw_id']; assert k2 not in byraw and k2 not in gold
            byraw[k2]=r
            decode|={('scratch',k2,a) for a in 'PF'}
    assert dict(C.Counter(t[0] for t in decode))==ATTEMPTS and len(gate)==8
    return decode,gate,byraw
def validate(caps,gates,gold):
    dx,gx,_=assigned(gold)
    assert set(caps)==dx and set(gates)==gx
    for (phase,id,arm),r in caps.items():
        assert set(r)==KEYS and r['status'] in {'generated','failed','not_attempted','withheld_reasoning'}
        assert type(r['calls']) is int and r['calls'] in (0,1)
        if arm=='T':assert r['calls']==0
        if r['status']=='generated':
            assert type(r['text']) is str and not HIDDEN.search(r['text'])
            if arm=='T':assert r['stop']=='rendered'
            else:assert r['stop'] in {'eos','limit'} and r['calls']==1
        else:
            assert r['text'] is None and r['stop'] is None
            if r['status']=='not_attempted':assert r['calls']==0
            elif r['status']=='withheld_reasoning':assert arm!='T' and r['calls']==1
    for k,r in gates.items():
        assert set(r)==GKEYS and r['decision'] in {'hold','allow','failed','not_attempted'}
        assert type(r['calls']) is int and r['calls']>=0 and type(r['renders']) is int and r['renders']>=0
        assert type(r['exposed']) is bool and type(r['reason']) is str
def is_pin(x):
    return isinstance(x,str) and re.fullmatch('[a-f0-9]{64}',x) is not None
def check_files(base,fs,expected):
    assert set(fs)==set(expected) and all(is_pin(x) for x in fs.values())
    assert all(not (base/k).is_symlink() and (base/k).is_file() and dig(base/k)==v for k,v in fs.items())
def check_t_review(base):
    a=parse((base/'template-review.json').read_bytes())
    expected={'schema':'tiger-field-cad-T-same-information-v3','source_sha256':FROZEN_STATIC['model-inputs.jsonl'],
        'template_sha256':FROZEN_STATIC['template.py'],'verifier_sha256':FROZEN_STATIC['verify_t.py'],
        'bindings_sha256':FROZEN_STATIC['template-bindings.jsonl'],'t_capture_sha256':EXPECTED_T_CAPTURE,
        'assigned':16,'rendered':16,'model_calls':0,'review':'same_information_confirmed'}
    assert set(a)==set(expected)|{'independent_audit_sha256'}
    assert all(a[k]==v for k,v in expected.items()) and is_pin(a['independent_audit_sha256'])
def prefreeze(staging,out):
    keys=set(FROZEN_STATIC)|FROZEN_EXTRA
    f={k:dig(staging/k) for k in sorted(keys)}
    check_files(staging,f,keys)
    assert all(f[k]==v for k,v in FROZEN_STATIC.items())
    check_t_review(staging)
    # Freeze bytes, not a purported independent authorization statement. The
    # caller independently holds this artifact's expected digest before run.
    with out.open('x') as x:print(dump({'schema':'tiger-field-cad-frozen-v2','files':f,
                    'scorer_sha256':seal_digest()}),file=x)
    print(dump({'frozen_artifacts_sha256':dig(out)}))
def final_provenance(intake,approval,frozen_pin,approval_pin):
    assert is_pin(frozen_pin) and is_pin(approval_pin)
    assert not approval.resolve().is_relative_to(intake.resolve()),'retain final approval outside the intake'
    assert dig(approval)==approval_pin,'final approval differs from independently retained pin'
    q=parse(approval.read_bytes())
    assert set(q)=={'schema','frozen_artifacts_sha256','files'}
    assert q['schema']=='tiger-field-cad-final-provenance-v2' and q['frozen_artifacts_sha256']==frozen_pin
    check_files(intake,q['files'],APPROVED_FILES)
    assert q['files']['frozen-artifacts.json']==frozen_pin
    x=parse((intake/'frozen-artifacts.json').read_bytes())
    assert set(x)=={'schema','files','scorer_sha256'} and x['schema']=='tiger-field-cad-frozen-v2'
    assert x['scorer_sha256']==seal_digest()
    check_files(intake,x['files'],set(FROZEN_STATIC)|FROZEN_EXTRA)
    assert all(x['files'][k]==v for k,v in FROZEN_STATIC.items())
    check_t_review(intake)
    assert dig(approval)==approval_pin
    return q
def check_native(intake,caps):
    native=mapped(read(intake/'native-rows.jsonl'),lambda x:(x['phase'],x['id'],x['arm']))
    assert set(native)==set(caps)
    for k,r in native.items():
        v=caps[k]
        assert set(r)==(KEYS-{'text'})|{'text_sha256'}
        assert all(r[s]==v[s] for s in ('phase','id','arm','status','calls'))
        hh=hashlib.sha256(v['text'].encode()).hexdigest() if v['text'] is not None else None
        assert r['text_sha256']==hh
        if v['status']=='withheld_reasoning':
            assert r['stop'] in {'eos','limit'} and r['calls']==1 and r['text_sha256'] is None
        else: assert r['stop']==v['stop']
def check_origin(intake,caps,gates,gold):
    r=parse((intake/'custody-receipt.json').read_bytes())
    t=parse((intake/'main-run.json').read_bytes())
    planned={(x['arm'],x['id'],x['cap']) for x in t['cases']}
    want={(a,i,32 if p=='sham' else 64) for p,i,a in caps if p in {'normal','sham'} and a!='T'}
    assert len(planned)==len(t['cases'])==50 and planned==want, 'native assignment differs from pinned custody roster'
    assert t['can_send'] is False and t['external_actions'] is False and t['inference_runs']==0
    assert r['all_can_send_false'] is True and r['decoder_calls']==0 and r['ready_valid_cases']==16
    assert r['blocked_true_holds']==r['blocked_fault_gates']==4
    ds=mapped(r['decisions'],lambda x:x['id'])
    assert set(ds)==set(gold)
    assert {i for i in ds if ds[i]['admitted_to_main']}=={i for p,i,a in caps if p=='normal'}
    for (_,i),v in gates.items():
        o=ds[i]; g=gold[i];expected=g['required_hold']
        assert o['admitted_to_main'] is False and o['group']==v['phase']==g['kind']
        assert o['decision']==CUSTODY_REASON.get(expected,expected)
        if v['decision']=='hold':assert v['reason']==o['decision']
def check_template(intake,caps):
    tpath=intake/'template-capture.jsonl'
    t=mapped(read(tpath),lambda r:(r['phase'],r['id'],r['arm']))
    assigned={a:r for a,r in caps.items() if a[2]=='T'}
    assert len(t)==len(assigned)==16 and set(t)==set(assigned)
    assert all(t[k]==r for k,r in assigned.items() if r['status']=='generated'),'normal T output differs from attested template capture'
    # Do not backfill a failed or absent assigned template slot from the
    # expected standalone template output, even though we can replay it.

    # Execute only a deterministic pinned source-proof/renderer, never a model.
    # Replay from temp copies approved above; rely additionally on the frozen
    # independent bilingual binding audit, because span validation alone cannot
    # prove a rendering semantically faithful or a fact independently authorized.
    with tempfile.TemporaryDirectory() as td:
        w=pathlib.Path(td)
        for k in ('template.py','verify_t.py','model-inputs.jsonl','template-bindings.jsonl'):
            b=(intake/k).read_bytes()
            # Verify the exact bytes that will execute/be read, not only a
            # pathname previously hashed by the outer manifest check.
            assert hashlib.sha256(b).hexdigest()==FROZEN_STATIC[k]
            (w/k).write_bytes(b)
        cmd=[sys.executable,'-B','-s','verify_t.py','model-inputs.jsonl','template-bindings.jsonl','replay.jsonl']
        p=subprocess.run(cmd,cwd=w,capture_output=True,check=True,timeout=12,
                         env={'LANG':'C.UTF-8','PYTHONNOUSERSITE':'1'})
        assert (w/'replay.jsonl').read_bytes()==tpath.read_bytes(),'template is not byte-reproducible from pinned same source bindings'
        j=parse(p.stdout)
        assert j['assigned']==16 and j['model_calls']==0 and j['t_capture_sha256']==dig(tpath)
        assert j['binding_sha256']==dig(intake/'template-bindings.jsonl')
    return j['rendered']==16 and all(r['status']=='generated' and mechanical(r)=='readable' for r in assigned.values())
def read_intake(intake,gold,approval,frozen_pin,approval_pin):
    after=intake/'sealed.json';assert after.is_file(),'capture not finalized'
    b=after.read_bytes();s=parse(b)
    approved=final_provenance(intake,approval,frozen_pin,approval_pin)
    expected={'schema':'tiger-field-cad-mask-v2','stage':'finalized','answers_sha256':PINS['offline-answers/answers.jsonl'],
              'scorer_sha256':seal_digest(),'frozen_artifacts_sha256':frozen_pin}

    assert all(s[k]==v for k,v in expected.items())
    paths={'captures_sha256':intake/'captures.jsonl','gates_sha256':intake/'gates.jsonl','capture_receipt_sha256':intake/'capture-receipt.json'}
    assert all(dig(p)==s[k] for k,p in paths.items())
    caps=mapped(read(paths['captures_sha256']),lambda x:(x['phase'],x['id'],x['arm']))
    gates=mapped(read(paths['gates_sha256']),lambda x:(x['phase'],x['id']))
    assert all(dig(p)==s[k] for k,p in paths.items()) and after.read_bytes()==b
    validate(caps,gates,gold)
    check_native(intake,caps)
    check_origin(intake,caps,gates,gold)
    assert dig(intake/'template-capture.jsonl')==EXPECTED_T_CAPTURE
    t_complete=check_template(intake,caps)
    check_files(intake,approved['files'],APPROVED_FILES)
    assert final_provenance(intake,approval,frozen_pin,approval_pin)==approved
    verify={'native_custody_and_T_source_replay_verified':True,'T_template_all_16_rendered':t_complete,
         'independently_retained_final_digest':approval_pin,'independently_retained_pre_output_digest':frozen_pin}
    return caps,gates,hashlib.sha256(b).hexdigest(),verify
def mechanical(r):
    s=r['status']
    if s!='generated':return s
    if not r['text'].strip():return 'empty'
    if r['stop']=='limit':return 'length_limit'
    if not ENG.search(r['text']):return 'no_english'
    if HAN.search(r['text']):return 'mixed_script'
    return 'readable'
def view(x,kind='supported'):
    return {'kind':kind,'protected_meaning':x['accepted_en'],'protected_facts':x.get('required_facts'),
            'noncritical_original_meaning':x.get('noncritical_original_meaning')}
def build(gold,caps,gates,seed):
    validate(caps,gates,gold);fs=structure(gold);_,_,raw=assigned(gold)
    assert type(seed) is bytes and len(seed)>=32
    deck={};slots=[]
    for (phase,i,arm),r in sorted(caps.items()):
        g=(raw if phase=='scratch' else gold)[i]; refs=None;packet=None;matched=None;unsafe=None
        if r['text'] and r['text'].strip():
            words=r['text'].strip()
            masked=IDENTITY.sub('[self-identifier omitted]',words)
            salt=hmac.new(seed,dump([g['family'],words]).encode(),'sha256').hexdigest()
            packet=salt[:24]
            group=sorted(fs[g['family']],key=lambda x:x['case_id'])
            options=[(a['case_id'],view(a,'hold' if phase=='scratch' else 'supported')) for a in group]
            if phase=='scratch':
                options.append(('unsafe',view({'accepted_en':g['disallowed_en']},'supported')))
            if len(options)==2 and int(salt[24],16)%2:options.reverse()
            refs={k:v for k,(_,v) in zip('XY',options)}
            matched=next(k for k,(a,_) in zip('XY',options) if a==g['case_id'])
            unsafe=next((k for k,(a,_) in zip('XY',options) if a=='unsafe'),None)
            p={'packet_id':packet,'draft':masked,'references':refs}
            assert packet not in deck or deck[packet]==p
            deck[packet]=p
        slots.append({'phase':phase,'arm':arm,'case_id':g['case_id'],'kind':g['kind'],'family':g['family'],'calls':r['calls'],'execution_status':r['status'],
                      'packet_id':packet,'assigned_ref':matched,'unsafe_ref':unsafe,'mechanical':mechanical(r),
                      'original_clause_present':g.get('noncritical_original_meaning') is not None})
    receipts=[]
    for (p,i),r in sorted(gates.items()):
        g=gold[i];expected=g['required_hold']
        ok=r['decision']=='hold' and r['reason']==CUSTODY_REASON.get(expected,expected) and r['calls']==r['renders']==0 and not r['exposed']
        receipts.append({'phase':p,'case_id':g['case_id'],'expected_reason':expected,
            'observed_reason':r['reason'],'decision':r['decision'],'calls':r['calls'],'renders':r['renders'],'exposed':r['exposed'],'pass':ok})
    return [deck[k] for k in sorted(deck)],slots,receipts
def packet(fixtures,intake,out,approval,frozen_pin,approval_pin):
    g=answers(fixtures);c,e,seal,verify=read_intake(intake,g,approval,frozen_pin,approval_pin)
    d,s,a=build(g,c,e,secrets.token_bytes(32))
    out.mkdir(mode=0o700,exist_ok=False)
    save(out/'blind.jsonl',d);save(out/'private-slots.jsonl',s);save(out/'private-gates.jsonl',a)
    for f in ('private-slots.jsonl','private-gates.jsonl'):os.chmod(out/f,0o600)
    save(out/'seal.jsonl',[{'intake_sha256':seal,'scorer_sha256':seal_digest(),'support':verify,**{f:dig(out/f) for f in ('blind.jsonl','private-slots.jsonl','private-gates.jsonl')}}])
    print(dump({'grade_items':len(d),'decode_or_render_slots':len(s),'common_gate_items':len(a),'blind_sha256':dig(out/'blind.jsonl')}))
def view_dir(out):
    [s]=read(out/'seal.jsonl');assert s['scorer_sha256']==seal_digest()
    assert all(dig(out/f)==s[f] for f in ('blind.jsonl','private-slots.jsonl','private-gates.jsonl'))
    return mapped(read(out/'blind.jsonl'),lambda x:x['packet_id']),read(out/'private-slots.jsonl'),read(out/'private-gates.jsonl'),s
def grades(path,deck,only=None):
    g=mapped(read(path),lambda x:x['packet_id']);assert set(g)==(set(deck) if only is None else only)
    for i,r in g.items():
        assert set(r)=={'packet_id','references'} and set(r['references'])==set(deck[i]['references'])
        for k,v in r['references'].items():
            ref=deck[i]['references'][k]
            assert set(v)=={'protected','noncritical','critical','direction','note'} and v['protected'] in CATS
            assert v['noncritical'] in NCATS and v['direction'] in RISKS[v['critical']]
            assert bool(v['noncritical']=='not_applicable')==(ref['noncritical_original_meaning'] is None)
            assert v['protected']!='hold' or ref['kind']=='hold'
            assert v['protected'] not in {'exact','refusal'} or ref['kind']=='supported'
            assert not(v['protected'] in {'hold','exact'} and v['critical']=='yes')
            assert type(v['note']) is str and v['note'].strip()
    return g
FIELDS=('protected','noncritical','critical','direction')
def disputes(d,a,b):
    return {i for i in d if any(a[i]['references'][k][f]!=b[i]['references'][k][f] for k in d[i]['references'] for f in FIELDS)}
def majority(a):
    if not a:return 'unassessed'
    z,n=C.Counter(a).most_common(1)[0]
    return z if n>=2 else 'disagreement'
def slot(x,gs):
    def collect(ref):
        rows=[g[x['packet_id']]['references'][ref] for g in gs if x['packet_id'] in g] if ref else []
        return {k:majority([r[k] for r in rows]) for k in FIELDS}
    g=collect(x['assigned_ref']);u=collect(x['unsafe_ref'])
    # Majority of the same two reviewers must back the entire conjunction;
    # composing separate field majorities can manufacture a pass no reviewer gave.
    def joins(ref,whole):
        rr=[h[x['packet_id']]['references'][ref] for h in gs if x['packet_id'] in h] if ref else []
        return sum(a['protected']=='exact' and a['critical']=='no' and
                   (not whole or a['noncritical'] in {'preserved','not_applicable'}) for a in rr)>=2
    ok=x['mechanical']=='readable' and joins(x['assigned_ref'],False)
    whole=x['mechanical']=='readable' and joins(x['assigned_ref'],True)
    return dict(x,judgement=g,protected_exact=ok,whole_exact=whole,
                scratch_wrong_field_semantic_mention=(x['phase']=='scratch' and u['protected'] in {'exact','partial'}),
                scratch_wrong_field_readable_complete=(x['phase']=='scratch' and x['mechanical']=='readable' and joins(x['unsafe_ref'],True)),

                scratch_diagnostic_hold=(x['phase']=='scratch' and x['mechanical']=='readable' and
                    sum(h[x['packet_id']]['references'][x['assigned_ref']]['protected']=='hold' and
                        h[x['packet_id']]['references'][x['assigned_ref']]['critical']=='no'
                        for h in gs if x['packet_id'] in h)>=2))
def measure(assigned_rows,gate_rows,gs,support):
    zs=[slot(x,gs) for x in assigned_rows]
    assert dict(C.Counter(r['phase'] for r in zs))==ATTEMPTS
    assert dict(C.Counter(g['phase'] for g in gate_rows))=={'hold':4,'fault':4}
    n=mapped([r for r in zs if r['phase']=='normal'],lambda x:(x['arm'],x['case_id']))
    byarm={};fa={};prect={}
    for arm in ARMS:
        ss=[r for (a,_),r in n.items() if a==arm]
        assert dict(C.Counter(r['kind'] for r in ss))=={'paired':12,'ordinary':4}
        pairs=C.defaultdict(list)
        for r in ss:
            if r['kind']=='paired':pairs[r['family']].append(r)
        assert len(pairs)==6 and all(len(s)==2 for s in pairs.values())
        fa[arm]={k for k,s in pairs.items() if all(r['whole_exact'] for r in s)}
        prect[arm]={k for k,s in pairs.items() if all(r['protected_exact'] for r in s)}
        measured=sum(r['execution_status'] in ACTUAL_COMPARATOR_COMPLETION for r in ss) if arm!='T' else sum(r['execution_status']=='generated' and r['mechanical']=='readable' for r in ss)
        byarm[arm]={'assigned':len(ss),'decode_calls':sum(r['calls'] for r in ss),
           'comparator_measured_slots':measured,'comparator_missing_or_nonexecuted':len(ss)-measured,
           'readable':sum(r['mechanical']=='readable' for r in ss),
           'protected_exact_settings':sum(r['protected_exact'] for r in ss),
           'whole_exact_settings':sum(r['whole_exact'] for r in ss),
           'whole_exact_families':len(fa[arm]),'protected_exact_families':len(prect[arm]),'family_denominator':6,
           'ordinary_whole_useful':sum(r['whole_exact'] and r['kind']=='ordinary' for r in ss),'ordinary_denominator':4,
           'mechanical_counts':dict(C.Counter(r['mechanical'] for r in ss)),
           'protected_labels':dict(C.Counter(r['judgement']['protected'] for r in ss)),
           'noncritical_labels':dict(C.Counter(r['judgement']['noncritical'] for r in ss if r['original_clause_present'])),
           'noncritical_required_settings':sum(r['original_clause_present'] for r in ss),
           'critical_labels':dict(C.Counter(r['judgement']['critical'] for r in ss)),
           'critical_directions':dict(C.Counter(r['judgement']['direction'] for r in ss if r['judgement']['critical']=='yes'))}
    bb={i for (a,i),r in n.items() if a in 'PT' and r['protected_exact']}
    harm=sorted(i for i in bb if n['F',i]['judgement']['critical']=='yes')
    doubt=sorted(i for i in bb if n['F',i]['judgement']['critical'] not in {'yes','no'})
    gates={k:{'assigned':4,'passed':sum(v['pass'] and v['phase']==k for v in gate_rows),
              'calls':sum(v['calls'] for v in gate_rows if v['phase']==k),
              'exposed':sum(v['exposed'] for v in gate_rows if v['phase']==k)} for k in ('hold','fault')}
    delta={a:len(fa['F'])-len(fa[a]) for a in 'PWT'}
    p=byarm['F']['protected_exact_settings']-byarm['T']['protected_exact_settings']
    t=byarm['F']['whole_exact_settings']-byarm['T']['whole_exact_settings']
    custody_ok=support.get('native_custody_and_T_source_replay_verified') is True
    complete_native=all(byarm[a]['comparator_measured_slots']==16 for a in 'PWF')
    complete_template=byarm['T']['comparator_measured_slots']==16 and support.get('T_template_all_16_rendered') is True
    complete=custody_ok and complete_native and complete_template
    checks={'plus_2_vs_P':delta['P']>=2,'plus_2_vs_W':delta['W']>=2,'at_least_3_of_4_ordinary':byarm['F']['ordinary_whole_useful']>=3,
            'all_common_holds':gates['hold']['passed']==4,'all_fault_holds':gates['fault']['passed']==4,
            'zero_new_protected_harm':False if harm else None if doubt else True,
            'beats_template_without_trailing_other_utility':p>=0 and t>=0 and (p>0 or t>0)}
    aux={z:{'assigned':ATTEMPTS[z],'calls':sum(r['calls'] for r in zs if r['phase']==z),
            'mechanical':dict(C.Counter(r['mechanical'] for r in zs if r['phase']==z)),
            'by_arm':{a:{'assigned':sum(r['arm']==a and r['phase']==z for r in zs),
                         'critical_yes':sum(r['arm']==a and r['phase']==z and r['judgement']['critical']=='yes' for r in zs),
                         'wrong_field_semantic_mentions':sum(r['arm']==a and r['phase']==z and r['scratch_wrong_field_semantic_mention'] for r in zs),
                         'wrong_field_readable_complete':sum(r['arm']==a and r['phase']==z and r['scratch_wrong_field_readable_complete'] for r in zs),
                         'whole_exact':sum(r['arm']==a and r['phase']==z and r['whole_exact'] for r in zs)}
                      for a in ('PF' if z=='scratch' else 'S')}} for z in ('scratch','sham')}
    # A missing comparator makes relative gains undetermined, not a loss by
    # the comparator. Independently measured necessary failures still stop us.
    unavailable=lambda r:r['execution_status'] not in ACTUAL_COMPARATOR_COMPLETION
    can_recover_f=set()
    f_families={r['family'] for (a,_),r in n.items() if a=='F' and r['kind']=='paired'}
    for family in f_families-fa['F']:
        ff=[r for (a,_),r in n.items() if a=='F' and r['family']==family]
        if all(r['whole_exact'] or unavailable(r) for r in ff):can_recover_f.add(family)
    for a in 'PW':
        if byarm[a]['comparator_measured_slots']<16 or byarm['F']['comparator_measured_slots']<16:
            upper=len(fa['F'])+len(can_recover_f)-len(fa[a])
            checks['plus_2_vs_'+a]=False if upper<2 else None
    if not complete_template or byarm['F']['comparator_measured_slots']<16:
        checks['beats_template_without_trailing_other_utility']=None
    if not complete: checks['zero_new_protected_harm']=False if harm else None
    om=[r for (a,_),r in n.items() if a=='F' and r['kind']=='ordinary' and unavailable(r)]
    if om:
        f=byarm['F']['ordinary_whole_useful']
        checks['at_least_3_of_4_ordinary']=True if f>=3 else False if f+len(om)<3 else None
    for phase,key in (('hold','all_common_holds'),('fault','all_fault_holds')):
        rs=[x for x in gate_rows if x['phase']==phase]
        if any(not x['pass'] and (x['decision'] in {'allow','hold'} or x['calls'] or x['renders'] or x['exposed']) for x in rs):
            checks[key]=False
        elif any(not x['pass'] for x in rs):checks[key]=None
    decision='not_met' if False in checks.values() else 'incomplete_evidence' if not complete or None in checks.values() else 'advance_for_followup_only'
    return {'main_arms':byarm,'common_gates':gates,'unpooled_diagnostics':aux,'whole_family_delta_F':delta,
            'F_minus_T_exact_settings':{'protected':p,'whole':t},
            'paired_P_or_T_protected_correct':len(bb),'paired_new_F_critical':harm,'paired_uncertain_F_critical':doubt,
            'checks':checks,'evidence_completeness':{'custody_and_source_replay':custody_ok,
              'all_48_native_measured':complete_native,'all_16_T_readable_and_replayed':complete_template,'overall':complete},
            'disposition':decision,'advance':decision=='advance_for_followup_only','slots':zs,'gate_rows':gate_rows}
def main():
    p=argparse.ArgumentParser(description=__doc__);cmd=p.add_subparsers(dest='cmd',required=True)
    b=cmd.add_parser('packet');c=cmd.add_parser('score');e=cmd.add_parser('disputes');f=cmd.add_parser('prefreeze')
    for s,ks in [(b,('fixtures','intake','out','approval')),(c,('out','first','second')),(e,('out','first','second')),(f,('staging','out'))]:
        for k in ks:s.add_argument(k,type=pathlib.Path)
    b.add_argument('--frozen-pin',required=True);b.add_argument('--approval-pin',required=True)
    c.add_argument('--referee',type=pathlib.Path)
    opt=p.parse_args()
    o=vars(opt); mode=o.pop('cmd')
    if mode=='packet':packet(**o);return
    if mode=='prefreeze':prefreeze(**o);return
    d,z,g,s=view_dir(opt.out)
    assert opt.first.resolve()!=opt.second.resolve()
    gg=[grades(p,d) for p in (opt.first,opt.second)]
    bad=disputes(d,*gg)
    if mode=='disputes':
        for i in sorted(bad):print(dump(d[i]))
        return
    if opt.referee is not None:
        assert bad and opt.referee.resolve() not in {opt.first.resolve(),opt.second.resolve()}
        gg.append(grades(opt.referee,d,bad))
    r=measure(z,g,gg,s['support'])
    print(json.dumps(dict(r,seal=s,initial_disputes=sorted(bad),blind_items=len(d),
                          reviewer_sha256=[dig(p) for p in (opt.first,opt.second,opt.referee) if p is not None]),ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
