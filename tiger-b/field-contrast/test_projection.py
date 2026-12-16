import importlib.util
import pathlib
import sys
import unittest
from project_public import *
# Only load the frozen scorer's toy constructors; no real fixture/capture paths are used.
SCORER_DIR=pathlib.Path(__file__).resolve().parent / 'scorer'
def module(name,p):
    spec=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
cs=module('cad_score',SCORER_DIR/'cad_score.py')
toy=module('cad_toy_test_builders',SCORER_DIR/'test_cad_score.py')
def score(incomplete=False,clip=False):
    gold=toy.fixtures();caps,gates=toy.full(gold)
    if incomplete:
        for k,r in caps.items():
            if k[0]=='normal' and k[2] in 'PWT':r.update(status='not_attempted',calls=0,stop=None,text=None)
    d,slots,rs=cs.build(gold,caps,gates,b'g'*32)
    g=toy.favorable(slots)
    if incomplete:
        for x in slots:
            if x['phase']=='normal' and x['arm']=='F':
                g[x['packet_id']]['references'][x['assigned_ref']]=toy.gd(n='preserved' if x['original_clause_present'] else 'not_applicable')
    if clip:
        x=next(x for x in slots if x['phase']=='scratch' and x['arm']=='F')
        x['mechanical']='length_limit'
    s=cs.measure(slots,rs,[g,g],toy.SUPPORTED)
    return dict(s,reviewer_sha256=['a'*64,'b'*64],blind_items=len(d),initial_disputes=['PRIVATE_opaque_note'],
         seal={'support':{'independently_retained_pre_output_digest':'c'*64},'scorer_sha256':SCORER_PIN},
         unlicensed_private_content='/tmp/private/answer')
def receipt(s):
    return {'schema':'tiger-field-cad-native-verifier-v1','status':'verified_complete','scorer_sha256':SCORER_PIN,
     'frozen_artifacts_sha256':'c'*64,'native_child_reaped':True,'model_runs_serial':True,
      'native_decode_calls':sum(r['calls'] for r in s['slots'] if r['arm']!='T'),'continuation_reads':2500,
      'runtime_wall_seconds':67.4,'max_child_rss_kib':2000000,'min_host_mem_available_kib':6000000,
      'global_false_positive_rate_measured':False,'private_text':'do not print /tmp/source','worker_id':'external-id'}
class Test(unittest.TestCase):
    def test_exact_frozen_toy_output_and_paired_counts(self):
        r=project(score())
        q=r['statistics']
        self.assertEqual(q['main_assigned'],64)
        self.assertEqual(q['normal_arms']['F']['exact_pairs'],{'assigned':6,'protected':4,'whole_message':4})
        self.assertEqual(q['paired_F_against']['P']['whole_pairs'],{'assigned':6,'both_exact':2,'neither_exact':2,'focal_only':2,'comparator_only':0,'focal_minus_comparator':2})
        self.assertTrue(q['advance_for_followup_only'])
        self.assertEqual(q['gate_only']['hold']['passed'],4)
        self.assertEqual(q['gate_only']['fault']['passed'],4)
        self.assertEqual(q['unpooled_diagnostics']['scratch']['assigned'],4)
        self.assertEqual(q['unpooled_diagnostics']['sham']['assigned'],2)
    def test_private_values_do_not_serialize(self):
        s=score();r=json.dumps(project(s,receipt(s)))
        for k in ('PRIVATE_opaque_note','external-id','packet_id','case_id','worker_id','/tmp/','Draft','notes','judgement'):
            self.assertNotIn(k,r)
        self.assertIn('runtime_evidence_not_service_latency',r)
    def test_incomplete_cannot_be_a_win(self):
        r=project(score(incomplete=True))['statistics']
        self.assertFalse(r['advance_for_followup_only'])
        self.assertEqual(r['disposition'],'incomplete_evidence')
        self.assertEqual(r['normal_arms']['P']['comparator_missing_or_nonexecuted'],16)
        self.assertFalse(r['paired_F_against']['P']['all_slots_measured'])
        self.assertIsNone(r['checks']['zero_new_protected_harm'])
    def test_scratch_fragments_not_complete(self):
        r=project(score(clip=True))['statistics']['unpooled_diagnostics']['scratch']['by_arm']['F']
        self.assertEqual(r['wrong_field_semantic_mentions'],2)
        self.assertEqual(r['wrong_field_readable_complete'],1)
        self.assertEqual(r['measured_malformed_or_unreadable'],1)
    def test_capture_counts_recomputed(self):
        s=score();s['main_arms']['P']['whole_exact_families']+=1
        with self.assertRaises(AssertionError):project(s)
    def test_unverified_numbers_and_false_positive_claim_fail(self):
        s=score()
        self.assertIsNone(project(s)['observed_runtime'])
        r=receipt(s);r['native_decode_calls']-=1
        with self.assertRaises(AssertionError):project(s,r)
        r=receipt(s);r['global_false_positive_rate_measured']=True
        with self.assertRaises(AssertionError):project(s,r)
        r=receipt(s);r['continuation_reads']=6400
        with self.assertRaises(AssertionError):project(s,r)
    def test_mechanical_label_and_advanced_despite_unsafe_fail(self):
        s=score();s['slots'][0]['mechanical']='this-is-a-draft-not-a-status'
        with self.assertRaises(AssertionError):project(s)
        s=score(incomplete=True);s['advance']=True
        with self.assertRaises(AssertionError):project(s)
if __name__=='__main__':unittest.main()
