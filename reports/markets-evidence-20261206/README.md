# Markets evidence — 2026-12-06

Question: do the six NHL forecasts in the statistics handoff have support in observable, correctly settled markets?

The deliverable is [specialist-markets.md](../specialist-markets.md). [outcomes.json](outcomes.json) records paired outcomes, inherited probabilities, observed published prices, source URLs and UTC timestamps. Its EV fields are conditional arithmetic, not verified betting opportunities. Null prices mean **not observed**; retrieval time is not the bookmaker's quote-update time.

The research used public web pages and the existing statistics handoff. Some pages returned stale material or access errors. No authentication, location bypass, wagers, installations or Git commits were performed. No final-review agent ran. The report preserves the earlier contributor's files and follows the assignment's last output-path instruction by delivering under `reports/`, outside `artifacts/`.

Run `python3 reports/markets-evidence-20261206/validate.py` from the repository root for offline checks of arithmetic, complementary outcomes, source fields, event coverage and local links. It does not independently validate the source data, calibrate the model or certify current price availability. Validation results are in [validation.txt](validation.txt).
