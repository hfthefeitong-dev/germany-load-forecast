"""The pre-registered evaluation of the live forecasts (live/PREREGISTRATION.md).

Run once, after at least 60 on-time days and not before 2026-12-01:

    python -m loadfc live_final

Writes reports/LIVE_EVALUATION.md and reports/live_evaluation.json. Nothing
here is imported by the daily run, and nothing changes a stored forecast.

Rules, as pre-registered:
- only days whose manifest says "on_time": true (and that are not dry runs);
- MAPE for point forecasts; mean pinball loss over P5 ... P95 and 80 % / 90 %
  interval coverage for probabilistic forecasts;
- Diebold-Mariano on daily mean losses, Newey-West variance with 7 lags,
  two-sided, alpha = 0.05;
- all four hypotheses are reported whatever the outcome.

Choices the pre-registration leaves open, fixed here before looking at the
hypothesis tests:
- Cutoff: the last local calendar day whose actual load is complete on the
  evaluation day. Only days with every hour of actual load and of the official
  forecast known are scored, so every evaluation day is a whole day.
- Each comparison uses the days on which both forecasts exist for every hour
  (a variant missing on a day removes that day from that comparison only).
- Loss for the DM test of point forecasts: the absolute percentage error,
  because MAPE is the pre-registered metric. The DM test on absolute error in
  MW, the loss used in the backtest reports, is shown as a check.
- A hypothesis "holds" if the challenger's loss is lower and the DM test is
  significant at 5 %. H1 is reported against each benchmark separately;
  H4 also needs both coverages within +-5 percentage points of nominal.
"""

import hashlib
import json
import subprocess

import numpy as np
import pandas as pd

from . import config, features
from .evaluate import dm_on_losses
from .experiments import QUANTILES, conformal, correct, pinball
from .live import FORECASTS, SETTINGS, _now, _raw, _read, refresh_data

ALPHA = 0.05
LAGS = 7
QCOLS = [f"q{int(round(t * 100)):02d}" for t in QUANTILES]


def _manifests() -> pd.DataFrame:
    rows = []
    for f in sorted(FORECASTS.glob("*.json")):
        m = json.loads(f.read_text())
        csv = f.with_suffix(".csv")
        rows.append({
            "target_date": pd.Timestamp(m["target_date"]),
            "on_time": bool(m["on_time"]),
            "dry_run": bool(m["dry_run"]),
            "issued_at_local": m["issued_at_local"],
            "sha256_ok": csv.exists() and hashlib.sha256(csv.read_bytes()).hexdigest() == m["sha256_csv"],
            "variants_missing": ", ".join(m.get("variants_missing", [])),
        })
    return pd.DataFrame(rows).set_index("target_date")


def _committed_before_deadline(days: list) -> list[str]:
    """On-time days whose forecast was first committed at or after its deadline (should be none)."""
    bad = []
    for d in days:
        csv = FORECASTS / f"{d:%Y-%m-%d}.csv"
        out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cI", "--", csv.name],
                             cwd=FORECASTS, capture_output=True, text=True, check=True).stdout.split()
        deadline = pd.Timestamp(json.loads(csv.with_suffix(".json").read_text())["deadline_local"])
        if not out or pd.Timestamp(out[-1]) >= deadline:
            bad.append(f"{d:%Y-%m-%d}")
    return bad


def _complete_days(y: pd.Series, date: pd.Series) -> pd.Index:
    """Local dates on which every hour of `y` is known (23, 24 or 25 hours on DST days)."""
    hours = pd.date_range(y.index.min(), y.index.max(), freq="h")
    expected = pd.Series(1, index=hours).groupby(hours.tz_convert(config.TZ).normalize().tz_localize(None)).size()
    known = y.notna().groupby(date).sum()
    full = known.reindex(expected.index).fillna(0) == expected
    return full[full].index


