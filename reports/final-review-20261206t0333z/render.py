"""Render the two native deliverables from the final review's normalized evidence.
Run from the repository root. This script does not fetch sources or change earlier reports.
"""
import json,datetime
from pathlib import Path
BASE=Path(__file__).resolve().parent
REPO=BASE.parent.parent
D=json.loads((BASE/'observations.json').read_text());A=json.loads((BASE/'audit.json').read_text());X=json.loads((BASE/'source-excerpts.json').read_text())
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
PERIOD='full-game-including-ot-shootout'
RULE='Full game incl. OT/SO; one shootout goal added to winner; no score-based push on half-goal lines; administrative voids governed by applicable book rules.'
DK='https://boothillcasino.com/wp-content/uploads/2026/10/KS-DKE-House-Rules-v13.0-EN-CLEAN-9.2.26.pdf'
MP='https://moneypuck.com/moneypuck/playerData/seasonSummary/2026/regular/'
DFO='https://www.dailyfaceoff.com/starting-goalies/2026-12-06'
LOG={v['key']:v for v in D['logs']}

def complement(x):return {'p':round(1-x['p'],6),'interval':[round(1-x['interval'][1],3),round(1-x['interval'][0],3)]}
def dec(a):
 a=float(a);return 1+a/100 if a>0 else 1+100/-a

def source(k,kind):return {'url':LOG[k]['url'],'fetchedAt':LOG[k]['fetchedAt'],'kind':kind}

def reason(e,kind,side,line):
 a,h=e['away'],e['home']
 if kind=='moneyline':
  return {'away':f'{a} can win outright in the audited goalie scenarios; its away-win probability is the complement of {h}, with rest and lineup uncertainty retained.',
          'home':f'{h} receives home advantage in the inherited model, offset by the audited opponent, goalie and fatigue scenarios; this is an outright-win forecast.'}[side]
 if kind=='puck-line':
  team=a if side=='away' else h
  return (f'{team} +1.5 wins on any outright win or a one-goal defeat, including OT/SO; the extra-goal cushion raises full-win probability relative to its moneyline.' if line>0 else
          f'{team} -1.5 needs a two-goal final margin; goalie and fatigue uncertainty and omitted empty-net effects make this less reliable than an outright win.')
 return (f'Over {line:g} is supported by the audited joint scoring distribution and the teams’ scoring/special-teams inputs; it needs at least {int(line)+1} settlement goals.' if side=='over' else
         f'Under {line:g} is supported by the lower-scoring goalie scenarios; it needs at most {int(line)} settlement goals and can fail after an extra OT/SO goal.')

