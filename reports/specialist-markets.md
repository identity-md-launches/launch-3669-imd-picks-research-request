# IMD PICKS — Stage 2 of 3: Markets specialist report

**Six NHL events, December 6–7, 2026 UTC. All six verdicts and tiers: NO BET.** Forecasts are retained below, but no executable value opportunity was verified. Edmonton is the strongest provisional forecast; its observed published price does not meet either value threshold. Ottawa and Winnipeg have material rest-input disputes. Seattle's apparent model edge requires investigation, not automatic promotion.

Research observations: **2026-12-06 03:22:30–03:26:23 UTC**. This is an observation window, not a claim that every bookmaker updated simultaneously. Tier 2 scope is six of the permitted fourteen events; the supplied payment of 1.5 IMD is context, not independently verified. Research only: presentation, translation and PDFs remain with IMD PICKS.

## Sources

- **Handoff:** [statistics specialist report](specialist-stats.md), dated December 6, approximately 02:34–02:50 UTC; [scenario output](model/pred.out) and [model code](model/pred.py). Team statistics, GSAx, injuries and forecasts below are attributed to that handoff, not independently refreshed facts.
- **New observations:** bookmaker and comparison pages linked beside each event. Paired quotes, provenance and calculations are recorded in [outcomes.json](markets-evidence-20261206/outcomes.json). `S1`–`S6` identify those snapshots; `S2h` is explicitly historical.
- **Primary settlement sources:** [Stake sportsbook rules](https://stake.com/policies/sportsbook), [DraftKings Kansas house rules, hockey pp. 114–116](https://boothillcasino.com/wp-content/uploads/2026/10/KS-DKE-House-Rules-v13.0-EN-CLEAN-9.2.26.pdf), and [FanDuel New Jersey rules, section 15](https://policies.fanduel.com/SB/NJ/2026-08-27T12-13-39.html). Jurisdiction-specific documents are identified, not assumed to govern every customer.

## Method

Reuse the handoff's shaded estimates, not its larger raw model probabilities. Compare each chosen market with its opposite at the **same named book, snapshot, line and full-game period**; never pair best prices from different books. A published two-sided table is evidence of a reported quote, not proof that a customer can execute it. For secondary tables, full-game period is inferred from the standard market category and the book rules; the individual slip was not inspected. Direct live availability, limits and the exact local bet-slip rules remain unverified. Missing prices are **not observed**, never zero or even-money substitutes.

For decimal odds `d`, raw implied probability is `1/d`, and diagnostic EV per unit stake is `p*d − 1`. EV ranges apply the endpoints of the probability range to the same price. Calculations use unrounded decimal odds; tables round for display. Complementary probabilities use `1−p`, with interval `[1−upper, 1−lower]`. These are model uncertainty ranges, not statistically validated confidence intervals. No independent fitting or calibration backtest ran here.

All table EVs are **published-price sensitivity calculations**, not executable expected returns. For events #3 and #5, even the probability inputs are disputed: their figures are archived conditional forecasts awaiting recalculation, and their displayed ranges may not contain the corrected probabilities. A positive arithmetic result cannot cure an invalid model input or missing market verification.

Probability measures the forecast likelihood; confidence measures evidence quality; risk describes uncertainty and potential loss; value compares probability with price. Even a high-probability selection can have negative EV. Confidence labels concern the forecasts; execution confidence is insufficient throughout. Opposite-side rows are comparisons, not extra recommendations.

**Decision gate:** first require sufficient evidence, verified price/availability/settlement and a usable probability. Then HIGH PROBABILITY requires `p ≥ 0.65` and EV `≥ +1%`; BEST VALUE requires `p ≥ 0.40` and EV `≥ +3%`; otherwise NO BET. Failed verification, negative EV or inadequate evidence overrides numerical qualification. Nothing below passes the gate.

**Calibration:** the supplied settled main record is n=29, 75.9% hits versus 65.2% forecasts; value results are 8 wins/3 losses with 132 void/no-pick entries, 58.4% mean forecasts versus 72.7% hits; winner calls are 47/69 and Brier is 0.222. These small, selected samples do not justify raising this slate's probabilities; void/no-pick entries are not wins or losses. No adjustment was applied, consistent with Stage 1. The record is not evidence about these teams.

## Settlement

The forecasts refer to **full games including overtime and shootout**, never regulation-only three-way markets. A shootout contributes one goal to the winning team's settlement score and the total. A −1.5 puck line needs a two-goal final margin; an overtime/shootout win alone cannot cover it. Half-goal totals have no score-based push.

- **Stake:** regulation is the default unless the market says otherwise; S1 explicitly includes overtime and penalties. Its hockey rules add one shootout goal and provide a 48-hour continuation rule for interrupted games, otherwise voiding undecided bets. This market-label check is essential. [Stake rules](https://stake.com/policies/sportsbook)
- **DraftKings:** the Kansas document includes overtime unless excluded in the header and adds one shootout goal for these NHL game markets. Interruption settlement distinguishes more than five regulation minutes remaining from five or fewer, and can treat moneylines differently. It is a rules reference, not confirmation of the jurisdiction or current bet slip behind secondary quotes. [DraftKings rules](https://boothillcasino.com/wp-content/uploads/2026/10/KS-DKE-House-Rules-v13.0-EN-CLEAN-9.2.26.pdf)
- **FanDuel:** the cited NJ rules include OT/shootout for ML, puck line and totals; a flat total landing exactly on its line pushes. They specify 55-minute/suspension provisions and voiding when a game does not begin on its scheduled local date. Player props exclude shootout statistics unless expressly stated. [FanDuel rules](https://policies.fanduel.com/SB/NJ/2026-08-27T12-13-39.html)

For the selected binary markets, conditional on normal completion, the state vector is `(win=p, halfWin=0, push=0, halfLoss=0, loss=1−p)`. Administrative voids are separate and have no estimated probability here. No DNB, Asian, whole- or quarter-line market is selected: Stage 1 supplied no calibrated five-state distribution. For any later such market, require all five probabilities and use `EV=win*(d−1)+halfWin*(d−1)/2−halfLoss/2−loss`; without them, no EV/BET. Do not transfer a 6.5 probability to a 6.0 line.

## 1. San Jose Sharks at Pittsburgh Penguins

**Start:** 2026-12-06T20:00Z · ESPN 401892871 (brief/handoff identity).

**Facts reused:** PIT/SJ 5v5 xGF 52.7%/46.2%; PP 18.7%/20.9%, PK 77.8%/70.8%; PIT back-to-back. Handoff GSAx: Askarov +0.3, Nedeljkovic −4.0, Silovs −3.8, Murashov −3.6. **Unknown:** neither starting goalie is confirmed in this research.

**Forecast:** PIT ML; distinct runner-up Over 5.5. **Evidence:** Pittsburgh's stronger 5v5 process and San Jose's weak penalty kill support the side and scoring hypotheses. **Limitation:** Pittsburgh's fatigue and uncertain goaltending leave a wide range, while both published prices are too short at the point estimates.

**Quote S1:** Stake bookmaker page, observed within the research window; bookmaker update UTC **not observed**. Both sides of each market came from one rendered snapshot, with OT/shootout explicit; earlier indexed/rendered prices differ and are not spliced in. [Quote page](https://stake.com/sports/ice-hockey/usa/nhl/1796587200000-pittsburgh-penguins-san-jose-sharks)

| Outcome / role | p (range) | Decimal odds | Implied 1/odds | Diagnostic EV (range) | Confidence; risk |
|---|---:|---:|---:|---:|---|
| PIT ML — primary | 0.58 (0.50–0.63) | 1.6900 | 59.17% | -1.98% (-15.50% to +6.47%) | MODERATE; HIGH |
| SJ ML — comparison only | 0.42 (0.37–0.50) | 2.1300 | 46.95% | -10.54% (-21.19% to +6.50%) | MODERATE; HIGH |
| Over 5.5 — runner-up | 0.60 (0.52–0.66) | 1.4700 | 68.03% | -11.80% (-23.56% to -2.98%) | LOW; HIGH |
| Under 5.5 — comparison only | 0.40 (0.34–0.48) | 2.5500 | 39.22% | +2.00% (-13.30% to +22.40%) | LOW; HIGH |

**Comparison and verdict:** moneyline loses less theoretical value than buying the lower total, but neither warrants a bet. Under 5.5's +2% point EV misses BEST VALUE and is highly uncertain; it is not substituted merely to force a selection. Puck lines, team totals and props do not offer a better verified alternative here. **NO BET.**

## 2. Nashville Predators at St. Louis Blues

**Start:** 2026-12-06T22:00Z · ESPN 401892872.

**Facts reused:** NSH/STL 5v5 xGF 48.1%/49.6%; PP 21.8%/22.7%, PK 90.1%/81.6%; NSH back-to-back. Handoff GSAx: Hofer +13.8 versus Binnington −10.2, Saros +10.0 versus Annunen −0.7. **Unknown:** starters; Hofer is a condition, not a confirmation.

**Forecast:** STL ML conditional on Hofer; runner-up Under 6.5. **Evidence:** Home ice, rest and Hofer's reported goaltending advantage support St. Louis, with Nashville's strong penalty kill supporting the under alternative. **Limitation:** The goalie scenarios move St. Louis from roughly 52% to 64%, and the 6.5 quote is historical.

**Quote S2:** DraftKings as reported by Oddy, **2026-12-06T03:10Z** (Dec 5 22:10 ET): STL −155 / NSH +130. **S2h:** the same source's older search-index snapshot, **2026-12-05T16:52Z**, showed Under 6.5 −130 / Over 6.5 +110; current 6.5 prices are **not observed**. The opened later page instead reports main total 5.5. Each pair stays within its own timestamp. [Quote and snapshot source](https://getoddy.com/nhl/games/predators-blues-2026-12-06)

| Outcome / role | p (range) | Decimal odds | Implied 1/odds | Diagnostic EV (range) | Confidence; risk |
|---|---:|---:|---:|---:|---|
| STL ML — primary | 0.59 (0.50–0.64) | 1.6452 | 60.78% | -2.94% (-17.74% to +5.29%) | LOW; HIGH |
| NSH ML — comparison only | 0.41 (0.36–0.50) | 2.3000 | 43.48% | -5.70% (-17.20% to +15.00%) | LOW; HIGH |
| Under 6.5 — runner-up | 0.60 (0.50–0.62) | 1.7692 | 56.52% | +6.15% (-11.54% to +9.69%) | LOW; HIGH |
| Over 6.5 — comparison only | 0.40 (0.38–0.50) | 2.1000 | 47.62% | -16.00% (-20.20% to +5.00%) | LOW; HIGH |

**Comparison and verdict:** the newer side price is negative EV. Historical Under 6.5 would numerically meet BEST VALUE, but has neither current price confirmation nor confirmed goalie support. Under 5.5 is a different outcome and cannot inherit its 60% forecast. **NO BET.**

## 3. Ottawa Senators at Montreal Canadiens

**Start:** 2026-12-07T00:00Z · ESPN 401892873.

**Facts reused:** OTT/MTL 5v5 xGF 55.2%/51.9%, PP 11.4%/12.3%; PK percentages were not supplied. GSAx: Ullmark +9.8, Ersson −4.9, Fowler +13.0, Dobes −7.0. **Disputed:** Ottawa's rest advantage; see D1. **Unknown:** target-game starters, updated fatigue and latest team statistics.

**Conditional forecasts retained:** OTT ML and Under 6.5, both requiring new probabilities. **Evidence:** The inherited 5v5 edge supports Ottawa, while both weak power plays support the under hypothesis. **Limitation:** The rest-input conflict invalidates the apparent large value edges until the model and goalie scenarios are updated.

**Quote S3:** DraftKings row in the StatsBench indexed comparison: OTT +100 / MTL −120, Under 6.5 −130 / Over 6.5 +110. Page update 17:49 ET, interpreted as **2026-12-05T22:49Z** from its Dec 5 article date; that date association is an inference, not a bookmaker timestamp. Full row was visible in search extraction; article opened separately. [Quote source](https://blog.statsbench.com/senators-vs-canadiens-prediction-props-2026-12-06/)

| Outcome / role | p (range) | Decimal odds | Implied 1/odds | Diagnostic EV (range) | Confidence; risk |
|---|---:|---:|---:|---:|---|
| OTT ML — primary | 0.58 (0.50–0.62) | 2.0000 | 50.00% | +16.00% (+0.00% to +24.00%) | LOW; HIGH |
| MTL ML — comparison only | 0.42 (0.38–0.50) | 1.8333 | 54.55% | -23.00% (-30.33% to -8.33%) | LOW; HIGH |
| Under 6.5 — runner-up | 0.64 (0.57–0.68) | 1.7692 | 56.52% | +13.23% (+0.85% to +20.31%) | LOW; HIGH |
| Over 6.5 — comparison only | 0.36 (0.32–0.43) | 2.1000 | 47.62% | -24.40% (-32.80% to -9.70%) | LOW; HIGH |

**Comparison and verdict:** the model favours Ottawa while this price pair favours Montreal; that is a reason to audit inputs before treating +16% as value. Both numerical edges are suspended. The source reports a DraftKings total change from 5.5 to 6.5, but lacks timed opening prices for both sides; movement is reported, not independently verified. **NO BET.**

## 4. Edmonton Oilers at Chicago Blackhawks

**Start:** 2026-12-07T00:00Z · ESPN 401892874.

**Facts reused:** EDM/CHI 5v5 xGF 47.4%/41.9%; EDM PP 29.8%, goals 3.68/game; CHI goals 2.50/game. Remaining PP/PK cells were not supplied. Handoff has Bedard and Kane on CHI IR, Hyman on EDM IR; GSAx Levi +1.1, Jarry +0.8, Knight −0.1, Commesso +4.1 in only four games. No back-to-back reported for either side. **Unknown:** confirmed starters and fresh injury verification.

**Forecast:** EDM ML; runner-up EDM −1.5. **Evidence:** Edmonton's scoring and power play, combined with Chicago's weak 5v5 share and reported absences, support the strongest side forecast. **Limitation:** Edmonton's own 5v5 share is below 50%, and the moneyline price absorbs nearly all its estimated advantage.

**Quote S4:** FanDuel row in StatsBench, update 17:35 ET interpreted as **2026-12-05T22:35Z** from the article date: EDM −210 / CHI +172; EDM −1.5 +128 / CHI +1.5 −158. [Quote source](https://blog.statsbench.com/oilers-vs-blackhawks-prediction-props-2026-12-06/) The [FanDuel Research search extract](https://www.fanduel.com/research/oilers-vs-blackhawks-prediction-nhl-odds-12-6-2026) corroborated these four prices, but its page open failed and a live sportsbook quote was not verified.

| Outcome / role | p (range) | Decimal odds | Implied 1/odds | Diagnostic EV (range) | Confidence; risk |
|---|---:|---:|---:|---:|---|
| EDM ML — primary | 0.68 (0.62–0.72) | 1.4762 | 67.74% | +0.38% (-8.48% to +6.29%) | MODERATE; MODERATE |
| CHI ML — comparison only | 0.32 (0.28–0.38) | 2.7200 | 36.76% | -12.96% (-23.84% to +3.36%) | MODERATE; HIGH |
| EDM -1.5 — runner-up | 0.42 (0.36–0.46) | 2.2800 | 43.86% | -4.24% (-17.92% to +4.88%) | LOW; HIGH |
| CHI +1.5 — comparison only | 0.58 (0.54–0.64) | 1.6329 | 61.24% | -5.29% (-11.82% to +4.51%) | LOW; HIGH |

**Comparison and verdict:** ML is preferable to the puck line for forecasting; the latter needs a two-goal margin and has negative point EV. A 68% forecast is not enough: +0.38% ML EV fails the +1% HIGH PROBABILITY threshold and the +3% BEST VALUE threshold. **NO BET.**

## 5. Winnipeg Jets at Anaheim Ducks

**Start:** 2026-12-07T01:00Z · ESPN 401892875.

**Facts reused:** WPG/ANA 5v5 xGF 49.1%/46.1%; ANA PP 34.7% and goals for/against both 3.80/game; other PP/PK percentages not supplied. GSAx Dostal −10.1, Husso −3.3, Skinner +0.4, Daws −0.1. **Disputed:** Winnipeg's rest claim and direction of goalie sensitivity, D1/D2. **Unknown:** starters and updated fatigue.

**Conditional forecasts retained:** Over 6.5; runner-up ANA ML. **Evidence:** Anaheim's reported scoring, goals conceded and special teams support a high-total hypothesis. **Limitation:** The rest-input dispute and inconsistent goalie explanation prevent trusting the displayed probabilities for value decisions.

**Quote S5:** DraftKings reported by Oddy, **2026-12-05T22:05Z** (17:05 ET): Over 6.5 −135 / Under 6.5 +114 and ANA −142 / WPG +120. Both pairs share one source timestamp. [Quote source](https://getoddy.com/nhl/games/jets-ducks-2026-12-06)

| Outcome / role | p (range) | Decimal odds | Implied 1/odds | Diagnostic EV (range) | Confidence; risk |
|---|---:|---:|---:|---:|---|
| Over 6.5 — primary | 0.58 (0.50–0.63) | 1.7407 | 57.45% | +0.96% (-12.96% to +9.67%) | LOW; HIGH |
| Under 6.5 — comparison only | 0.42 (0.37–0.50) | 2.1400 | 46.73% | -10.12% (-20.82% to +7.00%) | LOW; HIGH |
| ANA ML — runner-up | 0.54 (0.45–0.58) | 1.7042 | 58.68% | -7.97% (-23.31% to -1.15%) | LOW; HIGH |
| WPG ML — comparison only | 0.46 (0.42–0.55) | 2.2000 | 45.45% | +1.20% (-7.60% to +21.00%) | LOW; HIGH |

**Comparison and verdict:** Over 6.5 has only +0.96% diagnostic EV, fails the BEST VALUE threshold, and its p is below 0.65. ANA ML is negative even at the handoff interval's upper endpoint. Neither the higher p of a lower total nor a different book's isolated best quote establishes value. **NO BET.**

## 6. Buffalo Sabres at Seattle Kraken

**Start:** 2026-12-07T01:00Z · ESPN 401892876.

**Facts reused:** BUF/SEA 5v5 xGF 48.4%/44.8%, PK 72.8%/67.5%; PP percentages not supplied; both had a rest day. GSAx Luukkonen +2.2, Ellis +0.6, Daccord −3.3; Kokko has one appearance. The handoff lists Grubauer on IR. **Unknown:** starters and a corrected Seattle backup scenario (D3).

**Forecast:** Over 5.5; runner-up **SEA ML as a low-confidence model hypothesis**, replacing Stage 1's BUF alternative (D4). **Evidence:** Weak reported penalty kills support the total, while the inherited model's home advantage gives Seattle a narrow win lean. **Limitation:** No 5.5 price was observed, and Seattle's apparent value conflicts sharply with the market and rests on an unresolved goalie scenario.

**Quote S6:** DraftKings reported by Oddy, **2026-12-06T01:25Z** (Dec 5 20:25 ET): BUF −155 / SEA +130. **Both Over and Under 5.5: odds/book/quote UTC not observed; no quote URL.** The [checked page](https://getoddy.com/nhl/games/sabres-kraken-2026-12-06) showed 6.5 at −110/−110, which cannot price the 5.5 forecast.

| Outcome / role | p (range) | Decimal odds | Implied 1/odds | Diagnostic EV (range) | Confidence; risk |
|---|---:|---:|---:|---:|---|
| Over 5.5 — primary | 0.62 (0.54–0.66) | not observed | — | not calculated | LOW; HIGH |
| Under 5.5 — comparison only | 0.38 (0.34–0.46) | not observed | — | not calculated | LOW; HIGH |
| BUF ML — comparison only | 0.47 (0.43–0.55) | 1.6452 | 60.78% | -22.68% (-29.26% to -9.52%) | LOW; HIGH |
| SEA ML — runner-up | 0.53 (0.45–0.57) | 2.3000 | 43.48% | +21.90% (+3.50% to +31.10%) | LOW; HIGH |

**Comparison and verdict:** Seattle's +21.9% diagnostic edge is an audit flag, not a bet; a model that favours Seattle while the market favours Buffalo needs reconciled inputs. No alternative 6.5 total or player prop is promoted without its own supported probability range and verification. **NO BET.**

## Ranking (markets view, strongest provisional forecast first)

This ranks forecast support and readiness, **not executable returns**. Overall risk: **HIGH**; there is no recommended stake or parlay.

| Rank | Event | Primary / runner-up | Principal warning | Event tier |
|---|---|---|---|---|
| 1 | #4 EDM at CHI | EDM ML / EDM −1.5 | High p, inadequate price edge | NO BET |
| 2 | #1 SJ at PIT | PIT ML / Over 5.5 | Both selected outcomes negative EV | NO BET |
| 3 | #2 NSH at STL | STL ML / Under 6.5 | Goalies unresolved; alternative quote historical | NO BET |
| 4 | #6 BUF at SEA | Over 5.5 / SEA ML | Missing total price; model-market disagreement | NO BET |
| 5 | #5 WPG at ANA | Over 6.5 / ANA ML | Probability inputs disputed; recalculate | NO BET |
| 6 | #3 OTT at MTL | OTT ML / Under 6.5 | Large apparent edges rely on disputed inputs | NO BET |

No HIGH PROBABILITY or BEST VALUE designation is awarded. Arithmetic alone would flag historical #2 Under 6.5, both #3 candidates, and #6 SEA ML, but the evidence/availability gates fail. This is deliberately different from ranking on p alone.

**Parlay correlation:** Stage 1's assertion of independence across games is too strong. Separate games may have weak direct outcome dependence, but shared model/calibration errors can make all estimated edges wrong together. Within-game Edmonton ML and −1.5 are nested: covering implies winning, so multiplying their marginal probabilities is invalid. Side/total and team-total/player-prop legs also share scoring and lineup drivers. No joint distribution or executable parlay price was observed; no parlay is recommended. Prices from multiple books or timestamps never form an executable ticket. Neither outcomes nor profits are guaranteed.

## Disagreements and review handoff

**D1 — schedule/rest, material.** Ottawa's December 5 preview names Tampa Bay and Ullmark as starter. [Ottawa official preview](https://www.nhl.com/senators/news/topic/game-previews/senators-host-lightning-in-divisional-battle) Vegas lists Winnipeg on December 5 at 16:00 PST, equivalent to December 6 at 00:00 UTC. [Vegas official schedule](https://www.nhl.com/goldenknights/tickets/single-game-member) These conflict with Stage 1's rest premises for #3/#5. Inference: its last-completed-game extraction may have skipped intervening fixtures; cause is not proven. Rebuild schedules and fatigue/goalie scenarios before approving those probabilities. This check was triggered by market-page schedule conflicts, not a duplicate full statistics search.

**D2 — Anaheim goalie direction.** Stage 1 prose says Husso reduces ANA by about two points. Its saved output instead increases ANA from 0.544 with Dostal to 0.566 with Husso for the Skinner pairing. The prose sign is inconsistent; retain uncertainty and request correction from the final reviewer, not an invented new probability. [Scenario output](model/pred.out)

**D3 — Seattle backup mismatch.** The handoff discusses Kokko but its code enumerates Grubauer, whom its prose lists on IR. The claimed small goalie sensitivity is therefore not demonstrated for the stated available backup. No new Kokko adjustment was fabricated. [Model code](model/pred.py)

**D4 — alternative selection.** For #6, Stage 1 chose BUF despite p=0.47. This stage retains the total primary but uses the model's SEA p=0.53 as runner-up, solely as a hypothesis for review; BUF's reported price has −22.68% diagnostic EV. The change is not a consensus or final-review approval.

**D5 — confidence and independence.** No upward calibration correction; no claim of proven cross-game independence; no bookmaker-specific blanket settlement assumption. Existing model inputs (`ratings.json` and schedule files) are absent from the delivered model folder, so this stage did not claim to reproduce or rerun the fit. Team-total implementation and player usage would need review before promoting those markets.

## Market movement, availability and gaps

| Event | Observed movement evidence | What remains unanswered |
|---|---|---|
| #1 | Stake search/render snapshots differ; no bookmaker timestamps | Cannot establish opening price or chronology; do not call it steam |
| #2 | Oddy indexed 16:52Z ML NSH +124/STL −148 versus opened 03:10Z +130/−155; displayed total changes 6.5 to 5.5 | Reported snapshots, not authenticated book history; alternative-line display may differ |
| #3 | StatsBench reports DK 5.5 to 6.5 and unchanged ML | No opening UTC or full timed two-sided history; cause unknown |
| #4 | StatsBench reports DK ML/total unchanged | Not FanDuel history; no movement claim for selected FanDuel quotes |
| #5 | Earlier Oddy 16:52Z and later 22:05Z show the same DK ML/6.5 prices | Endpoint agreement cannot exclude intermediate moves |
| #6 | Earlier Oddy 16:52Z reports DK BUF −142/SEA +120 versus 01:25Z −155/+130 | Secondary snapshots only; no reason for change verified, no 5.5 history |

No narrative about sharp money, goalie-driven moves or closing-line value is inferred from these differences. Main totals can vary by book; 5.5, 6.0 and 6.5 are not interchangeable. Broad market coverage prioritised ML, ±1.5 puck lines and half-goal totals. Team totals and goals/assists/points/shots props remain unselected because no robust, paired quote plus calibrated player/team probability was established; NHL BTTS was excluded.

**Access audit:** ESPN's game page returned a robot challenge; six summary API requests at 03:23:05 UTC returned HTTP 403. No challenge or restriction was bypassed. DraftKings' public NHL/rules pages returned navigation without usable event prices/rule text, so published odds and the official Kansas PDF served as limited fallbacks. FanDuel's live page and article opens failed; indexed article evidence is labelled. Several Oddschecker event pages returned old snapshots or errors and were rejected; the accessible Sharks table did not reliably expose book labels. SportsInsights' opened frame returned November 11 data despite a current search extract; it was rejected. Constructed Stake paths for the remaining late games failed and are not evidence of event nonexistence. Retries were limited to public-page alternatives; failed or stale routes were abandoned without timer polling or account access.

**Before a final decision:** verify target identities/start times against a current official schedule (the ESPN IDs remain supplied, not reverified); obtain confirmed starters, refresh injury/lineup and omitted special-teams fields; resolve D1–D3; recalculate affected probabilities; capture both sides at one book/UTC/line/period and check the customer's applicable rules. Some comparison sites show starts 7–10 minutes later than the brief; the report preserves the supplied UTC starts and does not silently substitute them. These are research gaps for Stage 3, not a request for private credentials or a reason to invent facts.

## Agent

- **Role:** markets specialist, Stage 2 of 3; one assistant performed this stage.
- **Model:** GPT-6-based Codex, as identified by the session; no narrower build identifier was provided.
- **Prior activity:** the supplied Stage 1 artifact reports a statistics specialist run under Claude Opus 5.5. That is handoff attribution, not agent activity performed or independently witnessed here.
- **Not run:** no separate statistics agent, subagent, final reviewer, independent verification service or betting execution agent ran in this stage. Tool calls are not agents.
- **Shared facts:** dated handoff retained; price sources and observation windows recorded; disagreements D1–D5 explicitly forwarded. No earlier contributor file was rewritten.
- **Checkpoints:** existing handoff read; public quote/rule research completed; source/arithmetic artifact saved; local validation recorded in [validation.txt](markets-evidence-20261206/validation.txt). Research stopped with more than the required 20% of the assignment time available for validation/submission; no wait on game starts was attempted.
- **Limits:** all goalies unconfirmed for target games, mixed source freshness, no directly verified executable ticket, no independently calibrated model, incomplete original model inputs, and no final-review approval. Local validation certifies consistency only.

Submission location follows the assignment's final path override: this file and its supporting evidence are under `reports/`, outside `artifacts/`. No Git commits were made.