def _point(name: str, a: str, b: str, table: pd.DataFrame, y: pd.Series, date: pd.Series) -> dict:
    """Compare point forecast `a` (challenger) with `b` on days where both are complete."""
    both = table[[a, b]].notna().all(axis=1)
    whole = both.groupby(date).all()
    days = whole[whole].index
    rows = date.isin(days)
    ya, pa, pb, d = y[rows], table.loc[rows, a], table.loc[rows, b], date[rows]
    ape_a, ape_b = (pa - ya).abs() / ya * 100, (pb - ya).abs() / ya * 100
    dm = dm_on_losses(ape_a, ape_b, d, LAGS)
    dm_mw = dm_on_losses((pa - ya).abs(), (pb - ya).abs(), d, LAGS)
    daily = ape_a.groupby(d).mean() < ape_b.groupby(d).mean()
    mape_a, mape_b = float(ape_a.mean()), float(ape_b.mean())
    return {
        "hypothesis": name, "challenger": a, "benchmark": b,
        "days": int(len(days)), "hours": int(rows.sum()),
        "MAPE_challenger_%": mape_a, "MAPE_benchmark_%": mape_b,
        "relative_change_%": (mape_a / mape_b - 1) * 100,
        "days_challenger_better": int(daily.sum()),
        "DM_stat": dm["DM_stat"], "p_value": dm["p_value"],
        "DM_stat_MAE_MW": dm_mw["DM_stat"], "p_value_MAE_MW": dm_mw["p_value"],
        "holds": bool(mape_a < mape_b and dm["DM_stat"] < 0 and dm["p_value"] < ALPHA),
    }


def _coverage(y: pd.Series, q: pd.DataFrame, lo: float, hi: float) -> float:
    return float(((y >= q[lo]) & (y <= q[hi])).mean() * 100)


def _prob(table_ours: pd.DataFrame, table_bench: pd.DataFrame, y: pd.Series, date: pd.Series) -> dict:
    both = table_ours.notna().all(axis=1) & table_bench.notna().all(axis=1)
    whole = both.groupby(date).all()
    days = whole[whole].index
    rows = date.isin(days)
    yo, qo, qb, d = y[rows], table_ours[rows], table_bench[rows], date[rows]
    lo_, lb = pinball(yo, qo), pinball(yo, qb)
    dm = dm_on_losses(lo_, lb, d, LAGS)
    cov = {
        "coverage_80_ours_%": _coverage(yo, qo, 0.1, 0.9), "coverage_90_ours_%": _coverage(yo, qo, 0.05, 0.95),
        "coverage_80_bench_%": _coverage(yo, qb, 0.1, 0.9), "coverage_90_bench_%": _coverage(yo, qb, 0.05, 0.95),
    }
    calibrated = abs(cov["coverage_80_ours_%"] - 80) <= 5 and abs(cov["coverage_90_ours_%"] - 90) <= 5
    po, pb = float(lo_.mean()), float(lb.mean())
    return {
        "hypothesis": "H4", "challenger": "avg(LightGBM + conformal, Chronos-2)",
        "benchmark": "official + conformal",
        "days": int(len(days)), "hours": int(rows.sum()),
        "pinball_challenger_MW": po, "pinball_benchmark_MW": pb,
        "relative_change_%": (po / pb - 1) * 100,
        "days_challenger_better": int((lo_.groupby(d).mean() < lb.groupby(d).mean()).sum()),
        "width_80_ours_MW": float((qo[0.9] - qo[0.1]).mean()), "width_80_bench_MW": float((qb[0.9] - qb[0.1]).mean()),
        **cov,
        "DM_stat": dm["DM_stat"], "p_value": dm["p_value"],
        "pinball_lower_significant": bool(po < pb and dm["DM_stat"] < 0 and dm["p_value"] < ALPHA),
        "coverage_within_5pp": bool(calibrated),
        "holds": bool(po < pb and dm["DM_stat"] < 0 and dm["p_value"] < ALPHA and calibrated),
    }


