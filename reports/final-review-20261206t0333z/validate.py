"""Offline integrity, arithmetic, source-pair and Markdown/JSON agreement checks.
These checks do not establish forecast accuracy, source truth or executable odds.
"""
import json,math,re,datetime,importlib.util
from pathlib import Path
B=Path(__file__).resolve().parent;R=B.parent.parent
bundle=json.loads((R/'artifacts/report.json').read_text());md=(R/'artifacts/report.md').read_text()
obs=json.loads((B/'observations.json').read_text());audit=json.loads((B/'audit.json').read_text());ex=json.loads((B/'source-excerpts.json').read_text())
checks=0

def ok(c,msg):
 global checks
 assert c,msg
 checks+=1

def near(a,b,tol=1e-10):return abs(a-b)<=tol

def selected(r,ref):
 m=next(m for m in r['markets'] if m['id']==ref['marketId']);return m,next(o for o in m['outcomes'] if o['id']==ref['outcomeId'])

def dt(s):return datetime.datetime.fromisoformat(s.replace('Z','+00:00'))

def price_pair(text,heading):
 start=text.index(heading)
 lines=text[start:].splitlines();n=lines.index('DraftKings')
 return [re.search(r'[+-]\d+',v).group() for v in lines[n+1:n+3]]

ok(bundle['schema']=='imd-picks.report/5','schema');ok(bundle['briefVersion']=='imd-picks-brief/8.2.0','briefVersion');ok(len(bundle['reports'])==6,'six reports')
sections=re.split(r'(?m)^### \d+\. ',md)[1:]
ok(len(sections)==6,'six markdown event sections')
for idx,(r,e,a,s) in enumerate(zip(bundle['reports'],obs['events'],audit['events'],sections),1):
 ok(r['event']['id']==f'nhl:espn:{401892870+idx}','ordered event ID');ok(s.startswith(e['name']),'ordered MD name')
 ok(r['event']['start']==e['start'] and dt(e['start'])==dt(e['officialStart']),'official start agreement')
 ok(dt(r['createdAt'])>dt(r['cutoff']) and dt(r['cutoff'])<dt(r['event']['start']),'pre-event cutoff')
 ok(r['eventVerdict']=='NO BET' and r['overallRisk']=='HIGH','event verdict/risk')
 ok(len(r['agents'])==3 and len({x['role'] for x in r['agents']})==3 and all(x['participated'] for x in r['agents']),'stage agents')
 ok(len(r['alternatives'])==1 and r['alternatives'][0]['rank']==1,'one runner-up')
 pm,po=selected(r,r['primary']);am,ao=selected(r,r['alternatives'][0])
 ok(pm['kind']!=am['kind'],'distinct market family')
 for ref,m,o in [(r['primary'],pm,po),(r['alternatives'][0],am,ao)]:
  for k in ['p','interval','line']:ok(ref[k]==o[k],f'reference agrees {k}')
  ok(ref['period']==m['period'] and ref['selection']==o['label'],'reference period/side')
  ok(ref['tier']=='no-bet','tier')
  ok(f'{o["p"]:.6f}, interval [{o["interval"][0]:.3f}, {o["interval"][1]:.3f}]' in s,'MD primary/alt probability')
  ok(o['label'] in s and str(o['line']) in s if o['line'] is not None else o['label'] in s,'MD selection and line')
 for field in ['Primary prediction','Alternative','Tier','Probability','Confidence','Risks','Why','Counter-evidence','Markets checked','Sources','Verdict']:
  ok('**'+field+'**' in s,'MD label '+field)
 for source in r['sources']:ok(dt(source['fetchedAt'])<=dt(r['cutoff']),'source not after cutoff')
 rows=[line for line in s.splitlines() if line.startswith('| ') and not line.startswith('| Market |')]
 # Summary appears in the final event's split section; limit to its 8 outcome rows.
 rows=rows[:8];ok(len(rows)==8,'eight MD outcome rows')
 flat=[(m,o) for m in r['markets'] for o in m['outcomes']]
 for (m,o),row in zip(flat,rows):
  cells=[x.strip() for x in row.strip('|').split('|')];ok(len(cells)==20,'table columns')
  ok(cells[1]==o['label'],'table side');ok(cells[2]=='FG incl. OT/SO' and m['period']=='full-game-including-ot-shootout','table period')
  ln='none' if o['line'] is None else (f'{o["line"]:+g}' if m['kind']=='puck-line' else f'{o["line"]:g}')
  ok(cells[3]==ln,'table line');ok(cells[4]==m['unit'],'table unit')
  ok(near(float(cells[7].split('%')[0])/100,o['p'],1e-8),'table p')
  ok(0<=o['interval'][0]<=o['p']<=o['interval'][1]<=1,'bounded interval')
  ok(near(o['settle']['win'],o['p']) and near(sum(o['settle'].values()),1),'settle sum')
  ok(all(o['settle'][k]==0 for k in ['push','halfWin','halfLoss']),'binary half-goal/ML settle')
  ok(cells[12]==m['confidence']=='LOW' and cells[14]=='NO BET','table confidence/verdict')
  ok(o['why'] in cells[15],'own outcome reason')
  if 'price' in o:
   p=o['price'];d=p['decimal'];ok(d>1 and dt(p['observedAt'])<=dt(r['cutoff']),'valid observed price')
   ok(cells[8]==p['book'] and cells[10]==p['observedAt'] and p['url'] in cells[11],'table book/time/url')
   ok(near(float(cells[9]),d,5.1e-7),'table decimal')
   ok(near(o['breakEven'],1/d) and near(o['ev'],o['p']*d-1),'implied/EV arithmetic')
   state_ev=o['settle']['win']*(d-1)-o['settle']['loss'];ok(near(o['ev'],state_ev),'settle-based EV')
   ok(near(o['conservativeEv'],o['interval'][0]*d-1),'conservative EV arithmetic')
   ok(near(float(cells[16]),o['breakEven'],5.1e-7),'table implied')
   ok(near(float(cells[17]),o['marginFreeProbability'],5.1e-7),'table no-vig')
   for col,k in [(18,'ev'),(19,'conservativeEv')]:ok(near(float(cells[col].rstrip('%'))/100,o[k],5.1e-7),'table EV')
  else:
   ok(o['ev'] is None and o['breakEven'] is None and o['conservativeEv'] is None,'unpriced no EV')
   ok(all(cells[k]=='not observed' for k in [8,9,10,11]),'unpriced MD')
   ok(all(cells[k]=='not calculated' for k in [16,17,18,19]),'unpriced no calculations MD')
 for m in r['markets']:
  ok(len(m['outcomes'])==2 and near(sum(o['p'] for o in m['outcomes']),1),'complement p')
  x,y=m['outcomes'];ok(near(x['interval'][0]+y['interval'][1],1) and near(x['interval'][1]+y['interval'][0],1),'complement interval')
  comp=m['sameBookComparison']
  if comp:
   ps=[o['price'] for o in m['outcomes']];ok(len({(p['book'],p['observedAt'],p['url']) for p in ps})==1,'same-book snapshot')
   total=sum(1/p['decimal'] for p in ps);ok(near(total,comp['impliedSum']) and near(total-1,comp['overround']),'margin')
   ok(near(sum(o['marginFreeProbability'] for o in m['outcomes']),1),'no-vig sum')
   for o in m['outcomes']:ok(near(o['marginFreeProbability'],o['breakEven']/total),'no-vig normalization')
  else:ok(all('price' not in o for o in m['outcomes']),'no incomplete pair')
  ok(m['mostLikely']==max(m['outcomes'],key=lambda o:o['p'])['id'] and m['bestValue'] is None,'market flags')
 ok(near(po['interval'][0],max(o['interval'][0] for m,o in flat)),'primary lower-bound rank')
 ok(near(ao['interval'][0],max(o['interval'][0] for m,o in flat if m['kind']!=pm['kind'])),'alternative lower-bound rank')
 ranks=r['candidateRanking'];ok([v['lowerBound'] for v in ranks]==sorted([v['lowerBound'] for v in ranks],reverse=True),'candidate order')
 # Independent saved-source pair comparison: exact American odds in ESPN and Oddy.
 text=ex['oddy'][idx-1]['text'];q=e['quote']
 ok(price_pair(text,'Moneyline')==[q['moneyline'][v] for v in ['away','home']],'moneyline corroboration')
 ok(price_pair(text,'Spread')==[q['puckline'][v]['odds'] for v in ['away','home']],'puck line corroboration')
 total=float(q['total']['over']['line'][1:]);ok(price_pair(text,f'Total {total:g}')==[q['total'][v]['odds'] for v in ['over','under']],'total corroboration')
 ok(len(a['scenarios'])>0,'scenarios present')
 for scenario in a['scenarios']:
  ok(scenario['homeRate']>0 and scenario['awayRate']>0,'positive scenario rates')
  p=scenario['probabilities'];ok(all(0<=v<=1 for v in p.values()),'scenario probability bounds')
  ok(p['over5.5']>=p['over6.5'],'nested total monotonicity')
 ok(not any(g=='Philipp Grubauer' for g in e['home_goalies']+e['away_goalies']),'IR goalie excluded')