FACTS={
1:('San Jose’s 70.8% penalty kill and the archived scoring scenarios support Over 5.5.', 'Pittsburgh is on a 24-hour turnaround, and no starter is confirmed in the checked goalie source.'),
2:('Nashville’s 90.1% penalty kill and the one-goal cushion support NSH +1.5.', 'Nashville has a 27-hour turnaround, while St. Louis goalie scenarios vary sharply between Hofer and Binnington.'),
3:('Ottawa’s 55.2% 5v5 xGF share supports retaining a +1.5 cushion rather than relying on its outright win.', 'Both teams face consecutive local-date games; Ottawa’s previous rest advantage was false and starters remain unconfirmed.'),
4:('Edmonton’s 29.8% power play and Chicago’s listed Bedard/Kane absences support Edmonton’s moneyline.', 'Edmonton’s 47.4% 5v5 xGF share and unconfirmed goalies weaken the forecast, and the conservative price edge is negative.'),
5:('Anaheim’s 3.80 goals for and against per game and 34.7% power play support Over 5.5.', 'Winnipeg played Vegas at 00:00 UTC today; the revised model is only a sensitivity audit and no current 5.5 price was observed.'),
6:('Seattle +1.5 adds one-goal-loss protection to a model that has only a narrow Seattle outright lean.', 'Buffalo has the stronger 5v5 share, Seattle’s Grubauer is on IR, and Kokko’s one-game sample creates substantial uncertainty.')}
COUNTER={
1:'ESPN lists only 2.59 goals per game for San Jose and 2.96 for Pittsburgh; low-scoring offenses can keep this below six despite weak penalty killing.',
2:'St. Louis has the home/rest advantage and higher 5v5 xGF share (49.6% versus 48.1%); a Hofer-led multi-goal home win defeats NSH +1.5.',
3:'Ottawa’s PP is only 11.4%, Ersson’s season GSAx is -4.90, and the corrected rest picture removes its former advantage; a two-goal defeat remains plausible.',
4:'Edmonton’s own 5v5 share is only 47.4% and Hyman is listed on IR; power-play/finishing regression can undermine the outright-win edge.',
5:'Anaheim’s 34.7% PP is a season sample that can regress, and different goalies change scoring rates; the model omits score effects and its season fit predates Winnipeg’s Vegas loss.',
6:'Buffalo has a 48.4% versus 44.8% 5v5 edge, while Seattle’s PK is only 67.5%; a multi-goal Buffalo win defeats the cushion.'}
DISPUTES=[
'D1 RESOLVED FACT, RESIDUAL MODEL GAP: official NHL schedule and completed boxscores show OTT–TBL and WPG–VGK at 2026-12-06T00:00:00Z. Ullmark played 60:00 for Ottawa; Daws started for Winnipeg. Reject Stage 1’s Ottawa two-days-off and Winnipeg three-days-off claims. Both Ottawa/Montreal and Winnipeg are treated as consecutive local-date games. The old ratings have not been refitted with those results.',
'D2 RESOLVED SIGN: archived output increases ANA ML from 0.544 with Dostal to 0.566 with Husso for the Skinner pairing. Stage 1’s claim that Husso reduces ANA by two points is reversed. This review uses numeric goalie effects, not that prose; NHL leaders also list Brossoit, so he is included as a sensitivity candidate, not a confirmed starter.',
'D3 REPAIRED SCENARIO: remove injured Grubauer from Seattle candidate goalies; include Kokko and an explicit small-sample stress. Include other goalies shown in refreshed ESPN/NHL lists, including Lyon, Martin and Brossoit, without asserting availability or confirmation. This widens uncertainty; missing GSAx for Martin is an explicitly assumed prior mean, not an observed zero.',
'D4 REPLACED SELECTIONS: Stage 1’s BUF runner-up and Stage 2’s SEA ML runner-up are superseded by a lower-bound-ranked SEA +1.5 primary and Over 5.5 alternative. For all events, compare supported market families by lower-bound full-win probability; do not force a moneyline or rank on apparent point EV.',
'D5 AGREEMENT WITH MARKETS REVIEW: no upward correction from the small supplied settled record, no asserted cross-game independence, no current value claim from historical prices or isolated best-book quotes. Final conservative-EV gate is stricter than point-EV tier tests.',
'D6 NEW IMPLEMENTATION FINDING: Stage 1 team-total code counts the entire 2–2 tie cell whenever its OT share is nonzero, rather than weighting by that share. Its displayed team-total probabilities are not usable without repair/revalidation; team totals are excluded here. The final audit independently enumerates 0–30 regulation goals per team, normalizes the tiny tail and adds one goal for tied regulation scores.',
'D7 PRICE AND RANK UPDATE: current complete DraftKings pairs are available via ESPN and corroborated by Oddy. OTT is now +105/MTL -125, not Stage 2’s +100/-120. EDM -205/CHI +170 is a new DraftKings snapshot; it does not revise or splice Stage 2’s FanDuel observation. The final slate ranking follows lower bounds, unlike both earlier rankings.'
]