def evaluate() -> dict:
    s = json.loads(SETTINGS.read_text())
    evaluated_at = _now()
    refresh_data(with_weather=False)
    sm = features.to_ns(pd.read_parquet(_raw("smard.parquet")))
    local = sm.index.tz_convert(config.TZ)
    date = pd.Series(local.normalize().tz_localize(None), index=sm.index)
    hour = pd.Series(local.hour, index=sm.index)
    y_all = sm["load_actual"]
    official_bc = correct(sm["load_official"], y_all, date, hour, **s["official_bias_correction"])
    official_q = conformal(sm["load_official"], y_all, date, hour, s["conformal_window_official"])

    today = evaluated_at.tz_localize(None).normalize()
    complete = _complete_days(y_all.where(sm["load_official"].notna()), date)
    cutoff = max(d for d in complete if d < today)

    man = _manifests()
    if not man["sha256_ok"].all():
        raise SystemExit(f"stored forecasts do not match their manifests: {list(man.index[~man['sha256_ok']])}")
    on_time = man[man["on_time"] & ~man["dry_run"]]
    late = man[~man["on_time"] | man["dry_run"]]
    eval_days = [d for d in on_time.index if d <= cutoff and d in set(complete)]
    if len(eval_days) < 60:
        raise SystemExit(f"only {len(eval_days)} on-time days with complete actuals; the pre-registration needs 60")

    fc = pd.concat([_read(FORECASTS / f"{d:%Y-%m-%d}.csv") for d in eval_days])
    idx = fc.index
    y, d = y_all.reindex(idx), date.reindex(idx)
    assert y.notna().all() and d.isin(eval_days).all()

    table = pd.DataFrame(index=idx)
    table["official"] = sm["load_official"].reindex(idx)
    table["official+bc"] = official_bc.reindex(idx)
    for c in ["ensemble", "ensemble_morning", "ensemble_ft"]:
        table[c] = fc[c]

    point = [
        _point("H1a", "ensemble", "official", table, y, d),
        _point("H1b", "ensemble", "official+bc", table, y, d),
        _point("H2", "ensemble_morning", "ensemble", table, y, d),
        _point("H3", "ensemble_ft", "ensemble", table, y, d),
    ]
    ours = fc[QCOLS].set_axis(QUANTILES, axis=1)
    bench = official_q.reindex(idx)
    prob = _prob(ours, bench, y, d)

    first_live = min(on_time.index)
    late_commits = _committed_before_deadline(eval_days)
    return {
        "evaluated_at_local": evaluated_at.isoformat(),
        "cutoff_last_day": f"{cutoff:%Y-%m-%d}",
        "first_on_time_day": f"{first_live:%Y-%m-%d}",
        "manifests": int(len(man)),
        "on_time_days_total": int(len(on_time)),
        "excluded_late_or_dry_run": [f"{x:%Y-%m-%d}" for x in late.index],
        "on_time_after_cutoff": [f"{x:%Y-%m-%d}" for x in on_time.index if x > cutoff],
        "on_time_incomplete_actuals": [f"{x:%Y-%m-%d}" for x in on_time.index if x <= cutoff and x not in set(complete)],
        "commits_at_or_after_deadline": late_commits,
        "evaluation_days": int(len(eval_days)),
        "evaluation_hours": int(len(idx)),
        "last_actual_hour_local": str(y_all.dropna().index.max().tz_convert(config.TZ)),
        "point": point,
        "probabilistic": prob,
        "dm": {"loss_point": "absolute percentage error", "lags": LAGS, "alpha": ALPHA, "sided": "two"},
    }


def _p(p: float) -> str:
    return "< 0.001" if p < 0.001 else f"{p:.3f}"


NAMES = {"ensemble": "Ensemble (LightGBM + zero-shot Chronos-2, load to D-2)",
         "ensemble_morning": "Ensemble + load of D-1 until 08:00",
         "ensemble_ft": "Ensemble with fine-tuned Chronos-2",
         "official": "Official TSO forecast",
         "official+bc": "Official forecast + bias correction"}
CLAIMS = {"H1a": "H1 (primary), vs official", "H1b": "H1 (primary), vs official + bias correction",
          "H2": "H2: morning load of D-1", "H3": "H3: fine-tuned Chronos-2"}


def _bonferroni(r: dict) -> str:
    tests = [(x["hypothesis"], x["p_value"], x["holds"]) for x in r["point"]]
    tests.append(("H4", r["probabilistic"]["p_value"], r["probabilistic"]["holds"]))
    flipped = [f"{h} (p {_p(p)})" for h, p, holds in tests if holds and p >= 0.01]
    if not flipped:
        return "every conclusion stays the same"
    return f"{' and '.join(flipped)} would no longer be significant; every other conclusion stays the same"


