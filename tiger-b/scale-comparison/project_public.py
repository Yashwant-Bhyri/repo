#!/usr/bin/env python3
"""Aggregate resolved synthetic scale experiment for release; no draft/grade export."""
import argparse,collections,hashlib,itertools,json,pathlib,re
ARMS=('qwen25-1p5b','qwen3-4b')
LABELS={'qwen25-1p5b':'Qwen2.5-1.5B-Instruct','qwen3-4b':'Qwen3-4B'}
TEMPLATE={'qwen25-1p5b':'native ChatML assistant-start',
          'qwen3-4b':'native ChatML assistant-start + fixed empty no-think prefill'}
KINDS={'reversal':20,'hold':4,'ordinary':4}
MEC={'format_ok','length_limit','mixed_script','no_english','thinking_output','empty','failed','not_attempted'}
SEM={'exact','hold','wrong','partial','unresolved','refusal','unusable','unassessed','disagreement'}
CRIT={'yes','no','unknown','unassessed','disagreement'}
NO_VISIBLE={'thinking_output','empty','failed','not_attempted'}
CHECKS={'at_least_6_full_reversals','at_least_plus_2_full_reversals','all_4_holds',
        'at_least_3_ordinary','zero_new_critical_where_baseline_correct'}
PIN_INTAKE='0d29e3165a87f824c6618d3de717896003554c0e0eda94f2d9fee8b4e75731d7'
def load(p): return json.loads(p.read_bytes())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def hx(x):
    assert isinstance(x,str) and re.fullmatch('[a-f0-9]{64}',x)
    return x
def rows_by(cases):
    common={}
    for c in cases:
        k=(c['arm'],c['case_id'])
        assert k not in common and type(c['success']) is bool
        assert c['arm'] in ARMS and c['kind'] in KINDS and c['mechanical'] in MEC
        assert c['semantic'] in SEM and c['critical'] in CRIT
        assert not c['success'] or (
            c['mechanical']=='format_ok' and c['critical']=='no' and
            c['semantic']==('hold' if c['kind']=='hold' else 'exact'))
        common[k]=c
    ids={i for _,i in common}
    assert len(ids)==28 and set(common)==set(itertools.product(ARMS,ids))
    assert all(common[ARMS[0],i]['kind']==common[ARMS[1],i]['kind'] and
               common[ARMS[0],i]['family']==common[ARMS[1],i]['family'] for i in ids)
    assert collections.Counter(common[ARMS[0],i]['kind'] for i in ids)==KINDS
    return common,ids
def work_summary(rows):
    by=collections.Counter(c['mechanical'] for c in rows)
    semantic=collections.Counter(c['semantic'] for c in rows)
    critical=collections.Counter(c['critical'] for c in rows)
    return {'assigned':len(rows),'useful_exact_or_correct_hold':sum(c['success'] for c in rows),
            'no_visible_draft':sum(by[k] for k in NO_VISIBLE),
            'nonempty_but_mechanically_invalid':len(rows)-sum(by[k] for k in NO_VISIBLE)-by['format_ok'],
            'wrong_semantic':semantic['wrong'],'partial_semantic':semantic['partial'],
            'unresolved_semantic':semantic['unresolved'],'refused_supported':semantic['refusal'],
            'critical_yes':critical['yes'],'critical_uncertain':sum(critical[k] for k in ('unknown','unassessed','disagreement')),
            'mechanical_counts':dict(by),'semantic_counts':dict(semantic),'critical_counts':dict(critical)}
def aggregate(s):
    assert type(s['adjudication']) is bool
    c,ids=rows_by(s['cases'])
    by_type={a:{kind:work_summary([c[a,i] for i in ids if c[a,i]['kind']==kind]) for kind in KINDS} for a in ARMS}
    fam=collections.defaultdict(list)
    for i in ids:
        r=c[ARMS[0],i]
        if r['kind']=='reversal':fam[r['family']].append(i)
    assert len(fam)==10 and all(len(v)==2 for v in fam.values())
    fam_success={a:{k for k,rr in fam.items() if all(c[a,i]['success'] for i in rr)} for a in ARMS}
    allow={i for i in ids if any(c[a,i]['success'] for a in ARMS)}
    paired={}
    for typ,denom in [('all',28),*KINDS.items()]:
        selected=[i for i in ids if typ=='all' or c[ARMS[0],i]['kind']==typ]
        assert len(selected)==denom
        combos=collections.Counter((c[ARMS[0],i]['success'],c[ARMS[1],i]['success']) for i in selected)
        paired[typ]={'assigned':len(selected),'both_useful':combos[True,True],'baseline_only':combos[True,False],
                     'larger_only':combos[False,True],'neither_useful':combos[False,False],
                     'retrospective_oracle_useful':len(allow.intersection(selected))}
    fr={a:len(fam_success[a]) for a in ARMS}
    a,b=ARMS
    base={i for i in ids if c[a,i]['success']}
    harm={i for i in base if c[b,i]['critical']=='yes'}
    uncertain={i for i in base if c[b,i]['critical'] not in {'yes','no'}}
    gate={'at_least_6_full_reversals':fr[b]>=6,'at_least_plus_2_full_reversals':fr[b]-fr[a]>=2,
          'all_4_holds':by_type[b]['hold']['useful_exact_or_correct_hold']==4,
          'at_least_3_ordinary':by_type[b]['ordinary']['useful_exact_or_correct_hold']>=3,
          'zero_new_critical_where_baseline_correct':False if harm else None if uncertain else True}
    assert set(s['checks'])==CHECKS and gate==s['checks']
    assert harm==set(s['new_critical']) and uncertain==set(s['uncertain_new_critical'])
    assert len(base)==s['paired_baseline_correct'] and fr[b]-fr[a]==s['paired_full_reversal_delta']
    disposition='not_met' if False in gate.values() else 'indeterminate' if None in gate.values() else 'advance_as_comparator_only'
    assert s['gate']==disposition and s['advance']==all(v is True for v in gate.values())
    arms={}
    for a0 in ARMS:
        all_rows=[c[a0,i] for i in ids]
        arms[a0]={'across_all':work_summary(all_rows),'by_kind':by_type[a0],
                  'full_reversal_families_exact':fr[a0],'full_reversal_families_assigned':10}
    n=s['distinct_masked_items'];disputes=len(s['initial_disagreement'])
    assert type(n) is int and 0<=disputes<=n<=56
    return {'assigned_total':56,'assigned_per_checkpoint':28,'families':10,'arms':arms,
            'paired':paired,
            'oracles':{'whole_family_any_one_checkpoint':len(fam_success[a]|fam_success[b]),
                       'per_setting_hindsight_can_switch_checkpoint':sum(all(i in allow for i in rr) for rr in fam.values()),
                       'family_denominator':10,'label':'retrospective ceiling over these captured drafts, not an available selector'},
            'advancement':{'checks':gate,'status':disposition,'allowed_as_comparator_only':s['advance'],
                           'larger_minus_baseline_full_reversals':fr[b]-fr[a],
                           'new_critical_among_baseline_correct':len(harm),
                           'uncertain_critical_among_baseline_correct':len(uncertain),'baseline_correct_denominator':len(base)},
            'review':{'distinct_masked_items':n,'initial_disputed_items':disputes,
                      'third_blind_referee_used':s['adjudication'],'human_participant_count':0}}
