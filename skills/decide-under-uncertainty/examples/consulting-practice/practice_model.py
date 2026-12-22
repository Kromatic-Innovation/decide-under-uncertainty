#!/usr/bin/env python3
"""Worked example: 3-year monthly Monte Carlo model of a consulting practice.

The model is specified in brief.md, next to this file. Needs Python 3 and numpy only.

Usage:  python3 practice_model.py [n_trials] [seed]

To change an assumption, edit INPUTS (5th and 95th percentile) or FIXED below and
rerun. To use this as a template for another decision, keep draw_inputs() and the
reporting helpers, and rewrite INPUTS, FIXED, simulate() and the questions in main().
A decision with no time in it needs no month loop: compute the outcome straight from
the input arrays.
"""
import sys
import time

import numpy as np

Z95 = 1.6448536269514722  # 95th percentile of the standard normal

# name: (5th percentile, 95th percentile, distribution)
INPUTS = {
    "v0":           (6000.0, 11000.0, "lognormal"),   # website visits in month 1
    "g":            (-0.005, 0.030,   "normal"),      # monthly visit growth
    "lead_rate":    (0.015,  0.040,   "lognormal"),   # visit -> lead
    "call_rate":    (0.010,  0.040,   "lognormal"),   # lead -> sales call
    "close_rate":   (0.10,   0.30,    "lognormal"),   # sales call -> client
    "churn":        (0.06,   0.15,    "lognormal"),   # monthly client churn
    "ref_rate":     (0.01,   0.04,    "lognormal"),   # referrals per client per month
    "retainer":     (3500.0, 8000.0,  "lognormal"),   # USD per client per month
    "fixed":        (22000.0, 30000.0, "lognormal"),  # USD fixed costs per month
    "delivery_pct": (0.25,   0.40,    "lognormal"),   # delivery cost, share of revenue
}
FIXED = dict(clients0=6, cash0=60000.0, marketing=2000.0, sales_lag=2,
             noise_sigma=0.10, months=36, bankrupt_level=-50000.0,
             rev_target=600000.0)
# Shares and probabilities: a log-normal has no upper bound, so cap these at 1.
# The brief does not say this; it is this script's interpretation, and with these
# ranges the cap is never reached.
CAPPED_AT_ONE = ("lead_rate", "call_rate", "close_rate", "churn", "delivery_pct")


def draw_inputs(rng, n, inputs, pin=None):
    """Draw every uncertain input once per trial. pin={name: value} fixes one input."""
    out = {}
    for name, (lo, hi, kind) in inputs.items():
        u = rng.standard_normal(n)  # always drawn, so every run uses the same stream
        if kind == "lognormal":
            mu = (np.log(lo) + np.log(hi)) / 2
            sd = (np.log(hi) - np.log(lo)) / (2 * Z95)
            x = np.exp(mu + sd * u)
        elif kind == "normal":
            x = (lo + hi) / 2 + (hi - lo) / (2 * Z95) * u
        else:
            raise ValueError(f"unknown distribution {kind!r} for {name}")
        if name in CAPPED_AT_ONE:
            x = np.minimum(x, 1.0)
        out[name] = x
    for k, v in (pin or {}).items():
        out[k] = np.full(n, v)
    return out


def simulate(n, seed, inputs=INPUTS, pin=None):
    """Run n trials. Every array holds one value per trial; the loop is over months."""
    F = FIXED
    rng_in = np.random.default_rng([seed, 1])   # input draws
    rng_dyn = np.random.default_rng([seed, 2])  # month-by-month randomness
    p = draw_inputs(rng_in, n, inputs, pin)
    lag = F["sales_lag"]
    # Lead history. The first `lag` entries are the months before the model starts
    # (months -1 and 0): v0 * lead_rate, no noise.
    leads = [p["v0"] * p["lead_rate"]] * lag
    clients = np.full(n, F["clients0"], dtype=np.int64)
    cash = np.full(n, F["cash0"])
    rev_prev = clients * p["retainer"]          # revenue_0
    first_hole = np.zeros(n, dtype=np.int64)    # 0 = never
    first_bk = np.zeros(n, dtype=np.int64)      # 0 = never
    yr3_rev = np.zeros(n)
    for t in range(1, F["months"] + 1):
        noise = np.exp(F["noise_sigma"] * rng_dyn.standard_normal(n))
        visits = p["v0"] * (1 + p["g"]) ** (t - 1) * noise
        leads.append(visits * p["lead_rate"])
        web = rng_dyn.poisson(leads[-1 - lag] * p["call_rate"] * p["close_rate"])  # leads_(t-2)
        churned = rng_dyn.binomial(clients, p["churn"])
        ref = rng_dyn.poisson(clients * p["ref_rate"])
        clients = clients - churned + web + ref
        rev = clients * p["retainer"]
        costs = p["fixed"] + p["delivery_pct"] * rev + F["marketing"]
        cash = cash + rev_prev - costs          # last month's revenue is collected now
        rev_prev = rev
        first_hole = np.where((first_hole == 0) & (cash < 0), t, first_hole)
        first_bk = np.where((first_bk == 0) & (cash < F["bankrupt_level"]), t, first_bk)
        if t >= 25:
            yr3_rev += rev
    return dict(p=p, clients36=clients, cash36=cash, yr3_rev=yr3_rev,
                first_hole=first_hole, first_bk=first_bk)