def mkmarket(e,est,kind,line=None):
 q=e['quote'];i=e['number'];mid=f'e{i}-'+({'moneyline':'ml','puck-line':'pl','total':f'total-{line}'}[kind])
 if kind=='moneyline':
  specs=[('away',complement(est['home_ml']),None),('home',est['home_ml'],None)]
 elif kind=='puck-line':
  al=float(q['puckline']['away']['line']);hl=-al
  # Use canonical probability for the minus side, complement for the plus side.
  ae=est['away_minus1.5'] if al<0 else complement(est['home_minus1.5'])
  he=complement(ae)
  specs=[('away',ae,al),('home',he,hl)]
 else:specs=[('over',est[f'over{line:g}'],line),('under',complement(est[f'over{line:g}']),line)]
 outcomes=[]
 for side,p,l in specs:
  label=((e['away'] if side=='away' else e['home'])+(f' {l:+g}' if kind=='puck-line' else ' ML')) if kind!='total' else side.title()+f' {line:g}'
  o={'id':side,'label':label,'p':p['p'],'interval':p['interval'],'why':reason(e,kind,side,l),'line':l,
     'settle':{'win':p['p'],'push':0,'halfWin':0,'halfLoss':0,'loss':round(1-p['p'],6)}}
  price=None
  if kind=='moneyline':price=dec(q['moneyline'][side])
  elif kind=='puck-line':price=dec(q['puckline'][side]['odds'])
  elif line==float(q['total']['over']['line'][1:]):price=dec(q['total'][side]['odds'])
  if price is not None:
   o['price']={'decimal':price,'book':'DraftKings','observedAt':q['observedAt'],'url':q['url']}
   o['priceProvenance']='Published via ESPN; complete same-book pair corroborated by Oddy at 03:34:29Z (page as-of 03:31Z). Bookmaker update time not observed; direct execution/limits/local slip unverified.'
  elif i==1 and kind=='total' and line==5.5:
   price=1.47 if side=='over' else 2.55
   o['price']={'decimal':price,'book':'Stake','observedAt':X['stakeObservedAt'],'url':X['stakeQuoteSource']}
   o['priceProvenance']='Direct public bookmaker display; explicit Incl. Overtime and Penalties label. Bookmaker update time not observed; user eligibility/execution unverified.'
  if price is not None:
   o['breakEven']=1/price;o['ev']=p['p']*price-1;o['conservativeEv']=p['interval'][0]*price-1
   o['evInterval']=[v*price-1 for v in p['interval']]
  else:o.update({'priceStatus':'not observed','breakEven':None,'ev':None,'conservativeEv':None,'evInterval':None})
  outcomes.append(o)
 if all('price' in o for o in outcomes):
  margin=sum(o['breakEven'] for o in outcomes)
  for o in outcomes:o['marginFreeProbability']=o['breakEven']/margin
  comparison={'method':'proportional normalization of complete same-book same-snapshot two-way pair','impliedSum':margin,'overround':margin-1,'outcomes':{o['id']:o['marginFreeProbability'] for o in outcomes},'warning':'Market-derived probabilities, not true win probabilities; do not combine books or timestamps.'}
 else:comparison=None
 return {'id':mid,'kind':kind,'label':{'moneyline':'Moneyline','puck-line':'Puck line','total':'Total goals'}[kind],
 'line':1.5 if kind=='puck-line' else line,'unit':'goals' if kind!='moneyline' else 'win','period':PERIOD,'settlement':RULE,
 'outcomes':outcomes,'mostLikely':max(outcomes,key=lambda o:o['p'])['id'],'bestValue':None,'confidence':'LOW',
 'evidenceQuality':'LOW for probabilities: inherited uncalibrated fit plus explicitly judgmental sensitivity audit; fresh source observations do not repair the missing full fit.',
 'verdict':'probability-only' if comparison is None else 'no-pick','supporting':[FACTS[i][0]],'opposing':[COUNTER[i],FACTS[i][1]],
 'risks':['No confirmed starters in checked source.','Uncalibrated probability intervals; incomplete original ratings inputs.','No verified executable bet slip or customer jurisdiction.'],
 'sameBookComparison':comparison}

