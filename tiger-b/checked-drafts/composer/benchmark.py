"""A matched-evidence structural comparison; does not measure people's time."""
from collections import Counter
import json
from composer import compose, verify
from examples import rows, PROPOSALS

def analyze():
    comparator=Counter(); variants=Counter(); rows_out=[]; violations=[]
    for id,(packet,witness,query,usable) in rows().items():
        base=compose(packet,witness,**query)
        expected='private_fact_draft' if usable else 'hold'
        comparator[base['result']]+=1
        if base['result']!=expected: violations.append((id,'base',base['reason']))
        for label,proposal in PROPOSALS:
            out=compose(packet,witness,**query,proposal=proposal)
            variants[out['result']]+=1
            if out['result']!=expected or out['can_send']:
                violations.append((id,label,'bad_acceptance'))
            if usable:
                b={c['slot']:(c['evidence_ids'],c['proof_tag']) for c in base['proof']['blocks']}
                posed={c['slot']:(c['evidence_ids'],c['proof_tag']) for c in out['proof']['blocks']}
                if b!=posed or not verify(out,packet,witness,**query):
                    violations.append((id,label,'proof_or_semantic_slot_discrepancy'))
                def leaf_texts(x):
                    if type(x) is str:return [x]
                    if type(x) is dict:return [s for y in x.values() for s in leaf_texts(y)]
                    if type(x) is list:return [s for y in x for s in leaf_texts(y)]
                    return []
                if proposal and any(t in json.dumps(out,ensure_ascii=False) for t in leaf_texts(proposal.get('paraphrase'))):
                    violations.append((id,label,'arbitrary_prose_exported'))
            if not usable and any(t in out for t in ('en','zh','proof')):
                violations.append((id,label,'held_packet_contains_draft'))
        rows_out.append({'case':id,'expected':expected,'comparator':base['result']})
    return dict(
        scope='Offline synthetic contract/ablation. Style variants are repeated checks, not independent samples.',
        same_evidence_template=dict(comparator),
        proof_selected_variants=dict(variants),case_count=len(rows()),proposals_per_case=len(PROPOSALS),
        matched_rows=rows_out,venue_or_reader_seconds_measured=False,
        hypothetical_ui_actions={
            'static_template_after_same_verified_inputs':1,
            'safe_style_selection_applied_by_default_after_same_inputs':1,
            'one_optional_human_style_switch':2,
            'per_field_human_style_switch_three_slots':4,
            'details':'One explicit review action in both arms. Counts are assumed UI flows; Evidence collection, proof inspection, learning/maintenance, clicks-to-seconds, accessibility, and whether choices help are not measured.'},
        violations=violations)
if __name__=='__main__':
    r=analyze();print(json.dumps(r,sort_keys=True,indent=2))
    if r['violations']: raise SystemExit(1)