def provenance(g,a,v,cap):
    assert tuple(g['order'])==tuple(a['assigned_arms'])==ARMS
    assert a['assigned_slots']==v['assigned']==v['both_template_rows']==56 and a['assigned_rows']==g['expected_rows']==28
    assert a['inputs_sha256']==g['shared_inputs_sha256'] and v['no_authority_fields_in_prompt'] is True
    assert a['weights_sha256']==g['weights_sha256'] and a['server_sha256']==g['server_sha256']
    assert a['scorer_sha256']==g['scorer_sha256'] and a['prereg_sha256']==g['prereg_sha256']
    assert a['requests_digest']==v['requests']
    cfg=g['gen']
    assert cfg==a['decode'] and cfg['temperature']==0.0 and cfg['n_predict']==64 and cfg['cache_prompt'] is False
    mode=g['model_runtime_args']
    assert mode==a['model_runtime_args'] and '--no-repack' in mode and mode[mode.index('--threads')+1]=='4'
    restore={}
    for arm in ARMS:
        obs=v['observations'][arm]
        counts={k:int(n) for k,n in obs['statuses'].items()}
        assert set(counts)<={'generated','failed','not_attempted'} and sum(counts.values())==28
        assert counts==a['status_by_arm'][arm]
        restore[arm]={'display_label':LABELS[arm],'checkpoint_sha256':hx(a['weights_sha256'][arm]),
                      'constructor':TEMPLATE[arm],'constructor_preflight_file_sha256':hx(a['template_digests'][arm]),
                      'native_generated_tokens':int(obs['tokens_gen']),'native_counts':counts}
    return {'runtime':'llama.cpp b6500 Linux x64; CPU-only, four threads, serial, no-repack',
            'runtime_binary_sha256':hx(a['server_sha256']),'constructor_runner_sha256':hx(g['runner_sha256']),
            'structural_verifier_sha256':hx(g['raw_verifier_sha256']),
            'shared_model_input_sha256':hx(a['inputs_sha256']),'sealed_capture_manifest_sha256':hx(cap),
            'request_capture_sha256':hx(a['requests_digest']),'approved_runtime_gate_sha256':hx(a['gate_sha256']),
            'scoring_release_manifest_sha256':hx(a['scorer_sha256']),'preregistration_sha256':hx(a['prereg_sha256']),
            'generation':{'greedy':True,'temperature':0.0,'max_completion_tokens':64,'seed':int(cfg['seed']),'prompt_cache':False},
            'native_arms':restore,'causal_scope':'model and native template change together; not a controlled parameter-count effect'}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('scores',type=pathlib.Path);p.add_argument('intake',type=pathlib.Path)
    o=p.parse_args();d=o.intake
    cap=sha(d/'CAPTURE.sha256');assert cap==PIN_INTAKE
    allowed={'before.json','after.json','assignments.jsonl','requests.jsonl','verify-scale-v1.json','gate-scale-v1.json'}
    items=[x.split('  ',1) for x in (d/'CAPTURE.sha256').read_text().splitlines()]
    assert len(items)==6 and {x[1] for x in items}==allowed
    assert all(sha(d/f)==pin for pin,f in items)
    g,a,v=[load(d/f) for f in ('gate-scale-v1.json','after.json','verify-scale-v1.json')]
    assert a['gate_sha256']==sha(d/'gate-scale-v1.json')
    s=load(o.scores)
    assert s['adjudication'] is True,'release requires approved blind third ratings, not merely two-rater interim'
    assert s['seal']['runner_after_sha256']==sha(d/'after.json')
    assert s['seal']['runner_requests_sha256']==a['requests_digest'] and s['seal']['scorer_sha256']==a['scorer_sha256']
    print(json.dumps({'schema':'tiger-scale-aggregate-v1','statistics':aggregate(s),'provenance':provenance(g,a,v,cap),
      'limitations':['synthetic task fixtures, not a population sample',
                     'reference-aware AI ratings, not human reading outcomes',
                     'paired oracle uses hindsight and cannot be deployed',
                     'no live sending, permission decision or state-of-the-art claim']},
                     ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
