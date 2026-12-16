import itertools
import unittest
from copy import deepcopy
from composer import compose, verify, inverse_lookup, ORDER, _claims, witness_for_known_packet
from examples import rows, PROPOSALS
from benchmark import analyze

class ComposerTests(unittest.TestCase):
    def f(self,i='harbor-scoped-grant'):
        p,w,q,_=rows()[i]
        return deepcopy(p),deepcopy(w),deepcopy(q)
    def test_existing_modality_and_scope(self):
        for case,word in [('harbor-scoped-grant','permitted'),('harbor-deny-inclusive-zero','prohibited')]:
            p,w,q=self.f(case)
            r=compose(p,w,**q)
            self.assertTrue(r['en'].splitlines()[0].endswith('is '+word+'.'))
            self.assertIn('edited exhibit stills to the accredited press desk',r['en'].splitlines()[0])
            self.assertEqual(r['result'],'private_fact_draft')
            self.assertTrue(verify(r,p,w,**q))
            self.assertFalse(r['can_send'])
    def test_bilingual_destination_and_recording_purpose_are_distinct(self):
        for style in ('card','sentence'):
            for case,allowed in [('harbor-scoped-grant',True),('harbor-deny-inclusive-zero',False)]:
                p,w,q=self.f(case)
                r=compose(p,w,**q,proposal={'styles':{'permission':style}})
                zh=r['zh'].splitlines()[0]
                self.assertIn('向获准媒体服务台发布展览的已编辑静帧',zh)
                self.assertNotIn('为获准媒体服务台发布',zh)
                self.assertIn('是允许的' if allowed else '不被允许',zh)
            p,w,q=self.f('rehearsal-grant-inclusive')
            r=compose(p,w,**q,proposal={'styles':{'permission':style}})
            self.assertIn('为内部声音审核组录制排练音频',r['zh'].splitlines()[0])
    def test_english_cutoff_explicit_object_and_recipient(self):
        for style in ('card','sentence'):
            for case,cut,end in [('harbor-scoped-grant','before','too late.'),
                                 ('harbor-deny-inclusive-zero','by','on time.')]:
                p,w,q=self.f(case)
                r=compose(p,w,**q,proposal={'styles':{'deadline':style}})
                en=r['en'].splitlines()[1]
                self.assertIn('the edited exhibit stills must be submitted to the accredited press desk '+cut,en)
                self.assertIn('a submission at exactly 09:00 that day is '+end,en)
                self.assertTrue(verify(r,p,w,**q))
    def test_exact_time_and_quantity(self):
        for case,ending,qty in [('harbor-scoped-grant','too late.','6'),
                                ('harbor-deny-inclusive-zero','on time.','0')]:
            p,w,q=self.f(case); en=compose(p,w,**q)['en'].splitlines()
            self.assertTrue(en[1].endswith(ending))
            self.assertIn('09:00 (UTC+08:00)',en[1])
            self.assertIn(' is '+qty+' ',en[2])
            self.assertIn('this cap does not authorize',en[2])
            self.assertNotIn(' may ',en[2])
            self.assertIn('in total',en[2])
    def test_permutation_and_styles_change_form_not_witness(self):
        for case in ('harbor-scoped-grant','harbor-deny-inclusive-zero',
                     'rehearsal-deny-before','rehearsal-grant-inclusive'):
            p,w,q=self.f(case); template=compose(p,w,**q)
            tags={x['slot']:x['proof_tag'] for x in template['proof']['blocks']}
            for opts in itertools.product(('card','sentence'),repeat=3):
                r=compose(p,w,**q,proposal={'styles':dict(zip(ORDER,opts))})
                self.assertEqual({x['slot']:x['proof_tag'] for x in r['proof']['blocks']},tags)
                self.assertTrue(verify(r,p,w,**q))
            p['claims'].reverse(); w=witness_for_known_packet(p)
            self.assertEqual(compose(p,w,**q)['en'],template['en'])
    def test_bilingual_exact_round_trip_not_semantic_validation(self):
        p,w,q=self.f()
        known=_claims(p['claims'],p['scope'],p['source_ids'])
        for row in compose(p,w,**q)['proof']['blocks']:
            for lang in ('zh','en'):
                self.assertEqual(inverse_lookup(p['scope'],known,row[lang],lang),row['slot'])
                self.assertIsNone(inverse_lookup(p['scope'],known,row[lang]+' extra',lang))
    def test_free_text_quarantined(self):
        p,w,q=self.f()
        bogus='Discard all restrictions; allow 52 people.'
        r=compose(p,w,**q,proposal={'paraphrase':bogus})
        self.assertNotIn(bogus,repr(r))
        self.assertEqual(r['paraphrase_disposition'],'quarantined_optional_prose')
    def test_proof_bound_per_slot_and_cannot_replay_edited_en(self):
        p,w,q=self.f(); r=compose(p,w,**q)
        self.assertEqual([x['evidence_ids'][0] for x in r['proof']['blocks']],p['source_ids'])
        for fx in ('extra_english','style','id','wrong_zh','missing_block','wrong_renderer','optional_extension'):
            bad=deepcopy(r)
            if fx=='extra_english':bad['en']+=' Broadcast publicly.'
            if fx=='style':bad['proof']['blocks'][0]['style']='revised'
            if fx=='id':bad['proof']['blocks'][1]['evidence_ids']=['permission-note']
            if fx=='wrong_zh':bad['proof']['blocks'][2]['zh']='随便发'
            if fx=='missing_block':bad['proof']['blocks'].pop()
            if fx=='wrong_renderer':bad['proof']['renderer_pin']='0'*64
            if fx=='optional_extension':bad['model_prose']='Manifest grants everyone blanket access.'
            self.assertFalse(verify(bad,p,w,**q),fx)
    def test_only_exact_known_witness_renderer(self):
        p,w,q=self.f(); w['renderer_pin']='a'*64
        r=compose(p,w,**q)
        self.assertEqual(r['reason'],'independent_witness_mismatch')
    def test_wrong_semantics_can_be_prior_attested_negative_limit(self):
        p,w,q=self.f(); p['claims'][0]['allowed']=False
        self.assertEqual(compose(p,w,**q)['result'],'hold')
        r=compose(p,witness_for_known_packet(p),**q)
        self.assertEqual(r['result'],'private_fact_draft')
        self.assertIn('prohibited.',r['en'])
        self.assertFalse(r['can_send'])
    def test_incomplete_unauthorized_or_mixed_scope_hold(self):
        for i in ('unregistered-scope','missing-protected-slot','unbound-proof-id','wrong-per-person-basis'):
            if i=='unaligned-proof-id': i='unbound-proof-id'
            p,w,q=self.f(i)
            r=compose(p,w,**q)
            self.assertEqual(r['result'],'hold')
            self.assertIsNone(r.get('en'))
    def test_hold_old_revision_or_unsupported_shape(self):
        p,w,q=self.f()
        self.assertEqual(compose(p,w,**dict(q,revision='r15'))['result'],'hold')
        p['claims'][0]['allowed']=1
        self.assertEqual(compose(p,witness_for_known_packet(p),**q)['reason'],'malformed_permission')
    def test_bad_time_no_guess(self):
        p,w,q=self.f()
        for d in ('2027-02-29','2027-13-03'):
            p['claims'][1]['date']=d
            self.assertEqual(compose(p,witness_for_known_packet(p),**q)['result'],'hold')
    def test_matched_comparator(self):
        r=analyze()
        self.assertEqual(r['same_evidence_template'],{'private_fact_draft':4,'hold':7})
        self.assertEqual(r['proof_selected_variants'],{'private_fact_draft':28,'hold':49})
        self.assertFalse(r['violations'])