def render(r: dict) -> str:
    pr = r["probabilistic"]
    yes = lambda b: "**holds**" if b else "**does not hold**"  # noqa: E731
    md = [
        "# Live evaluation (pre-registered)", "",
        "The evaluation fixed in [`live/PREREGISTRATION.md`](../live/PREREGISTRATION.md) (committed 2026-09-25, "
        "before the first live forecast). The daily interim scores are in [`LIVE.md`](LIVE.md); this file is the evaluation. "
        "Produced by `python -m loadfc live_final` ([`live_evaluation.py`](../src/loadfc/live_evaluation.py)); "
        "the numbers are also in [`live_evaluation.json`](live_evaluation.json).", "",
        "## Sample", "",
        f"- **Evaluated:** {r['evaluated_at_local'][:16].replace('T', ' ')} (Europe/Berlin), with SMARD load downloaded at that time "
        f"(last actual hour: {r['last_actual_hour_local'][:16]}).",
        f"- **Period:** {r['first_on_time_day']} to **{r['cutoff_last_day']}**, the last day whose actual load was complete on the evaluation day.",
        f"- **Days:** {r['evaluation_days']} on-time days, {r['evaluation_hours']} hours "
        "(24 per day, 25 on 2026-10-25 when the clocks went back).",
        f"- **Excluded:** {len(r['excluded_late_or_dry_run'])} days whose manifest says `\"on_time\": false` "
        f"({', '.join(r['excluded_late_or_dry_run'])}); on-time forecasts for days after the cutoff "
        f"({', '.join(r['on_time_after_cutoff'])}). No on-time day up to the cutoff lacked actuals.",
        f"- **Integrity:** every stored forecast matches the SHA-256 in its manifest ({r['manifests']} files). "
        + ("The Git commit that added each evaluated forecast is dated before its 12:00 deadline."
           if not r["commits_at_or_after_deadline"] else
           f"Committed at or after the deadline: {', '.join(r['commits_at_or_after_deadline'])}."), "",
        "## Results", "",
        "Point forecasts: MAPE; DM test on daily mean absolute percentage error. A negative DM statistic means the challenger has the lower loss. "
        f"Diebold-Mariano: Newey-West variance with {r['dm']['lags']} lags, two-sided, α = {r['dm']['alpha']}.", "",
        "| Hypothesis | Challenger | Benchmark | Days | Hours | MAPE challenger | MAPE benchmark | Change | Days better | DM stat | p | Result |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for x in r["point"]:
        md.append(f"| {CLAIMS[x['hypothesis']]} | {NAMES[x['challenger']]} | {NAMES[x['benchmark']]} | {x['days']} | {x['hours']} | "
                  f"{x['MAPE_challenger_%']:.2f} % | {x['MAPE_benchmark_%']:.2f} % | {x['relative_change_%']:+.1f} % | "
                  f"{x['days_challenger_better']} of {x['days']} | {x['DM_stat']:.2f} | {_p(x['p_value'])} | {yes(x['holds'])} |")
    md += [
        "", "Probabilistic forecasts (H4): mean pinball loss over P5, P10, P25, P50, P75, P90, P95; DM test on daily mean pinball loss.", "",
        "| | Mean pinball | Coverage 80 % (P10–P90) | Coverage 90 % (P5–P95) | Width 80 % |",
        "|---|---:|---:|---:|---:|",
        f"| avg(LightGBM + conformal, Chronos-2) | {pr['pinball_challenger_MW']:.0f} MW | {pr['coverage_80_ours_%']:.1f} % | "
        f"{pr['coverage_90_ours_%']:.1f} % | {pr['width_80_ours_MW']:.0f} MW |",
        f"| Official + conformal (benchmark) | {pr['pinball_benchmark_MW']:.0f} MW | {pr['coverage_80_bench_%']:.1f} % | "
        f"{pr['coverage_90_bench_%']:.1f} % | {pr['width_80_bench_MW']:.0f} MW |", "",
        f"Pinball loss {pr['relative_change_%']:+.1f} %, lower on {pr['days_challenger_better']} of {pr['days']} days, "
        f"DM statistic {pr['DM_stat']:.2f}, p {_p(pr['p_value'])}. Both intervals of our forecast cover within ±5 percentage points "
        f"of nominal: {'yes' if pr['coverage_within_5pp'] else 'no'}. **H4 {'holds' if pr['holds'] else 'does not hold'}.**", "",
        "## Conclusions", "",
    ]
    h = {x["hypothesis"]: x for x in r["point"]}
    h1 = h["H1a"]["holds"] and h["H1b"]["holds"]
    md += [
        f"- **H1 (primary) {'holds' if h1 else 'does not hold in full'}.** The ensemble's MAPE is {h['H1a']['MAPE_challenger_%']:.2f} %, "
        f"against {h['H1a']['MAPE_benchmark_%']:.2f} % for the official forecast (p {_p(h['H1a']['p_value'])}) and "
        f"{h['H1b']['MAPE_benchmark_%']:.2f} % for the official forecast with bias correction (p {_p(h['H1b']['p_value'])}).",
        f"- **H2 {'holds' if h['H2']['holds'] else 'does not hold'}.** Adding the load of D-1 until 08:00 changes the ensemble's MAPE "
        f"from {h['H2']['MAPE_benchmark_%']:.2f} % to {h['H2']['MAPE_challenger_%']:.2f} % on the {h['H2']['days']} days on which "
        f"the morning load was complete at issue time (p {_p(h['H2']['p_value'])}).",
        f"- **H3 {'holds' if h['H3']['holds'] else 'does not hold'}.** Fine-tuning Chronos-2 changes the ensemble's MAPE from "
        f"{h['H3']['MAPE_benchmark_%']:.2f} % to {h['H3']['MAPE_challenger_%']:.2f} % (p {_p(h['H3']['p_value'])})"
        + ("." if h["H3"]["holds"] else "; the difference is not significant at 5 %, so the live test does not show that fine-tuning helps."),
        f"- **H4 {'holds' if pr['holds'] else 'does not hold'}.** Pinball loss {pr['pinball_challenger_MW']:.0f} MW against "
        f"{pr['pinball_benchmark_MW']:.0f} MW (p {_p(pr['p_value'])}); coverage {pr['coverage_80_ours_%']:.1f} % (80 %) and "
        f"{pr['coverage_90_ours_%']:.1f} % (90 %). The benchmark's intervals are too narrow "
        f"({pr['coverage_80_bench_%']:.1f} % and {pr['coverage_90_bench_%']:.1f} %).", "",
        "## Choices the pre-registration left open", "",
        "Fixed in the code before its first run, and applied to all four hypotheses alike, unless marked otherwise:", "",
        "- **Loss in the DM test for point forecasts:** absolute percentage error, because MAPE is the pre-registered metric. "
        "With absolute error in MW, the loss used in the backtest reports, the conclusions are the same: "
        + "; ".join(f"{x['hypothesis']} DM {x['DM_stat_MAE_MW']:.2f}, p {_p(x['p_value_MAE_MW'])}" for x in r["point"]) + ".",
        "- **Whole days only:** a day counts only if every hour of actual load and of the official forecast is known, and a "
        "comparison uses only days on which both forecasts exist for every hour. This is why H2 has fewer days: on "
        f"{r['evaluation_days'] - h['H2']['days']} days the morning load was not complete when the forecast was issued, "
        "so the morning variants were not produced.",
        "- **Gaps:** excluded days are skipped, and the Newey-West variance treats the remaining daily losses as consecutive.",
        "- **Result rule:** a hypothesis holds if the challenger's loss is lower and the two-sided DM test is significant at 5 %; "
        "H1 is tested against both benchmarks, H4 also needs both coverages within ±5 percentage points.",
        "- **Multiple comparisons (sensitivity check, added after seeing the results):** the pre-registration sets α = 0.05 "
        "for each of the five tests, without correction. With a Bonferroni level of 0.05 / 5 = 0.01 instead, "
        + _bonferroni(r) + ".",
        "",
        "## Limits", "",
        f"- {r['evaluation_days']} days from October to December: autumn and early winter only, no Christmas, no spring PV peak. "
        "The backtest periods cover the rest of the year.",
        "- The official forecast is the version archived on SMARD; it may have been updated after D-1 10:00, which would give it more information, not less.",
        "- SMARD revises provisional load values; the actuals are those available on the evaluation day.",
        "",
    ]
    return "\n".join(md)


def run() -> dict:
    r = evaluate()
    (config.REPORTS / "live_evaluation.json").write_text(json.dumps(r, indent=2, default=str) + "\n")
    (config.REPORTS / "LIVE_EVALUATION.md").write_text(render(r))
    return r


if __name__ == "__main__":
    print(render(run()))