def pct(q, n):
    """Format a probability with its Monte Carlo standard error in percentage points."""
    return f"{100 * q:6.2f}%  (+/- {100 * np.sqrt(q * (1 - q) / n):.2f} pp)"


def rank_corr(x, y):
    """Spearman rank correlation.

    Assumes continuous values. If many trials share one outcome (a capped or
    whole-number outcome), ties are ranked arbitrarily: use the swing instead.
    """
    rx = np.argsort(np.argsort(x)).astype(float)
    ry = np.argsort(np.argsort(y)).astype(float)
    return float(np.corrcoef(rx, ry)[0, 1])


def headline(r, label):
    F = FIXED
    n = len(r["cash36"])
    hole = r["first_hole"] > 0
    bk = r["first_bk"]
    print(f"\n=== {label} (n={n:,}) ===")
    print(f"Q1 P(cash-flow hole by month 36)           = {pct(hole.mean(), n)}")
    for m in (12, 24, 36):
        print(f"Q2 P(bankrupt by month {m})                 = {pct(((bk > 0) & (bk <= m)).mean(), n)}")
    ok = (r["yr3_rev"] >= F["rev_target"]) & (bk == 0)
    print(f"Q3 P(year-3 revenue >= 600k, never bankrupt) = {pct(ok.mean(), n)}")
    return hole


def check_inputs(p):
    """Confirm the sampled 5th and 95th percentiles reproduce the ranges in INPUTS."""
    print("\nInput check (sampled 5th / 95th percentile against the range given):")
    for name, (lo, hi, _) in INPUTS.items():
        a, b = np.percentile(p[name], [5, 95])
        print(f"   {name:13s} {a:12.4f} / {b:12.4f}    given {lo:g} / {hi:g}")


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 400_000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261212
    t0 = time.time()

    r = simulate(n, seed)
    hole = headline(r, "BASE CASE")
    print("Q4 percentiles (all trials, simulated past bankruptcy):")
    for key, label in (("clients36", "clients, month 36"), ("yr3_rev", "year-3 revenue"),
                       ("cash36", "cash, month 36")):
        a, b, c = np.percentile(r[key], [10, 50, 90])
        print(f"   {label:18s} P10={a:14,.0f}  P50={b:14,.0f}  P90={c:14,.0f}")
    fh = r["first_hole"][hole]
    print(f"Q5 median month of the first hole, among trials with one = {np.median(fh):.0f}"
          f"  (quartiles {np.percentile(fh, 25):.0f} and {np.percentile(fh, 75):.0f})")

    # Q6, method A: rank correlation of each input with the outcome, all inputs varying.
    print("\nQ6a rank correlation of each input with cash at month 36:")
    rho = {k: rank_corr(v, r["cash36"]) for k, v in r["p"].items()}
    for k, v in sorted(rho.items(), key=lambda kv: -abs(kv[1])):
        print(f"   {k:13s} {v:+.3f}")
    # Q6, method B: pin one input at its 5th, then 95th percentile; the others stay
    # random. Same seed, so the other inputs' draws are identical in both runs. The
    # month-by-month draws are not (a changed rate shifts that stream), which leaves
    # a little noise in the difference.
    n6 = min(n, 100_000)
    print(f"\nQ6b swing, input at 5th vs 95th percentile (n={n6:,}):")
    print("                 mean cash, month 36    P(year-3 target, never bankrupt)")
    swing = {}
    for k, (lo, hi, _) in INPUTS.items():
        a, b = simulate(n6, seed, pin={k: lo}), simulate(n6, seed, pin={k: hi})
        hit = [((r_["yr3_rev"] >= FIXED["rev_target"]) & (r_["first_bk"] == 0)).mean()
               for r_ in (a, b)]
        swing[k] = (b["cash36"].mean() - a["cash36"].mean(), 100 * (hit[1] - hit[0]))
    for k, (cash, prob) in sorted(swing.items(), key=lambda kv: -abs(kv[1][0])):
        print(f"   {k:13s} {cash:+14,.0f}        {prob:+6.1f} points")

    # Q7 what-if: one range changes. Same seed, so the other inputs' draws are identical.
    what_if = dict(INPUTS, churn=(0.04, 0.10, "lognormal"))
    headline(simulate(n, seed, inputs=what_if), "WHAT-IF: churn 4% to 10%")

    # Checks: a second, independent seed, and the input ranges.
    headline(simulate(n, seed + 1), "BASE CASE, second seed (stability check)")
    check_inputs(r["p"])
    print(f"\nruntime {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
