# IMD PICKS final reviewer — six NHL games, December 6–7, 2026 UTC

Question: after reviewing the accepted statistics and markets handoffs, which common-market forecasts have the strongest lower-bound full-win probability, and does any meet a conservative betting gate?

Native outputs are `artifacts/report.md` and `artifacts/report.json`. All six verdicts are NO BET, with forecasts and a distinct alternative preserved. The report distinguishes observed source data, inherited estimates, reviewer assumptions and unresolved execution/lineup questions.

This directory is a unique final-stage evidence/checkpoint bundle. It does not replace or resubmit the earlier specialists' files.

- `observations.json`: dated normalized ESPN/NHL statistics, event identities, paired DraftKings observations, MoneyPuck goalie/5v5 inputs, prior schedules/goalies and fetch metadata. Missing bookmaker update times remain null. Source hashes identify fetched bodies, not independent authentication.
- `source-excerpts.json`: literal ESPN records, complete comparison-site market sections, the direct Stake market excerpt and primary rules excerpts. PDF text was extracted locally; paragraph formatting is normalized. Raw entire pages are not packaged.
- `review.py` and `audit.json`: offline sensitivity audit and enumerated scenarios. This recovers means from rounded inherited output, not the missing original ratings fit. The uncertainty allowances and small-sample stresses are explicit reviewer judgments; coverage is not empirically established.
- `render.py`: renders report.md first, then the JSON bundle, using only local normalized observations and the audit.
- `validate.py` and `validation.txt`: checks structure, complementary probabilities, settlement arithmetic, conservative EV, complete same-book no-vig comparisons, saved-source pair corroboration, cutoff and ordered Markdown/JSON agreement. Local checks have no independent authority over facts or forecast accuracy.

Reproduce from the repository root, offline, using Python's standard library:

```sh
python3 reports/final-review-20261206t0333z/review.py
python3 reports/final-review-20261206t0333z/render.py
python3 reports/final-review-20261206t0333z/validate.py
```

Rendering refreshes createdAt but does not pretend to refresh source observations. Evidence cutoff is 2026-12-06T03:39:50Z. No confirmed target starters were observed; customer-local availability and applicable bet slips were not verified. No new subagents, wagers, external messages or Git commits were made. Earlier agent activity is attributed solely to the accepted handoffs.
