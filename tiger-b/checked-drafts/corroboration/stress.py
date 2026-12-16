"""Exhaustive truth-table test over abstract binary conditions and typed source states."""
from collections import Counter
import itertools
import json
from corroborate import route
from examples import scenario, identity, set_allowed, mutate, repin_capture

def audit():
    outcomes=Counter(); errors=[]; total=0
    axes=itertools.product((False,True),repeat=5)
    for independent,fresh,registered,ask,asked in axes:
        for x,y in itertools.product(('allow','deny','pending','missing'),repeat=2):
            q,ss,m=scenario()
            for i,z in enumerate((x,y)):
                if z in ('allow','deny'): set_allowed(ss,m,i,z=='allow')
                elif z=='pending':
                    ss[f's{i}']['records'][0]['claim']={'kind':'pending'}
                    ss[f's{i}']['records'][0]['status']='pending'
                    repin_capture(ss,m,i)
                else: ss[f's{i}']=None
            if not independent: m=mutate(q,ss,m,'shared_dependency')
            if not fresh and ss['s1'] is not None: m=mutate(q,ss,m,'stale')
            m['clarification']['consequential']=ask
            m['clarification']['prior_ask']=asked
            if not registered: m=None
            hard=independent and fresh and registered and 'missing' not in (x,y)
            exact=x==y and x in ('allow','deny')
            expect=('private_fact_preview' if exact else 'ask_private_proposal' if ask and not asked else 'hold') if hard else 'hold'
            r=identity(q,ss,m,route)
            if r['route']!=expect or r['can_send'] or r['can_issue_question']:
                errors.append((independent,fresh,registered,ask,asked,x,y,expect,r))
            if expect=='private_fact_preview' and r['fact'][1]!=(x=='allow'):
                errors.append((x,y,'inverted polarity'))
            if (r['route']=='private_fact_preview')!=(r['preview'] is not None) or \
                    (r['route']=='ask_private_proposal')!=(r['question_proposal'] is not None):
                errors.append((x,y,'outputs conflict'))
            total+=1
            outcomes[r['route']]+=1
    return {'scope':'Exhaustive abstract synthetic worlds, not rates, users or independent field observations.',
            'tested_worlds':total,'routes':dict(outcomes),'counterexamples':errors}
if __name__=='__main__':
    r=audit()
    print(json.dumps(r,sort_keys=True,indent=2))
    if r['counterexamples']: raise SystemExit(1)

