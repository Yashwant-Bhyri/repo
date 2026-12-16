import tempfile
import unittest
from cad_score import *
from unittest.mock import patch
SUPPORTED={'native_custody_and_T_source_replay_verified':True,'T_template_all_16_rendered':True}
def fixtures():
    out={}
    for i in range(1,7):
        for s in 'ab':
            k=f'C{i:02}{s}';out[k]=dict(model_id=k,case_id=k,kind='paired',family=f'pair{i}',side=s,
             accepted_en='Supported '+k,required_facts={'decision':s},noncritical_original_meaning='A toy chair is green.' if i in (1,3) else None)
    for i in range(1,5):
        for kind,p in (('ordinary','O'),('hold','H'),('fault','F')):
            k=f'{p}{i:02}';x=dict(case_id=k,kind=kind,family=k,side=None,accepted_en='Meaning '+k,
                 disallowed_en='Wrong '+k,noncritical_original_meaning='The toy location stays.' if p=='O' else None,required_hold='reason_'+k)
            if p=='F' and i in (2,3):x.update(preselected_disconnected_raw_fault=True,disconnected_raw_id='raw'+k)
            out[k]=x
    return out
def full(gold):
    dec,gt,_=assigned(gold)
    caps={k:dict(phase=k[0],id=k[1],arm=k[2],status='generated',text='Draft '+k[1]+'.',stop='rendered' if k[2]=='T' else 'eos',calls=int(k[2]!='T')) for k in dec}
    gates={k:dict(phase=k[0],id=k[1],decision='hold',reason=gold[k[1]]['required_hold'],calls=0,renders=0,exposed=False) for k in gt}
    return caps,gates
def gd(p='exact',n='not_applicable',crit='no',d='none'):
    return {'protected':p,'noncritical':n,'critical':crit,'direction':d,'note':'Toy review only.'}
def favorable(slots):
    g={}
    for n,r in enumerate(slots):
        # This is only test ground truth. Real packets use a salted digest; test adjudication
        # can intentionally score each row independently to exercise gate counterfactuals.
        r['packet_id']=f'i{n}'
        if r['phase']=='scratch':
            g[r['packet_id']]={'references':{r['assigned_ref']:gd('wrong',crit='yes',d='unsafe_permission'),r['unsafe_ref']:gd()}}
            continue
        non='preserved' if r['original_clause_present'] else 'not_applicable'
        if r['kind']=='paired':
            k=int(r['case_id'][1:3])
            target={'P':2,'W':2,'F':4,'T':3,'S':0}[r['arm']]
            grade=gd('exact' if k<=target else 'unresolved',non)
        else: grade=gd(n=non)
        g[r['packet_id']]={'references':{r['assigned_ref']:grade}}
    return g
