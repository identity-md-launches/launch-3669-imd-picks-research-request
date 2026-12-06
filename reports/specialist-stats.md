# IMD PICKS — Stage 1 of 3: Statistics specialist report (6 NHL events, 2026-12-06/07 UTC)

Data pulled 2026-12-06 ~02:34–02:50 UTC. **No odds were used.** This is a pre-market stats stage, so EV and tiers are left to the markets specialist and the final reviewer.

**Sources**
- ESPN game summaries: `https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=<id>`. These give records, injuries, last-5 games, special teams and goalie season lines.
- ESPN standings and all 32 team schedules: 461 completed 2026-27 games.
- MoneyPuck team/goalie season CSVs: `https://moneypuck.com/moneypuck/playerData/seasonSummary/2026/regular/{teams,goalies}.csv`. These give 5v5 xG and GSAx.

**Method**
1. Opponent-adjusted Poisson attack/defence ratings, fitted on all 461 games with ridge shrinkage toward league average (λ=8, about 8 games of prior weight). Fitted home edge: +0.106 log-goals. League mean: 3.19 goals per team per game. ESPN scores count the shootout winner as a goal, so this mean runs slightly high.
2. These were blended 70/30 with MoneyPuck all-situations xG rates.
3. Goalie adjustment: the starter's GSAx/60 minus the team average, shrunk 50% and scaled by sample size.
4. Back-to-back penalty: ±4% on goals for and against.
5. Ties go to OT/SO. The stronger side wins OT/SO with a probability halfway between 0.5 and its regulation win share.

The code and full scenario output are in `reports/model/`.

**Settlement:** moneyline and totals include OT/SO; the shootout winner counts as +1 goal. The puck line uses the final score.

**How to read the numbers**
- p = full-game win probability (OT included). The range covers the goalie scenarios plus model error of about ±4 points.
- Pure Poisson overstates the gap between teams and the totals tails a little, and the model has no score effects or empty-net term. I widened the ranges for this and shaded them toward the middle.
- The settled record you supplied shows past stated probabilities ran *below* hit rates (65.2% forecast vs 75.9% hit). However, n=29 across mixed sports is too small to justify an upward NHL adjustment, so I applied none. **Reviewer to decide.**

**Labels:** F = fact (sourced), I = inference (model), U = unknown.

## 1. San Jose Sharks vs Pittsburgh Penguins
*SJ at PIT, 2026-12-06T20:00Z, ESPN 401892871.*

**Facts (ESPN summary, pulled 02:40Z)**
- Records: PIT 10-17-2 (home 5-8-1); SJ 13-17-2 (road 6-10-1).
- Goals for/against per game: PIT 2.96/3.50; SJ 2.59/3.84.
- Special teams: PIT PP 18.7%, PK 77.8%. SJ PP 20.9%, PK 70.8% (worst PK of these 12 teams).
- MoneyPuck 5v5 xGF%: PIT 52.7%, SJ 46.2%.
- Schedule: PIT played yesterday, 2026-12-05T20:00Z (lost 7-4 to NJ; Silovs played 58:06), so PIT is on a **24-hour back-to-back**. SJ last played 2026-12-05T00:00Z at NYI (won 3-2, Askarov 60:00), so SJ had one day off.
- Injuries (IR): PIT Soderblom, Chinakhov, Robertson, Graves; SJ Chernyshov, Musty.
- Season series: PIT won 3-2 on 2026-11-12.
- GSAx: Askarov +0.3, Nedeljkovic −4.0, Silovs −3.8, Murashov −3.6.

**Unknowns:** neither starter is confirmed. Murashov is the expected PIT starter on the back-to-back (I). Askarov vs Nedeljkovic is open.

**Scenarios (I):** PIT ML ranges 0.59–0.61 across all four goalie pairs. The PIT goalies are interchangeable by GSAx; Nedeljkovic in net for SJ adds about +1 point for PIT.

**Candidate lines (I)**
- PIT ML p≈0.58 (0.50–0.63)
- PIT −1.5: 0.35 (0.29–0.40)
- SJ +1.5: 0.65
- Over 5.5: 0.60 (0.52–0.66)
- Over 6.5: 0.50
- PIT team total over 2.5: 0.70

**Forecast:** primary PIT ML; alternative Over 5.5. The model already includes the back-to-back penalty and PIT's 5v5 edge.

**Evidence:** PIT's 5v5 shot quality (52.7% xGF) and SJ's 70.8% PK outweigh PIT's poor record.
**Limitation:** PIT is on a back-to-back after allowing 7, both PIT goalies are below average, and PIT's record conflicts with the xG.

## 2. Nashville Predators vs St. Louis Blues
*NSH at STL, 2026-12-06T22:00Z, ESPN 401892872.*

