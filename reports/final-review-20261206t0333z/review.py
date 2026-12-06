"""Offline final-review sensitivity audit. No network, installations or betting execution.
Reads normalized source observations beside this file; emits audit.json beside this file.
The ratings fit is inherited, not reproduced. Scenario ranges are judgmental, not calibrated CIs.
"""
import json, math, itertools
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def evaluate(lh,la):
    # 31-point support leaves negligible Poisson tail at these rates. Normalize explicitly.
    ph=[math.exp(-lh)*lh**k/math.factorial(k) for k in range(31)]
    pa=[math.exp(-la)*la**k/math.factorial(k) for k in range(31)]
    z=sum(ph)*sum(pa)
    cells=[(i,j,ph[i]*pa[j]/z) for i in range(31) for j in range(31)]
    hw=sum(v for i,j,v in cells if i>j);aw=sum(v for i,j,v in cells if i<j)
    tie=sum(v for i,j,v in cells if i==j)
    ot=.5+.5*(hw/(hw+aw)-.5)  # inherited approximation; no regulation market selected
    out={'home_ml':hw+tie*ot,'home_minus1.5':sum(v for i,j,v in cells if i-j>=2),
         'away_minus1.5':sum(v for i,j,v in cells if j-i>=2)}
    out.update({'over'+str(l):sum(v for i,j,v in cells if i+j+(i==j)>l) for l in [5.5,6.5]})
    return out

def run():
    data=json.loads((ROOT/'observations.json').read_text())
    goalies={g['name']:g for g in data['goalies']}
    def gs(n):
        g=goalies.get(n)
        if not g:return 0.
        mins=g['minutes']
        return .5*g['gsax']/max(mins,1)*60*min(1,mins/1500)
    def tgs(team):
        g=[v for v in goalies.values() if v['team']==team]
        return .5*sum(v['gsax'] for v in g)/max(sum(v['minutes'] for v in g),1)*60
    results=[]
    for e in data['events']:
        # Back out original goalie adjustments from one rounded archived goal-rate pair.
        lh=e['archived_home_rate']+gs(e['archived_away_goalie'])-tgs(e['away'])
        la=e['archived_away_rate']+gs(e['archived_home_goalie'])-tgs(e['home'])
        for t in e['archived_back_to_back']:
            if t==e['home']:lh/=.96;la/=1.04
            else:la/=.96;lh/=1.04
        scenarios=[]
        for ga,gh in itertools.product(e['away_goalies'],e['home_goalies']):
            # Unknown/small-sample goalies receive an additional +/-0.30 goal stress.
            ua=(ga not in goalies or goalies[ga]['games']<=1)
            uh=(gh not in goalies or goalies[gh]['games']<=1)
            for fatigue in ([0.,.04,.08] if e['back_to_back'] else [.04]):
                for sa,sh in itertools.product([-.3,0.,.3] if ua else [0.],[-.3,0.,.3] if uh else [0.]):
                    h,a=lh,la
                    for t in e['back_to_back']:
                        if t==e['home']:h*=1-fatigue;a*=1+fatigue
                        else:a*=1-fatigue;h*=1+fatigue
                    h=max(.5,h-gs(ga)+tgs(e['away'])+sa)
                    a=max(.5,a-gs(gh)+tgs(e['home'])+sh)
                    p=evaluate(h,a)
                    scenarios.append({'awayGoalie':ga,'homeGoalie':gh,'fatigue':fatigue,
                                      'awayGoalieStress':sa,'homeGoalieStress':sh,'homeRate':h,'awayRate':a,'probabilities':p})
        central=[s for s in scenarios if s['fatigue']==.04 and s['awayGoalieStress']==0 and s['homeGoalieStress']==0]
        out={}
        for key in central[0]['probabilities']:
            # Equal-weight scenarios are only a descriptive centre, not starter probabilities.
            raw=sum(s['probabilities'][key] for s in central)/len(central)
            p=min(.5,raw+.02) if raw<.5 else max(.5,raw-.02)
            inherited=e.get('inherited',{}).get(key)
            if inherited and not e['material_input_change']:p=inherited[0]
            lo=max(0.,min(s['probabilities'][key] for s in scenarios)-.08)
            hi=min(1.,max(s['probabilities'][key] for s in scenarios)+.08)
            if inherited:lo=min(lo,inherited[1]);hi=max(hi,inherited[2])
            lo=min(lo,p);hi=max(hi,p)
            out[key]={'p':round(p,6),'interval':[math.floor(lo*1000)/1000,math.ceil(hi*1000)/1000],
                      'rawCentre':raw,'scenarioRange':[min(s['probabilities'][key] for s in scenarios),max(s['probabilities'][key] for s in scenarios)]}
        results.append({'event':e['number'],'baseRates':{'home':lh,'away':la},'estimates':out,'scenarios':scenarios})
    (ROOT/'audit.json').write_text(json.dumps({'method':'final-review-sensitivity/1','events':results},indent=2)+'\n')
    return results
if __name__=='__main__':
    for e in run():print(e['event'],{k:(v['p'],v['interval']) for k,v in e['estimates'].items()})
