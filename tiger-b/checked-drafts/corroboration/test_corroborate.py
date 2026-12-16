import unittest
from copy import deepcopy
from examples import scenario, claim, identity, set_allowed, mutate, repin_capture, UTC
from corroborate import route, manifest_pin, claim_tuple
from stress import audit

class CorroborationTests(unittest.TestCase):
    def f(self):
        return scenario()
    def test_distinct_bytes_same_semantics(self):
        q,ss,m=self.f()
        self.assertNotEqual(ss['s0']['messages'][0]['text_zh'],ss['s1']['messages'][0]['text_zh'])
        r=identity(q,ss,m,route)
        self.assertEqual(r['route'],'private_fact_preview')
        self.assertIs(r['fact'][1],True)
        self.assertEqual(r['preview'],'Sharing the paper lantern sketch with the internal rehearsal group is permitted.')
        self.assertNotIn(ss['s0']['messages'][0]['text_zh'],r['preview'])
        self.assertFalse(r['can_send'])
    def test_rigid_byte_equality_loses_coverage(self):
        q,ss,m=self.f()
        rigid=ss['s0']['messages'][0]['text_zh'].encode()==ss['s1']['messages'][0]['text_zh'].encode()
        self.assertFalse(rigid)
        self.assertEqual(identity(q,ss,m,route)['route'],'private_fact_preview')
    def test_hash_distinct_not_lineage(self):
        for fault in ('shared_domain','shared_origin','shared_dependency','origin_as_dependency'):
            q,ss,m=self.f()
            mutate(q,ss,m,fault)
            self.assertNotEqual(m['sources'][0]['snapshot_pin'],m['sources'][1]['snapshot_pin'])
            r=identity(q,ss,m,route)
            self.assertEqual(r['reason'],'shared_or_nonindependent_provenance',fault)
    def test_no_external_source_registered(self):
        q,ss,m=self.f()
        r=route(q,ss,m,expected_manifest=None)
        self.assertEqual(r['route'],'hold')
        self.assertIsNone(r['question_proposal'])
    def test_mutated_source_before_trusted_comparison(self):
        q,ss,m=self.f(); pin=manifest_pin(m)
        set_allowed(ss,m,0,False)
        self.assertEqual(route(q,ss,m,expected_manifest=pin)['reason'],
                         'independent_manifest_unavailable_or_mismatched')
        q,ss,m=self.f()
        ss['s1']['records'][0]['claim']['allow']=False
        self.assertEqual(identity(q,ss,m,route)['reason'],'unavailable_or_invalid_snapshot')
    def test_current_review_watermark_exact(self):
        for f in ('stale','missing_capture'):
            q,ss,m=self.f()
            mutate(q,ss,m,f)
            r=identity(q,ss,m,route)
            self.assertEqual(r['route'],'hold')
            self.assertIsNone(r['question_proposal'])
    def test_actor_scope_unit_cannot_follow_raw_text(self):
        q,ss,m=self.f()
        old=deepcopy(q); q['scope']='public-fan-page'
        self.assertEqual(identity(q,ss,m,route)['reason'],'wrong_target_or_review_cut')
        q=old
        ss['s1']['records'][0]['claim']['audience']='public fan page'
        repin_capture(ss,m)
        self.assertEqual(identity(q,ss,m,route)['reason'],'claim_outside_exact_review_policy')
    def test_typed_denial_preview_not_pending(self):
        q,ss,m=self.f()
        set_allowed(ss,m,0,False); set_allowed(ss,m,1,False)
        r=identity(q,ss,m,route)
        self.assertEqual(r['route'],'private_fact_preview')
        self.assertEqual(r['preview'],'Sharing the paper lantern sketch with the internal rehearsal group is prohibited.')
        self.assertIs(r['fact'][1],False)
    def test_disagree_hold_or_ask_no_draft(self):
        q,ss,m=self.f(); set_allowed(ss,m,1,False)
        r=identity(q,ss,m,route)
        self.assertEqual(r['route'],'ask_private_proposal')
        self.assertIsNone(r['preview'])
        self.assertFalse(r['can_issue_question'])
        cs=r['question_proposal']['choices']
        self.assertEqual(len(cs),2)
        self.assertTrue(all(x.startswith('Sharing ') for x in cs))
        self.assertEqual({x.rsplit(' ',1)[1] for x in cs},{'permitted.','prohibited.'})
        copy=deepcopy(m)
        copy['clarification']['prior_ask']=True
        self.assertEqual(identity(q,ss,copy,route)['route'],'hold')
        copy=deepcopy(m)
        copy['clarification']['principal']='public-helper'
        self.assertEqual(identity(q,ss,copy,route)['route'],'hold')
    def test_question_exact_scope_and_distinct_choices(self):
        for bad in ([claim(True),claim(True)],[claim(True),dict(claim(False),audience='public')],
                    [dict(claim(True),allow=1),claim(False)]):
            q,ss,m=self.f(); set_allowed(ss,m,1,False)
            m['clarification']['alternatives']=bad
            self.assertEqual(identity(q,ss,m,route)['route'],'hold')
    def test_same_question_key_no_new_prompt_after_order_change(self):
        q,ss,m=self.f(); set_allowed(ss,m,1,False)
        a=identity(q,ss,m,route)['question_proposal']
        m['sources'].reverse()
        m['clarification']['alternatives'].reverse()
        b=identity(q,ss,m,route)['question_proposal']
        self.assertEqual(a,b)
        self.assertFalse(a['copy_allowed'])
    def test_pending_or_no_applicable_record(self):
        q,ss,m=self.f(); mutate(q,ss,m,'outside_valid_time')
        m['clarification']['consequential']=False
        r=identity(q,ss,m,route)
        self.assertEqual(r['route'],'hold')
        self.assertEqual(r['reason'],'verified_source_pending')
        self.assertIsNone(r['fact'])
    def test_different_offsets_semantic_equivalence_not_comparator(self):
        p={'kind':'deadline','asset':'submission packet','audience':'jury','unit':None}
        a={'kind':'deadline','date':'2027-03-20','time':'12:00','offset':'+08:00','relation':'before'}
        b={'kind':'deadline','date':'2027-03-20','time':'04:00','offset':'+00:00','relation':'before'}
        self.assertNotEqual(a,b)
        self.assertEqual(claim_tuple(a,p),claim_tuple(b,p))
        self.assertNotEqual(claim_tuple(a,p),claim_tuple(dict(b,relation='by'),p))
    def test_same_wrong_typed_attestations_negative_limit(self):
        q,ss,m=self.f()
        # Deliberately falsified authority premises: both trusted records lie
        # while preserved Chinese quotes still say allow. No claim verification.
        for i in (0,1):
            ss[f's{i}']['records'][0]['claim']['allow']=False
            repin_capture(ss,m,i)
        r=identity(q,ss,m,route)
        self.assertEqual(r['route'],'private_fact_preview')
        self.assertIs(r['fact'][1],False)
        self.assertFalse(r['can_send'])
    def test_conflict_requires_private_or_hold(self):
        q,ss,m=self.f()
        s=ss['s1']; conflict=deepcopy(s['records'][0]); conflict['id']='other-confirmation'
        conflict['claim']['allow']=False
        s['records'].append(conflict)
        s['record_times'].append(dict(s['record_times'][0],id=conflict['id']))
        repin_capture(ss,m)
        r=identity(q,ss,m,route)
        self.assertEqual(r['reason'],'verified_source_conflict')
        self.assertEqual(r['route'],'ask_private_proposal')
        self.assertIsNone(r['preview'])
    def test_exhaustive_truth_table(self):
        result=audit()
        self.assertEqual(result['tested_worlds'],512)
        self.assertFalse(result['counterexamples'])