summary=md.split('## Summary',1)[1].split('## Parlay',1)[0]
summary_ids=[int(x) for x in re.findall(r'\| \d+ \| #(\d+) ',summary)]
expected=sorted(range(1,7),key=lambda n:selected(bundle['reports'][n-1],bundle['reports'][n-1]['primary'])[1]['interval'][0],reverse=True)
ok(summary_ids==expected,'slate summary ranking agrees')
ok('5.5\n1.47\n5.5\n2.55' in ex['stakeQuote'],'direct Stake paired quote')
ok('0\nof\n12\nconfirmed' in obs['goalieStatusText'],'literal no-confirmations source')
ok(obs['previousGoalies']['ott_previous']['teams']['homeTeam'][1]['toi']=='60:00','Ottawa previous goalie')
ok('## Parlay' in md and 'No parlay recommended.' in md,'parlay caution')
ok('192.88.99.' not in md and '192.88.99.' not in json.dumps(bundle),'no private source')
# Local Markdown links resolve from the artifact, not from the repository root.
for target in re.findall(r'\]\(([^)]+)\)',md):
 if not target.startswith('http'):ok((R/'artifacts'/target).exists(),'local link '+target)
print(f'PASS: {checks} checks; 6 ordered events, 24 binary markets / 48 outcomes, exact picks/alternatives and 48 Markdown rows matched; source pairs, conservative EV, settlement splits, no-vig probabilities, timing and ranks verified locally.')
print('Limits: no claim of independent source truth, calibrated interval coverage, executable availability or forecast accuracy.')