reports=[]
for e,audit in zip(D['events'],A['events']):
 i=e['number'];markets=[mkmarket(e,audit['estimates'],'moneyline'),mkmarket(e,audit['estimates'],'puck-line')]+[mkmarket(e,audit['estimates'],'total',line) for line in [5.5,6.5]]
 candidates=[(m,o) for m in markets for o in m['outcomes']]
 # Evidence rank breaks exact lower-bound ties; verified conservative value is the next tie-break.
 def rank(mo):
  m,o=mo;return (o['interval'][0],int('price' in o),o.get('conservativeEv') if o.get('conservativeEv') is not None else -1e9)
 candidates.sort(key=rank,reverse=True);pm,po=candidates[0]
 # A distinct alternative must come from another market family; a nested total line is not a distinct thesis.
 am,ao=next((m,o) for m,o in candidates[1:] if m['kind']!=pm['kind'])
 def ref(m,o,why):return {'marketId':m['id'],'outcomeId':o['id'],'tier':'no-bet','why':why,'selection':o['label'],'line':o['line'],'period':m['period'],'p':o['p'],'interval':o['interval']}
 primary=ref(pm,po,f'Highest lower-bound full-win probability ({po["interval"][0]:.3f}) among the supported common-market candidates; forecasting priority only. No verified positive conservative executable value.')
 alternative=ref(am,ao,f'Highest lower-bound full-win probability ({ao["interval"][0]:.3f}) in a different market family; distinct runner-up, not a combined ticket. '+ao['why']);alternative['rank']=1
 coverage=[]
 for m in markets:
  priced=all('price' in o for o in m['outcomes'])
  coverage.append({'market':m['label']+(f' {m["line"]:g}' if m['line'] is not None else ''),'status':'analysed',
    'reason':('Complete published pair observed; model/scenario audit performed; execution unverified.' if priced else 'Forecast analysed, but current paired price not observed. No EV/BET for this line.'),
    'url':m['outcomes'][0].get('price',{}).get('url',e['quote']['url'])})
 coverage.extend([{'market':'Team totals','status':'excluded','reason':'Inherited team-total implementation has a tie-weight bug; no validated replacement probability and verified paired quote.','url':'reports/model/pred.py'},
 {'market':'Player goals / assists / points / shots','status':'unavailable','reason':'No paired quote plus supported player-level distribution, usage and confirmed lineup established; not an assertion that books offer no props.','url':LOG['oddy_'+str(i)]['url']},
 {'market':'NHL BTTS','status':'excluded','reason':'Outside the requested priority markets; no selection.','url':e['quote']['url']},
 {'market':'Regulation three-way / whole or quarter lines','status':'excluded','reason':'Different settlement; no calibrated push/half-result distribution, so no EV/BET.','url':DK}])
 sources=[source('espn_'+str(i),'event identity, team statistics, injuries and published DraftKings quote'),source('landing_'+str(i),'official NHL identity/start and goalie season leaders; not confirmed starters'),source('nhl_schedule','official target schedule'),source('nhl_prior','official rest/schedule correction'),source('mp_teams','5v5 expected goals season CSV'),source('mp_goalies','GSAx season CSV'),source('goalies','dated projected starter status; 0 of 12 confirmed'),source('oddy_'+str(i),'complete same-book quote corroboration'),source('dk_rules','official Kansas house rules reference, hockey pp.114–116')]
 if i==1:sources += [source('stake_1','direct published 5.5 pair'),source('stake_rules','book-specific rules')]
 if i==3:sources.append(source('ott_previous','completed official boxscore confirms Ullmark prior-game start'))
 if i==5:sources.append(source('wpg_previous','completed official boxscore confirms Daws prior-game start'))
 reports.append({'schema':'imd-picks.report/5','reportId':f'nhl-espn-{e["espnId"]}-review-20261206t0333z','modelVersion':'final-review-sensitivity/1','createdAt':NOW,
 'event':{'id':'nhl:espn:'+e['espnId'],'sport':'NHL','name':e['name'],'start':e['start'],'participants':e['participants']},
 'markets':markets,'coverage':coverage,'primary':primary,'alternatives':[alternative],'eventVerdict':'NO BET','overallRisk':'HIGH','sources':sources,
 'agents':[{'role':'statistics specialist','model':'Claude Opus 5.5 (self-reported in accepted Stage 1 artifact)','participated':True,'summary':'Prior accepted Stage 1 artifact read; its run was not independently witnessed by this reviewer.'},
 {'role':'markets specialist','model':'GPT-6-based Codex (self-reported in accepted Stage 2 artifact)','participated':True,'summary':'Prior accepted Stage 2 artifact and paired-price evidence read; its run was not independently witnessed here.'},
 {'role':'final reviewer','model':'GPT-6-based Codex','participated':True,'summary':'This stage: inspected both handoffs and code, refreshed decisive public facts/quotes, audited scenarios and validated native deliverables. No subagents or independent certifier ran.'}],
 'timing':'pre-event','disclaimer':'Research forecasts only; no guaranteed outcomes/profits, no execution, no recommended stake. Probabilities and ranges are uncalibrated and conditional on normal game completion.',
 'facts':{'stats':e['stats'],'xgf5v5':e['xgf5v5'],'injuries':e['injuries'],'backToBack':e['back_to_back'],'goalies':{'awayCandidates':e['away_goalies'],'homeCandidates':e['home_goalies'],'confirmed':False,'statusSource':DFO}},
 'twoSentenceAssessment':' '.join(FACTS[i]),'disagreements':DISPUTES,'candidateRanking':[{'marketId':m['id'],'outcomeId':o['id'],'lowerBound':o['interval'][0]} for m,o in candidates],
 'probabilityStatus':'judgmental scenario forecast; not a refit, not calibrated, not a demonstrated coverage guarantee','cutoff':max(v['fetchedAt'] for v in D['logs'])})