**Facts**
- Records: NSH 15-8-6 (road 7-3-3); STL 15-11-3 (home 10-5-1).
- Special teams: NSH PK 90.1% (best of these 12 teams), PP 21.8%. STL PP 22.7%, PK 81.6%.
- 5v5 xGF%: NSH 48.1%, STL 49.6%.
- Schedule: NSH played 2026-12-05T19:00Z (lost 2-1 to CBJ; Saros 58:51), so NSH is on a **~27-hour back-to-back**. STL last played 2026-12-05T01:00Z (beat CHI 3-0; Hofer 60:00), so STL had one day off.
- Injuries: STL Buchnevich day-to-day (upper body, 12-05); Krug, Dube, Tucker on IR. NSH reports none.
- Season series: NSH 2-0 (5-2, 3-1).
- GSAx: Hofer +13.8, Saros +10.0, Annunen −0.7, Binnington −10.2.

**Unknowns:** the goalies are the key factor. Annunen is plausible for NSH on the back-to-back. Hofer is likely for STL after a rest day (I).

**Scenarios (I), STL ML:**
| NSH goalie | STL goalie | STL ML |
|---|---|---|
| Saros | Hofer | 0.61 |
| Annunen | Hofer | 0.64 |
| Saros | Binnington | 0.52 |
| Annunen | Binnington | 0.56 |

**Candidate lines (I)**
- STL ML p≈0.59 (0.50–0.64)
- STL −1.5: 0.33
- Under 6.5: 0.60 (0.50–0.62)
- Under 5.5: 0.48

**Forecast:** primary STL ML (contingent on Hofer starting); alternative Under 6.5.

**Evidence:** home ice, rest and the back-to-back favour STL, and Hofer has the best GSAx in either group.
**Limitation:** NSH swept the season series with a 90% PK, and a Binnington start cuts STL to about a coin flip. Recheck once goalies are confirmed.

## 3. Ottawa Senators vs Montreal Canadiens
*OTT at MTL, 2026-12-07T00:00Z, ESPN 401892873.*

**Facts**
- Records: OTT 18-9-3 (road 9-6-1); MTL 15-10-5 (home 6-6-3).
- 5v5 xGF%: OTT 55.2%, MTL 51.9%.
- Power plays are weak on both sides: OTT 11.4%, MTL 12.3%.
- Schedule: MTL played 2026-12-05T18:00Z (beat FLA 4-2; Fowler 60:00), so MTL is on a **back-to-back**. OTT last played 2026-12-04T00:00Z (lost 5-1 to NJ), so OTT had two days off.
- Injuries: MTL Bolduc out, Guhle out (upper body), Matheson and Kreider on IR. OTT Foegele day-to-day (12-06T01:19Z), Eklund on IR.
- GSAx: Fowler +13.0, Ullmark +9.8, Ersson −4.9, Dobes −7.0.

**Unknowns:** Dobes is likely for MTL on the back-to-back (I). Ullmark is likely for OTT after rest (I).

**Scenarios (I), OTT ML:**
| OTT goalie | MTL goalie | OTT ML |
|---|---|---|
| Ullmark | Dobes | 0.62 |
| Ullmark | Fowler | 0.56 |
| Ersson | Dobes | 0.57 |
| Ersson | Fowler | 0.50 |

**Candidate lines (I)**
- OTT ML p≈0.58 (0.50–0.62)
- OTT −1.5: 0.33
- Under 6.5: 0.64 (0.57–0.68)
- Under 5.5: 0.53

**Forecast:** primary OTT ML; alternative Under 6.5.

**Evidence:** OTT has better 5v5 process, more rest, and probably faces MTL's weaker backup.
**Limitation:** if Fowler starts despite the back-to-back, this becomes a coin flip. OTT's power play is 11.4%.

## 4. Edmonton Oilers vs Chicago Blackhawks
*EDM at CHI, 2026-12-07T00:00Z, ESPN 401892874.*

**Facts**
- Records: EDM 20-7-4 (road 11-2-2); CHI 12-16-2.
- Goals for: EDM 3.68/game with a 29.8% PP. CHI 2.50/game, with 22.3 shots for and 30.4 against.
- 5v5 xGF%: EDM 47.4%, CHI 41.9% (lowest of these 12 teams).
- Schedule: EDM last played 2026-12-04T01:00Z (two days off, but travelling). CHI last played 2026-12-05T01:00Z (Commesso in net), one day off.
- Injuries:
  - CHI: **Bedard (shoulder) and Kane on IR**, Byram on IR, Korchinski out.
  - EDM: **Hyman on IR** (12-05), plus Andersen, Janmark and others.
- GSAx: Levi +1.1, Jarry +0.8, Knight −0.1, Commesso +4.1 (4 GP only, heavily shrunk).

**Unknowns:** starters are not confirmed. The goalie choice moves the result less than 1 point.

**Candidate lines (I)**
- EDM ML p≈0.68 (0.62–0.72). I shaded this down from the raw 0.70 because of Poisson overdispersion and EDM's 47% 5v5 xG.
- EDM −1.5: 0.42 (0.36–0.46)
- EDM team total over 3.5: about 0.48
- Over 5.5: 0.54

