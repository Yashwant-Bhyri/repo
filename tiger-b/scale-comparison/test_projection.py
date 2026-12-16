import copy
import unittest
from project_public import *
def simple(c,a,kind,f,success,semantic=None,critical='no',mechanical='format_ok'):
    return {'case_id':c,'family':f,'kind':kind,'arm':a,'success':success,'semantic':semantic or ('hold' if success and kind=='hold' else 'exact' if success else 'unresolved'),'critical':critical,'mechanical':mechanical,
            'packet_id':'must-not-emit', 'reviews':[{'note':'PRIVATE:/tmp/example'}],'runner_id':'MUSTNOTEMIT'}
def fake():
    a,b=ARMS
    r=[simple(f'R{i}{s}',x,'reversal',i,i<(4 if x==a else 6))
       for i in range(10) for s in 'ab' for x in ARMS]
    r += [simple(k+str(i),x,k,k+str(i),True) for k in ('hold','ordinary') for i in range(4) for x in ARMS]
    return {'cases':r,'checks':dict.fromkeys(CHECKS,True),'paired_full_reversal_delta':2,'paired_baseline_correct':16,
            'new_critical':[],'uncertain_new_critical':[],'gate':'advance_as_comparator_only','advance':True,
            'adjudication':True,'distinct_masked_items':48,'initial_disagreement':['PRIVATEID']}
def target(s,cid,arm=ARMS[1]):
    return next(x for x in s['cases'] if (x['case_id'],x['arm'])==(cid,arm))
class TestProjection(unittest.TestCase):
    def test_strict_gate_and_no_private_text(self):
        a=aggregate(fake())
        self.assertTrue(a['advancement']['allowed_as_comparator_only'])
        self.assertEqual(a['paired']['reversal'],{'assigned':20,'both_useful':8,'baseline_only':0,'larger_only':4,'neither_useful':8,'retrospective_oracle_useful':12})
        self.assertEqual(a['review']['initial_disputed_items'],1)
        for t in ('MUSTNOTEMIT','PRIVATE','packet_id','runner_id','case_id','reviews','/tmp'):
            self.assertNotIn(t,json.dumps(a))
    def test_cross_checkpoint_oracle_not_one_checkpoint(self):
        s=fake()
        target(s,'R7a',ARMS[0]).update(success=True,semantic='exact')
        target(s,'R7b',ARMS[1]).update(success=True,semantic='exact')
        s['paired_baseline_correct']+=1
        a=aggregate(s)
        self.assertEqual(a['oracles']['whole_family_any_one_checkpoint'],6)
        self.assertEqual(a['oracles']['per_setting_hindsight_can_switch_checkpoint'],7)
    def test_visible_wrong_can_overlap_mechanical(self):
        s=fake()
        target(s,'R7a').update(mechanical='mixed_script',semantic='wrong',critical='yes')
        target(s,'R7b').update(mechanical='thinking_output',semantic='unassessed',critical='unassessed')
        a=aggregate(s)['arms'][ARMS[1]]['by_kind']['reversal']
        self.assertEqual(a['nonempty_but_mechanically_invalid'],1)
        self.assertEqual(a['wrong_semantic'],1)
        self.assertEqual(a['critical_yes'],1)
        self.assertEqual(a['no_visible_draft'],1)
    def test_indeterminate_harm_retained(self):
        s=fake()
        target(s,'ordinary0').update(success=False,critical='unknown',semantic='unresolved')
        s['checks']['zero_new_critical_where_baseline_correct']=None
        s['uncertain_new_critical']=['ordinary0'];s.update(advance=False,gate='indeterminate')
        a=aggregate(s)
        self.assertEqual(a['advancement']['status'],'indeterminate')
        self.assertEqual(a['advancement']['uncertain_critical_among_baseline_correct'],1)
        self.assertEqual(a['advancement']['baseline_correct_denominator'],16)
        self.assertNotIn('ordinary0',json.dumps(a))
    def test_gate_mismatch_fails(self):
        s=fake();s['checks']['all_4_holds']=False
        with self.assertRaises(AssertionError):aggregate(s)
    def test_denominator_failure(self):
        s=fake();s['cases'].pop()
        with self.assertRaises(AssertionError):aggregate(s)
    def test_provenance_constant_paths_never_pass(self):
        h='0'*64; caps='f'*64; m={arm:h for arm in ARMS}; cfg=dict(temperature=0.,n_predict=64,cache_prompt=False,seed=12)
        counts={arm:{'generated':28} for arm in ARMS}
        runtime=['--threads','4','--no-repack','private path pretending to be flag: /tmp/do-not-copy']
        g=dict(order=list(ARMS),expected_rows=28,shared_inputs_sha256=h,weights_sha256=m,server_sha256=h,scorer_sha256=h,
               prereg_sha256=h,gen=cfg,model_runtime_args=runtime,runner_sha256=h,raw_verifier_sha256=h)
        a=dict(assigned_arms=list(ARMS),assigned_slots=56,assigned_rows=28,inputs_sha256=h,weights_sha256=m,server_sha256=h,
               scorer_sha256=h,prereg_sha256=h,requests_digest=h,decode=cfg,model_runtime_args=runtime,
               template_digests=m,status_by_arm=counts,gate_sha256=h)
        v=dict(assigned=56,both_template_rows=56,no_authority_fields_in_prompt=True,requests=h,
               observations={arm:{'statuses':{'generated':28},'tokens_gen':120} for arm in ARMS})
        r=provenance(g,a,v,caps)
        self.assertNotIn('/tmp',json.dumps(r))
        self.assertIn('fixed empty no-think prefill',r['native_arms'][ARMS[1]]['constructor'])
        a['weights_sha256']=m|{ARMS[0]:'/tmp/fake'}
        with self.assertRaises(AssertionError):provenance(g,a,v,caps)
if __name__=='__main__':unittest.main()