bundle={'schema':'imd-picks.report/5','briefVersion':'imd-picks-brief/8.2.0','reports':reports}
# Write report.md before the JSON bundle, as requested.
md=['# IMD PICKS — final intelligence review','',f'Created {NOW}; evidence cutoff **{max(v["fetchedAt"] for v in D["logs"])}**, well before all six starts. **All six event verdicts: NO BET.** Six of the Tier 2 allowance of fourteen events are covered; the supplied 1.5 IMD payment is context, not independently verified. Research/prediction only; IMD PICKS handles presentation, translation and PDFs.','',
'## Review method and limits','',
'Both accepted specialist files — [statistics handoff](../reports/specialist-stats.md) and [markets handoff](../reports/specialist-markets.md) — and their saved code/output were reviewed without rewriting them. Three stage roles are recorded: the two prior roles are attributed to their accepted artifacts; only the final reviewer ran in this assignment. No new subagents, consensus panel, betting agent or external certification is claimed.','',
'The requested ranking is by **lower-bound full-win probability**, not by point probability or headline EV. Compare both outcomes of ML, the main ±1.5 puck line, and supported 5.5/6.5 totals; choose the highest lower bound. The runner-up is the highest lower-bound candidate from a **different market family**: a nested total at another line is not treated as a distinct alternative. An exact tie is broken by stronger evidence, then verified conservative value. This forecasts outcomes; it does not recommend stakes. Alternate lines without observed prices remain forecasts.','',
'Probability method: recover baseline goal means from the first rounded scenario per game in Stage 1’s saved output, retaining its opponent/season ratings and OT approximation. Undo its 4% fatigue factors, apply the corrected consecutive-game list, and stress the fatigue factor at 0%, 4% and 8%. Enumerate all named goalie candidates in refreshed ESPN/NHL lists except listed IR players; season-leader lists are not confirmed lineups. Use the handoff’s GSAx shrinkage with freshly retrieved MoneyPuck rows; add ±0.30 expected-goal stress for missing/one-game goalie samples. A missing goalie GSAx uses an assumed neutral prior, never an observed zero. Independently enumerate and normalize scores 0–30; add one settlement goal to regulation ties.','',
'Each range is the envelope of those scenarios plus **±0.08 on the 0–1 scale (eight percentage points)**, widened to include any expressly supplied inherited range. This 8-point allowance and the 0.30-goal stress are reviewer judgments, not fitted errors or empirical coverage guarantees. The descriptive centre equally weights goalie candidates at the 4% fatigue setting and zero additional stress, then moves up to 0.02 toward 0.5; it is not a distribution of starter likelihoods. Where inputs did not materially change and a shaded inherited estimate exists, retain it. Complement the other outcome. Rounded mean inputs, stale season snapshots, absent original ratings/schedule inputs and omitted score effects/empty nets prevent a trustworthy full refit. Rankings are provisional under these stated plausible scenarios, not robust to every possible lineup or model.','',
'Fresh retrieval does not mean all data include the latest completed game: official NHL goalie/record fields already include some results that the ESPN/MoneyPuck season aggregates do not. These feed differences are retained as uncertainty, never silently blended into a claimed current calibrated fit. Ottawa and Winnipeg’s missed fixtures are explicitly corrected in fatigue and scenario scope; the underlying season ratings remain inherited.','',
'For each observed price d, implied probability = 1/d; diagnostic EV = p×d−1 and conservative EV = interval lower bound×d−1. Complete same-book/snapshot pairs are normalized as (1/d)/Σ(1/d), with overround shown. This proportional no-vig method is descriptive, not a true-probability estimator. All EVs are **conditional arithmetic at published prices**, not executable returns. Retrieval UTC is shown separately from bookmaker update UTC, which was not observed. Oddy corroborates all current DraftKings pairs with a displayed as-of 03:31 UTC; no cross-book pair is constructed.','',
'**BET gate:** usable evidence, current verified price/availability/customer-applicable settlement and strictly positive conservative EV are all required. Then HIGH PROBABILITY requires p≥0.65 and point EV≥+1%; BEST VALUE requires p≥0.40 and point EV≥+3%; otherwise NO BET. No candidate is awarded either tier. A high probability, a high confidence label, low risk and positive value are separate concepts. Here confidence is LOW and overall risk HIGH throughout.','',
'**Calibration:** supplied settled main n=29, 75.9% hit versus 65.2% forecast; value 8 won/3 lost with 132 void/no-pick, 58.4% stated versus 72.7% hit; winner calls 47/69; Brier 0.222. These small selected samples do not justify an upward adjustment; void/no-pick is not a win/loss. They are used only to avoid calibration overreaction, never as evidence for these events.','',
'## Settlement and source verification','',
'Every forecast below is **full game including OT and shootout**, not regulation-only. A shootout adds exactly one goal to the winner and game total. +1.5 covers a win or one-goal defeat; −1.5 requires a two-goal final margin. Half-goal lines have no score-based push. Each displayed settle split is conditional on normal completion: win=p, halfWin=push=halfLoss=0, loss=1−p. Administrative voids are separate and not assigned fabricated probabilities.','',
'Primary rules checked before cutoff: DraftKings Kansas PDF, p.115: “All Hockey markets include overtime statistics for settlement purposes, unless:” followed by header/aggregate exceptions; the next paragraph adds one shootout goal to winner and total (except NCAA/ex-OT). Pages 114–115 distinguish interruption with more than five minutes remaining from five or fewer and can settle moneylines differently. This jurisdiction-specific reference does not verify a customer’s local slip. [DraftKings rules]('+DK+').','',
'Stake’s hockey rule states: “All markets (except period, overtime and penalty shootout markets) are considered for regular time only unless it is mentioned in the market.” Its #1 displayed market explicitly says “Total (Incl. Overtime and Penalties)”; its rules add one shootout goal and otherwise void undecided games not continued within 48 hours. [Stake rules](https://stake.com/policies/sportsbook). No blanket OT assumption is transferred between books.','',
'Whole/quarter/Asian/DNB markets are excluded: without win/halfWin/push/halfLoss/loss probabilities there is no EV/BET. Their required formula is win×(d−1)+halfWin×(d−1)/2−halfLoss/2−loss. No 6.5 forecast is priced from a 6.0 or 5.5 quote. Public pages were read without authentication or geo/paywall bypass. One unavailable PDF CLI was replaced by local stdlib extraction of the already downloaded public PDF; no account/runtime failure prevented delivery.','',
'## Recorded disagreements','']
md.extend('- '+v for v in DISPUTES)
md += ['', '## Event reports (brief order)', '']

