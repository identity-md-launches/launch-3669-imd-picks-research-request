"""Offline consistency checks only; does not verify sources or model accuracy."""
import json
import math
from pathlib import Path
import re
from datetime import datetime

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "outcomes.json").read_text())
report = (ROOT.parent / "specialist-markets.md").read_text()
rows = data["outcomes"]
assert len(rows) == 24
assert {r["event"] for r in rows} == set(range(1, 7))
assert "{{TABLE" not in report
assert "## Agent" in report


def close(a, b):
    assert math.isclose(a, b, abs_tol=1e-10), (a, b)


for n in range(1, 7):
    event = [r for r in rows if r["event"] == n]
    assert len(event) == 4
    assert sum(r["role"] == "primary" for r in event) == 1
    assert sum(r["role"] == "runner-up" for r in event) == 1
    assert len({r["market"] for r in event}) == 2
    for market in {r["market"] for r in event}:
        a, b = [r for r in event if r["market"] == market]
        close(a["p"] + b["p"], 1)
        close(a["p_interval"][0], 1 - b["p_interval"][1])
        close(a["p_interval"][1], 1 - b["p_interval"][0])
        for key in ("source_id", "book", "published_quote_utc", "period", "url"):
            assert a[key] == b[key], (n, market, key)

for r in rows:
    p, (lo, hi), odds = r["p"], r["p_interval"], r["decimal_odds"]
    assert 0 <= lo <= p <= hi <= 1
    assert r["verdict"] == r["tier"] == "NO BET"
    assert r["confidence"] in {"HIGH", "MODERATE", "LOW"}
    states = r["settlement_states_conditional_on_normal_completion"]
    close(sum(states.values()), 1)
    close(states["win"], p)
    close(states["loss"], 1 - p)
    assert states["halfWin"] == states["push"] == states["halfLoss"] == 0
    assert f"{p:.2f} ({lo:.2f}–{hi:.2f})" in report
    if odds is None:
        assert r["price_status"] == "not observed"
        assert r["implied_probability"] is None
        assert r["diagnostic_ev"] is None
        assert r["diagnostic_ev_interval"] is None
        assert r["source_id"] is None
    else:
        assert odds > 1
        close(r["implied_probability"], 1 / odds)
        close(r["diagnostic_ev"], p * odds - 1)
        close(r["diagnostic_ev_interval"][0], lo * odds - 1)
        close(r["diagnostic_ev_interval"][1], hi * odds - 1)
        close(r["diagnostic_ev"], states["win"] * (odds - 1) - states["loss"])
        assert f"{odds:.4f}" in report
        assert f"{r['diagnostic_ev'] * 100:+.2f}%" in report
        assert r["url"].startswith("https://")
    if r["published_quote_utc"]:
        assert datetime.fromisoformat(r["published_quote_utc"].replace("Z", "+00:00")) <= datetime.fromisoformat(data["observations_utc"][1].replace("Z", "+00:00"))

# Independent transcription checks for the selected published moneyline pairs.
expected = {
    "PIT ML": 1.69, "SJ ML": 2.13,
    "STL ML": 1 + 100 / 155, "NSH ML": 2.30,
    "OTT ML": 2.00, "MTL ML": 1 + 100 / 120,
    "EDM ML": 1 + 100 / 210, "CHI ML": 2.72,
    "ANA ML": 1 + 100 / 142, "WPG ML": 2.20,
    "BUF ML": 1 + 100 / 155, "SEA ML": 2.30,
}
for r in rows:
    if r["outcome"] in expected:
        close(r["decimal_odds"], expected[r["outcome"]])

# Check every local Markdown reference, including the eventual validation log.
for path in [ROOT.parent / "specialist-markets.md", ROOT / "README.md"]:
    for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if target.startswith(("https://", "http://", "#")):
            continue
        resolved = (path.parent / target.split("#")[0]).resolve()
        assert resolved.is_file(), (path.name, target)

assert sum(r["decimal_odds"] is None for r in rows) == 2
assert all("disputed" in r["probability_status"] for r in rows if r["event"] in (3, 5))
assert "historical" in data["sources"]["S2h"]["quality"]
assert data["all_prices_executable"] is False
print("PASS: 6 events; 12 paired markets; 24 outcomes; one primary and runner-up per event.")
print("PASS: probability complements/ranges, decimal conversions, implied probabilities and EV/ranges.")
print("PASS: settlement-state sums; same-source/book/time/period matching within every pair.")
print("PASS: two unobserved prices remain null; historical/disputed inputs labelled; all tiers NO BET.")
print("PASS: quote times precede observation cutoff; report numbers and local links consistent.")
print("LIMIT: no live-price verification, model backtest, independent review or source-truth certification.")