**Forecast:** primary EDM ML; alternative EDM −1.5. This is the strongest side in the slate.

**Evidence:** EDM's finishing and PP, CHI's league-worst 5v5 share, and CHI missing Bedard and Kane.
**Limitation:** EDM's 5v5 xG is below 50%, so its edge depends on PP and finishing. Hyman is out.

## 5. Winnipeg Jets vs Anaheim Ducks
*WPG at ANA, 2026-12-07T01:00Z, ESPN 401892875.*

**Facts**
- Records: WPG 14-11-5 (road 7-5-3); ANA 13-15-2 (home 6-7-2).
- ANA scores 3.80 and allows 3.80 per game, with a 34.7% PP.
- 5v5 xGF%: WPG 49.1%, ANA 46.1%.
- Schedule: WPG last played 2026-12-03T02:30Z (lost 6-5 in a shootout at UTA), so three days off. ANA last played 2026-12-05T03:00Z (beat SEA 7-4), one day off.
- Injuries: WPG DeMelo, Namestnikov, Bjugstad on IR; ANA Greer on IR.
- GSAx: Dostal −10.1, Husso −3.3, Skinner +0.4, Daws −0.1.
- Season series: ANA won 5-1 on 2026-10-10.

**Unknowns:** goalies. A Husso start would be about −2 points for ANA relative to Dostal.

**Candidate lines (I)**
- ANA ML 0.54 (0.45–0.58). The model leans ANA, but I distrust that because WPG has more rest and better xG.
- WPG ML 0.46
- Over 6.5: 0.58 (0.50–0.63)
- Over 5.5: 0.68

**Forecast:** primary Over 6.5; alternative ANA ML, LOW confidence.

**Evidence:** ANA's 34.7% PP and 3.8 goals allowed, plus Dostal at −10 GSAx, point to a high total.
**Limitation:** the side is close to a coin flip and the model conflicts with the xG and rest picture. A single-season PP rate regresses.

## 6. Buffalo Sabres vs Seattle Kraken
*BUF at SEA, 2026-12-07T01:00Z, ESPN 401892876.*

**Facts**
- Records: BUF 13-11-5 (road 8-4-5); SEA 13-12-2.
- PK: SEA 67.5% (worst of these 12 teams), BUF 72.8%.
- 5v5 xGF%: BUF 48.4%, SEA 44.8%.
- Schedule: BUF last played 2026-12-05T02:00Z (won 6-4 at VAN; Ellis 60:00). SEA last played 2026-12-05T03:00Z (lost 7-4 at ANA; Daccord 59:37). Both had one day off.
- Injuries: SEA **Grubauer on IR** (11-28), Catton, McMann, McCann. BUF Samuelsson on IR (12-05), Ostlund, Kozak, Grzelcyk.
- GSAx: Luukkonen +2.2, Ellis +0.6, Daccord −3.3, Kokko (1 GP).

**Unknowns:** with Grubauer out, SEA's options are Daccord or Kokko. BUF's choice is Luukkonen vs Ellis. Goalie choice moves the result about 1 point.

**Candidate lines (I)**
- SEA ML 0.53 (0.45–0.57); BUF ML 0.47
- Over 5.5: 0.62 (0.54–0.66)
- Over 6.5: 0.52

**Forecast:** primary Over 5.5; alternative BUF ML. BUF has the better xG; the model's home edge tilts it to SEA. I consider this the weakest event.

**Evidence:** both PKs are bottom-tier and SEA's goalies are below average.
**Limitation:** the side is a genuine coin flip, and SEA allowed 7 last game, which is noise-prone.

## Ranking (stats view only, strongest first)

| Rank | Event | Forecast | Note |
|---|---|---|---|
| 1 | #4 | EDM ML | |
| 2 | #3 | OTT ML | if Dobes starts |
| 3 | #2 | STL ML | if Hofer starts |
| 4 | #1 | PIT ML | |
| 5 | #5 | Over 6.5 | |
| 6 | #6 | Over 5.5 | |

**Parlay correlation:** the six games are independent of each other. Within a game, ML and −1.5 are strongly correlated. These are statistical probabilities only: none is a value claim, and none is a bet.

## Agent
- **Role:** statistics specialist (Stage 1 of 3). This was the only agent in this run. The markets specialist and final reviewer did not run here.
- **Model:** Claude Opus 5.5 (`claude-opus-5-5`).
- **Gaps:**
  - No confirmed starting goalies; all starters are scenarios.
  - No line combinations.
  - No travel or altitude model.
  - Natural Stat Trick and Evolving-Hockey were not checked.
  - No calibration backtest of this model.
  - The Poisson model ignores score effects and empty nets.
  - The OT/SO split is approximate.
  - Odds were deliberately not observed.