def find(r,ref):
 m=next(m for m in r['markets'] if m['id']==ref['marketId']);return m,next(o for o in m['outcomes'] if o['id']==ref['outcomeId'])
def pct(v):return 'not calculated' if v is None else f'{v*100:+.4f}%'
def market_name(m):return m['label']+(f' {m["line"]:g}' if m['line'] is not None else '')
def price_text(o):
 if 'price' not in o:return 'odds/book/time **not observed**; EV not calculated'
 p=o['price'];return f'{p["decimal"]:.6f} at {p["book"]}, observed {p["observedAt"]}; implied {o["breakEven"]:.6f}; EV {pct(o["ev"])}, conservative EV {pct(o["conservativeEv"])}'
for r,e in zip(reports,D['events']):
 i=e['number'];pm,po=find(r,r['primary']);am,ao=find(r,r['alternatives'][0])
 md += [f'### {i}. {e["name"]}', '',f'Start **{e["start"]}** · ESPN {e["espnId"]} · NHL {e["nhlId"]}. Both official NHL and ESPN event identities/start times agree; comparison-site +10-minute times are not substituted.','',
 f'**Primary prediction** — **BEST PICK #1: {pm["label"]}, {po["label"]}, line {po["line"] if po["line"] is not None else "none"}, full game incl. OT/SO.** {price_text(po)}.','',
 f'**Alternative** — {am["label"]}, {ao["label"]}, line {ao["line"] if ao["line"] is not None else "none"}, full game incl. OT/SO; distinct runner-up from another market family. {r["alternatives"][0]["why"]} {price_text(ao)}.','',
 '**Tier** — NO BET (primary and alternative).','',
 f'**Probability** — primary {po["p"]:.6f}, interval [{po["interval"][0]:.3f}, {po["interval"][1]:.3f}]; alternative {ao["p"]:.6f}, interval [{ao["interval"][0]:.3f}, {ao["interval"][1]:.3f}]. These are probabilities on 0–1, not guarantees.','',
 '**Confidence** — LOW (forecast evidence/calibration); published-price observation is stronger than execution verification.','',
 '**Risks** — HIGH. Unconfirmed goalies, inherited/stale fitted ratings, subjective uncertainty allowances, and unverified customer-local executable availability/settlement.','',
 '**Why** — '+FACTS[i][0].rstrip('.')+f'; its lower-bound full-win probability {po["interval"][0]:.3f} beats the distinct alternative’s {ao["interval"][0]:.3f}. '+FACTS[i][1],'',
 '**Counter-evidence** — '+COUNTER[i]+' The opposite outcomes and their same-book margin-free prices are shown below; no model-market gap is treated as proof of value.','',
 '**Markets checked** — '+'; '.join(f'{c["market"]}: {c["status"]}, {c["reason"]} [{"source"}]({("../"+c["url"]) if c["url"].startswith("reports/") else c["url"]})' for c in r['coverage'])+'.','']
 # Directly quoted source data are not converted into invented natural-language quotations.
 rawfacts=X['facts'][i-1]['literalExcerpts']
 selected=rawfacts[:4]
 md += ['**Decisive source check** — ESPN literal data excerpts: '+'; '.join('`'+v+'`' for v in selected)+f'. These are source records, not prose quotations; team attribution follows the API’s team blocks. [API]({e["quote"]["url"]}), fetched {e["quote"]["observedAt"]}.','']
 goalies='; '.join(t+': '+', '.join(f'{g} '+(f'GSAx {next(v for v in D["goalies"] if v["name"]==g)["gsax"]:+.2f}' if any(v['name']==g for v in D['goalies']) else 'GSAx not observed (neutral prior + stress only)') for g in e[side+'_goalies']) for t,side in [(e['away'],'away'),(e['home'],'home')])
 md += [f'**Hockey inputs** — 5v5 xGF share {e["away"]} {e["xgf5v5"][e["away"]]*100:.1f}%, {e["home"]} {e["xgf5v5"][e["home"]]*100:.1f}%; '+ '; '.join(f'{t} PP {s["powerPlayPct"]}%, PK {s["penaltyKillPct"]}%' for t,s in e['stats'].items())+'. Consecutive-game teams: '+(', '.join(e['back_to_back']) or 'none identified')+'. '+goalies+'. Daily Faceoff explicitly displays “0 of 12 confirmed”; listed projections are not confirmations.','',
 '| Market | Selection | Period | Line | Unit | Settlement | Settle split | Swarm % | Book | Decimal | Observed UTC | Source | Confidence | Evidence | Verdict | Why | Implied | No-vig | EV | Conservative EV |',
 '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
 for m in r['markets']:
  for o in m['outcomes']:
   p=o.get('price',{});sett=o['settle'];s=f'W {sett["win"]:.6f}; HW 0; P 0; HL 0; L {sett["loss"]:.6f}'
   ev=o.get('ev');ln=o['line'];role='PRIMARY' if (m['id'],o['id'])==(pm['id'],po['id']) else ('ALTERNATIVE' if (m['id'],o['id'])==(am['id'],ao['id']) else 'comparison')
   cells=[market_name(m),o['label'], 'FG incl. OT/SO', 'none' if ln is None else f'{ln:+g}' if m['kind']=='puck-line' else f'{ln:g}',m['unit'],'OT/SO; +1 shootout goal; no score push',s,f'{o["p"]*100:.4f}% [{o["interval"][0]*100:.1f}, {o["interval"][1]*100:.1f}]',p.get('book','not observed'),f'{p["decimal"]:.6f}' if p else 'not observed',p.get('observedAt','not observed'),f'[quote]({p["url"]})' if p else 'not observed','LOW','Inherited model + dated refreshed facts; scenario audit','NO BET',role+': '+o['why'],f'{o["breakEven"]:.6f}' if ev is not None else 'not calculated',f'{o["marginFreeProbability"]:.6f}' if 'marginFreeProbability' in o else 'not calculated',pct(ev),pct(o.get('conservativeEv'))]
   md.append('| '+' | '.join(cells)+' |')
 md += ['', '**Complete same-book comparisons** — '+ '; '.join(market_name(m)+': '+(f'overround {m["sameBookComparison"]["overround"]*100:.4f}%; '+', '.join(f'{o["label"]} {o["marginFreeProbability"]*100:.4f}%' for o in m['outcomes']) if m['sameBookComparison'] else 'paired price not observed; no no-vig calculation') for m in r['markets'])+'.','',
 '**Price quote check** — '+(f'Stake’s explicit “Total (Incl. Overtime and Penalties)” table shows Over 5.5 “1.47” and Under 5.5 “2.55” at {X["stakeObservedAt"]}. ' if i==1 else '')+'ESPN’s exact DraftKings outcome values for this event: `'+json.dumps({'moneyline':e['quote']['moneyline'],'puckline':e['quote']['puckline'],'total':e['quote']['total']},separators=(',',':'))+'`. Oddy’s complete DraftKings rows independently match these values; all are published observations, not an executable ticket. Bookmaker update UTC: **not observed**. Current absent-line odds are **not observed**, not imported from the handoff’s historical snapshots.','',
 '**Sources** — '+'; '.join(f'[{s["kind"]}]({s["url"]}) (fetched {s["fetchedAt"]})' for s in r['sources'])+'.','',
 '**Verdict** — event: **NO BET**. '+('Primary current price not observed; no primary EV/BET. ' if 'price' not in po else f'Primary conservative EV {pct(po["conservativeEv"])}. ')+('Alternative current price not observed; no alternative EV/BET. ' if 'price' not in ao else f'Alternative conservative EV {pct(ao["conservativeEv"])}. ')+'No candidate clears the combined evidence, executable availability, conservative-EV and tier gates.','']

ranked=sorted(reports,key=lambda r:find(r,r['primary'])[1]['interval'][0],reverse=True)
md += ['## Summary','','Ranked by lower-bound full-win probability under the stated scenario envelope; this is **not** an executable-value ranking. Overall risk **HIGH**. All forecasts have LOW confidence; all verdicts/tier labels are NO BET. A high lower bound on +1.5 can outrank a stronger team’s outright win because these are different outcomes.','', '| Rank | Event | Primary | p [interval] | Distinct alternative | Main warning | Verdict |','|---|---|---|---|---|---|---|']
for n,r in enumerate(ranked,1):
 m,o=find(r,r['primary']);am,ao=find(r,r['alternatives'][0]);i=int(r['event']['id'].split(':')[-1])-401892870
 md += [f'| {n} | #{i} {r["event"]["name"]} | {o["label"]} | {o["p"]:.6f} [{o["interval"][0]:.3f}, {o["interval"][1]:.3f}] | {ao["label"]} | '+('Primary odds not observed; stale ratings' if 'price' not in o else 'Conservative price/evidence gate fails; starters unconfirmed')+' | NO BET |']
md += ['', 'Warnings: these intervals have no empirically demonstrated coverage; data-provider aggregates have mixed completion freshness; official starter/lineup confirmation is missing; prior-game fatigue corrections do not constitute a ratings refit. The 5.5 and 6.5 totals are separate events. Direct or secondary published prices do not prove geographic availability, limits, an accepted stake or customer-applicable rules. No strong-money/steam narrative is inferred from price changes. No stake is recommended.','',
'## Parlay','',
'**No parlay recommended.** +1.5 and a moneyline from the same game share the game result; −1.5 covering implies the corresponding ML wins. Over 5.5 and Over 6.5 are nested, so multiplying marginal probabilities is invalid. Sides, totals, team totals and player props share goalie, scoring and lineup drivers. Separate games may have weak direct outcome dependence, but shared model/calibration errors remain correlated; independence was not established. No joint distribution or executable same-book parlay price was observed. Never combine the displayed Stake/DraftKings prices or different timestamps into an executable ticket. Outcomes and profits are never guaranteed.','',
'## Provenance and checkpoints','',
'Draft report.md was written before final research. Research stopped after the final 03:39:50Z observations (well inside 60% of the 39-minute assignment); later work was offline audit, writing and validation, preserving more than 20% for validation/submission. Earlier accepted files were preserved. Reproducible normalized observations, literal source excerpts and the scenario audit are in `reports/final-review-20261206t0333z/`; only `artifacts/report.md` and `artifacts/report.json` are the required native outputs. No Git commits or betting transactions were made. A local consistency check does not independently certify the sources, model or forecasts.','']
(REPO/'artifacts').mkdir(exist_ok=True)
(REPO/'artifacts/report.md').write_text('\n'.join(md))
(REPO/'artifacts/report.json').write_text(json.dumps(bundle,indent=2,allow_nan=False)+'\n')
print('Created report.md and report.json',NOW)
for r in reports:
 print(r['event']['id'],r['primary']['selection'],r['primary']['p'],r['primary']['interval'],'/ alternative',r['alternatives'][0]['selection'])