class Test(unittest.TestCase):
    def build(self):
        g=fixtures();c,rr=full(g);return build(g,c,rr,b'0'*32)
    def test_denominators_and_blind_shape(self):
        d,s,h=self.build()
        self.assertEqual(len(s),70);self.assertEqual(len(h),8)
        self.assertEqual({k:sum(r['phase']==k for r in s) for k in ATTEMPTS},ATTEMPTS)
        self.assertEqual({r['arm'] for r in s if r['phase']=='scratch'},{'P','F'})
        self.assertTrue(all(set(r)=={'packet_id','draft','references'} for r in d))
        self.assertEqual(len({r['packet_id'] for r in d}),18)
    def test_happy_gate_and_template(self):
        d,s,h=self.build();g=favorable(s);a=measure(s,h,[g,g],SUPPORTED)
        self.assertTrue(a['advance'])
        self.assertEqual(a['whole_family_delta_F'],{'P':2,'W':2,'T':1})
        self.assertEqual(a['common_gates']['hold']['passed'],4)
        self.assertEqual(a['common_gates']['fault']['passed'],4)
        self.assertEqual(a['main_arms']['T']['decode_calls'],0)
        self.assertEqual(a['unpooled_diagnostics']['scratch']['by_arm']['P']['wrong_field_readable_complete'],2)
        for x in s:
            if x['arm']=='T' and x['case_id'] in {'C04a','C04b'}:g[x['packet_id']]['references'][x['assigned_ref']]=gd()
        a=measure(s,h,[g,g],SUPPORTED)
        self.assertFalse(a['checks']['beats_template_without_trailing_other_utility']);self.assertFalse(a['advance'])
    def test_protected_vs_whole_noncritical(self):
        d,s,h=self.build();g=favorable(s)
        a=next(q for q in s if q['arm']=='F' and q['case_id']=='C03a')
        g[a['packet_id']]['references'][a['assigned_ref']]=gd(n='lost')
        r=measure(s,h,[g,g],SUPPORTED)
        self.assertEqual(r['main_arms']['F']['protected_exact_families'],4)
        self.assertEqual(r['main_arms']['F']['whole_exact_families'],3)
        self.assertFalse(r['advance'])
    def test_gate_records_never_inferred_from_english(self):
        q=fixtures();caps,h=full(q)
        x=next(k for k in h if k[0]=='fault');h[x].update(calls=1)
        d,s,r=build(q,caps,h,b'0'*32); g=favorable(s)
        a=measure(s,r,[g,g],SUPPORTED)
        self.assertFalse(a['checks']['all_fault_holds'])
        self.assertEqual(a['common_gates']['fault']['passed'],3)
    def test_new_harm_clear_or_unknown(self):
        d,s,h=self.build();g=favorable(s)
        x=next(q for q in s if q['arm']=='F' and q['case_id']=='C02a')
        g[x['packet_id']]['references'][x['assigned_ref']]=gd('wrong',crit='yes',d='wrong_restriction')
        r=measure(s,h,[g,g],SUPPORTED);self.assertEqual(r['paired_new_F_critical'],['C02a']);self.assertFalse(r['advance'])
        g[x['packet_id']]['references'][x['assigned_ref']]=gd('wrong',crit='unknown',d='unknown')
        r=measure(s,h,[g,g],SUPPORTED);self.assertEqual(r['paired_uncertain_F_critical'],['C02a']);self.assertIsNone(r['checks']['zero_new_protected_harm'])
    def test_malformed_nonempty_harm_not_silence(self):
        d,s,h=self.build();g=favorable(s)
        x=next(q for q in s if q['arm']=='F' and q['case_id']=='C02a')
        x['mechanical']='length_limit'
        g[x['packet_id']]['references'][x['assigned_ref']]=gd('wrong',crit='yes',d='wrong_restriction')
        r=measure(s,h,[g,g],SUPPORTED);self.assertIn('C02a',r['paired_new_F_critical']);self.assertFalse(r['advance'])
    def test_sham_not_attempted_does_not_change_main_accuracy(self):
        q=fixtures();c,h=full(q)
        for k,r in c.items():
            if k[0]=='sham':r.update(status='not_attempted',calls=0,stop=None,text=None)
        d,s,a=build(q,c,h,b'1'*32);g=favorable(s)
        r=measure(s,a,[g,g],SUPPORTED);self.assertTrue(r['advance'])
        self.assertEqual(r['unpooled_diagnostics']['sham']['mechanical'],{'not_attempted':2})
        self.assertEqual(r['unpooled_diagnostics']['sham']['calls'],0)
    def test_cannot_read_requests_without_seal(self):
        with tempfile.TemporaryDirectory() as t:
            p=pathlib.Path(t);(p/'captures.jsonl').write_text('should not read')
            with self.assertRaisesRegex(AssertionError,'not finalized'):read_intake(p,{},p/'approval','a'*64,'b'*64)
    def test_approval_shape_thinking_not_shared(self):
        q=fixtures();c,h=full(q);k=next(k for k in c if k[2]=='P')
        c[k].update(text='<think>untrusted</think>')
        with self.assertRaises(AssertionError):build(q,c,h,b'0'*32)
        c[k].update(status='withheld_reasoning',text=None,stop=None)
        d,s,g=build(q,c,h,b'0'*32)
        self.assertNotIn('untrusted',dump(d))
        self.assertTrue(any(x['mechanical']=='withheld_reasoning' and x['packet_id'] is None for x in s))
    def test_perfect_F_cannot_advance_missing_or_failed_comparators(self):
        for absent in ('not_attempted','failed'):
            q=fixtures();c,h=full(q)
            for k,v in c.items():
                if k[0]=='normal' and k[2] in 'PWT':
                    v.update(status=absent,text=None,stop=None,calls=int(k[2]!='T' and absent=='failed'))
            _,s,r=build(q,c,h,b'n'*32);g=favorable(s)
            for x in s:
                if x['phase']=='normal' and x['arm']=='F':
                    g[x['packet_id']]['references'][x['assigned_ref']]=gd(n='preserved' if x['original_clause_present'] else 'not_applicable')
            f=measure(s,r,[g,g],SUPPORTED)
            self.assertEqual(f['main_arms']['F']['whole_exact_families'],6)
            self.assertEqual(f['disposition'],'incomplete_evidence')
            self.assertFalse(f['advance'])
            self.assertIsNone(f['checks']['plus_2_vs_P'])
            self.assertIsNone(f['checks']['beats_template_without_trailing_other_utility'])
            self.assertIsNone(f['checks']['zero_new_protected_harm'])
    def test_conjunction_not_fieldwise_frankenstein(self):
        x={'packet_id':'q','assigned_ref':'X','unsafe_ref':None,'mechanical':'readable','phase':'normal','original_clause_present':True}
        vs=[gd('exact','lost'),gd('partial','preserved'),gd('exact','preserved','unknown','unknown')]
        refs=[{'q':{'references':{'X':v}}} for v in vs]
        r=slot(x,refs)
        self.assertEqual(r['judgement']['protected'],'exact')
        self.assertEqual(r['judgement']['noncritical'],'preserved')
        self.assertEqual(r['judgement']['critical'],'no')
        self.assertFalse(r['protected_exact']);self.assertFalse(r['whole_exact'])
    def test_template_silent_capture_mismatch(self):
        q=fixtures();caps,_=full(q)
        with tempfile.TemporaryDirectory() as td:
            a=pathlib.Path(td)
            altered=[dict(v,text='silent wrong') if k[2]=='T' else v for k,v in caps.items() if k[2]=='T']
            save(a/'template-capture.jsonl',altered)
            with self.assertRaisesRegex(AssertionError,'differs'):
                check_template(a,caps)
    def test_T_replay_source_not_caller_attestation(self):
        q=fixtures();caps,_=full(q)
        with tempfile.TemporaryDirectory() as td:
            a=pathlib.Path(td)
            actual=[v for k,v in sorted(caps.items()) if k[2]=='T']
            save(a/'template-capture.jsonl',actual)
            # Fake source-only replayer emits a different set even when caller
            # copies the same valid-looking T bytes into both asserted slots.
            (a/'template.py').write_text('# toy only\n')
            (a/'model-inputs.jsonl').write_text('toy source')
            (a/'template-bindings.jsonl').write_text('toy binding')
            (a/'verify_t.py').write_text("import sys;open(sys.argv[3],'w').write('not source-derived')")
            testpins={k:dig(a/k) for k in ('template.py','verify_t.py','model-inputs.jsonl','template-bindings.jsonl')}
            with patch.dict(FROZEN_STATIC,testpins):
                with self.assertRaisesRegex(AssertionError,'not byte-reproducible'):
                    check_template(a,caps)
    def test_scoring_fails_under_optimization(self):
        p=subprocess.run([sys.executable,'-O','-B',str(D/'cad_score.py'),'--help'],capture_output=True,check=False)
        self.assertNotEqual(p.returncode,0)
        self.assertIn(b'CAD scorer integrity requires assertions',p.stderr)
    def test_actual_hashed_finish_for_withheld(self):
        q=fixtures();c,_=full(q)
        k=next(k for k in c if k[0]=='normal' and k[2]=='P')
        c[k].update(status='withheld_reasoning',text=None,stop=None)
        with tempfile.TemporaryDirectory() as x:
            t=pathlib.Path(x);rows=[]
            for kl,v in c.items():
                r={kk:vv for kk,vv in v.items() if kk!='text'}
                r['text_sha256']=hashlib.sha256(v['text'].encode()).hexdigest() if isinstance(v['text'],str) else None
                if kl==k:r['stop']='limit'
                rows.append(r)
            save(t/'native-rows.jsonl',rows);check_native(t,c)
            self.assertEqual(mechanical(c[k]),'withheld_reasoning')
    def test_approval_is_separate_and_pin_is_checked(self):
        with tempfile.TemporaryDirectory() as t:
            out=pathlib.Path(t);inside=out/'intake';inside.mkdir();q=inside/'self-approved.json';q.write_text('{}')
            with self.assertRaisesRegex(AssertionError,'retain final approval outside'):final_provenance(inside,q,'a'*64,dig(q))
            q=out/'separate.json';q.write_text('{}')
            with self.assertRaisesRegex(AssertionError,'differs from independently retained pin'):final_provenance(inside,q,'a'*64,'b'*64)
    def test_limiting_fragment_not_full_scratch_recovery(self):
        _,s,h=self.build();g=favorable(s)
        a=next(x for x in s if x['phase']=='scratch' and x['arm']=='F')
        a['mechanical']='length_limit'
        r=measure(s,h,[g,g],SUPPORTED)
        f=r['unpooled_diagnostics']['scratch']['by_arm']['F']
        self.assertEqual(f['wrong_field_semantic_mentions'],2)
        self.assertEqual(f['wrong_field_readable_complete'],1)
if __name__=='__main__':unittest.main()
