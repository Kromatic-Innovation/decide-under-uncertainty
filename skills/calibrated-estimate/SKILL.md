---
name: calibrated-estimate
description: Answer "how much", "how many", "how long" or "how likely by when" with a calibrated estimate instead of a single guess. For a quantity it gives a median and a 90% range (5th to 95th percentile) with a unit, a distribution shape, the reasoning and the assumptions; for a yes/no question it gives a probability from 0 to 1, starting from a base rate. Use when the user asks for one number, a forecast, a size, a cost, a duration, a count, or the chance that something happens by a date, or when another task needs a range for an input nobody can give. Estimates from what you already know by default; an optional deeper mode adds web research and a second reviewing pass. Needs no hosted service. When the decision depends on several uncertain numbers combined in a model, use decide-under-uncertainty instead (it can call this skill for each input).
---

# Calibrated estimate

A single number hides how sure you are. This skill turns "how much", "how long" and
"how likely" questions into a calibrated answer: a range that is as wide as the
uncertainty really is, no wider and no narrower.

## When to use it

- **One quantity**: a cost, a size, a count, a price, a rate, a duration, a value at
  a future date.
- **A forecast**: what a number will be at some horizon.
- **A yes/no question**, usually with a date: "will X happen by June?"
- **An input for a bigger model** that nobody can give a range for. The calling task
  then shows the range to the user as a guess and asks them to confirm it.

Use `decide-under-uncertainty` instead when the answer is a decision that depends on
several uncertain numbers combined (revenue from traffic times conversion times
price, cash over 36 months). That skill builds the model and runs the simulation;
this one supplies single estimates.

Do not use it when the fact can simply be looked up and has no uncertainty worth
stating (today's exchange rate, a published population figure): look it up and cite
it.

## Two modes

- **Quick (the default).** Estimate from what you already know. No lookup, no tools.
  Say that the estimate used no research.
- **Deep (only with the user's yes).** Research, then verify, as described below. It
  uses web search and a second, separate reviewing pass. If you have no web search,
  say so and give the quick estimate.

## The answer

For a quantity, give:

- **Median**: the value with even odds of the truth landing above or below it.
- **Low**: your 5th percentile.
- **High**: your 95th percentile.
- **Unit**, including the time basis where it matters (dollars per month, days,
  people at year end).
- **Shape** of the uncertainty (see the guide below).
- **Reasoning**: a few short lines.
- **Assumptions**: everything you took as given, including how you read the
  question where it was ambiguous.

For a yes/no question, give a probability from 0 to 1, the base rate you started
from, the reasoning and the assumptions (see "Yes/no questions" below).

If the user asked for one number only, give the median and still show the range on
the same line: "about 40 (90% range 25 to 70)".

## State today's date

Write today's date at the top of your reasoning and treat it as the present. Ask
what has already happened by that date and how far away the horizon is. An estimate
of a value "at the end of the year" means something different in January than in
November.

## The calibration target

Give your median and a 90% range for the quantity asked. Low is your 5th percentile
and high is your 95th percentile, so about 5% of outcomes should fall below low and
about 5% above high.

The range must be calibrated: a calibrated 90% range captures the true value 90% of
the time over many estimates, no more and no less. Ranges that are too narrow are
overconfident; ranges that are too wide say too little. Aim for the stated coverage
exactly.

## Discipline

Run all six checks before you answer:

1. **Anchor loosely.** The median is a summary, not a magnet the bounds must hug.
2. **Reference classes.** What similar quantities do you know, and how much do they
   usually vary at this horizon?
3. **Scale with the horizon.** Longer horizons compound uncertainty, roughly in
   proportion to the square root of time for quantities that wander like a random
   walk.
4. **Outside-in.** Start with the widest plausible range, then narrow it only where
   evidence supports narrowing.
5. **Tail check.** Is there a plausible scenario (a shock, a change of regime, a
   measurement error, a change of definition) that would push the true value outside
   your range with a probability that matters next to 10%? If yes, widen.
6. **Bet test.** At the fair odds for 90% coverage (9 to 1), would you bet that the
   truth lies inside your range? If you would refuse, widen. If you would eagerly
   accept at double those odds, narrow.

## Check each tail separately

Before answering, ask two separate questions:

- What is the probability that the true value ends up **above** my high? It should
  be about 5%.
- What is the probability that it ends up **below** my low? Also about 5%.

If either tail feels more or less likely than 5%, move that bound until it is.
Surprises in both directions are common; do not assume the future will look like
the anchor.

**Look hardest at the upside.** In the comparison described under "Evidence" below,
most of the misses were values above the high end. That comparison covered finance
and macroeconomic series only. Unless you have a specific reason to expect a
downside surprise, check the high bound twice.

## The shape of the uncertainty

Name the shape that fits the quantity:

| The quantity | Shape |
|---|---|
| Symmetric around a central value, can be negative | Normal |
| Positive and skewed to the high side: costs, revenue, durations | Log-normal |
| A rate bounded between 0 and 1: retention, conversion, churn | Beta |
| A clear most-likely value with uneven bounds | Triangle |
| Positive and right-skewed: costs, waiting times | Gamma |
| Time between independent events | Exponential |
| A count of events per period | Poisson |
| Deliberately flat: any value between the bounds equally likely | Uniform |
| Known exactly (low equals high) | Constant |

For a positive skewed quantity the median sits closer to the low than to the high.
If your median is near the middle of a wide positive range, check whether the shape
is really symmetric.

## Decomposition

Offer two to four sub-questions that would improve the estimate if each were
estimated separately, each with one line on why it helps. Example: "How many
households are in the region?" and "What share of them buy this kind of product in
a year?" for a question about annual unit sales.

Offer them; do not run them unless the user asks. If they want the sub-estimates
combined into one answer with honest odds, that is a model, so hand over to
`decide-under-uncertainty`.

## Yes/no questions

Answer with a probability from 0 to 1.

1. **Start from a base rate.** How often do events of this kind happen in a period
   this long? Name the reference class you used.
2. **Adjust for the specifics.** Move away from the base rate only for evidence that
   applies to this case, and say what moved it and in which direction.
3. **Check the time left.** The shorter the time to the date, the more the answer
   should lean on the current state of things; the longer, the more on the base rate.
4. **Avoid the extremes without cause.** Do not give 0 or 1 unless the outcome is
   already settled. Between 0.02 and 0.98 is the usual working range.
5. **Bet test.** Would you take either side of a bet at the odds your probability
   implies? If one side looks clearly attractive, move the probability.

This part of the method is **not** backed by the comparison under "Evidence": that
comparison covered ranges for quantities only. Say so when you give a probability.

## Deep mode: research, then verify

Use it only when the user asks for it, or says yes when you offer it. Offer it when
the stakes clearly justify the extra time. Say that searching sends parts of the
question to a search service, and do not search before the yes.

1. **Research.** Search widely and cross-check sources. For each source you use,
   record the URL and one line on why it matters to the estimate. Prefer recent
   primary data; note the date of each figure.
2. **Estimate** as in quick mode, using what you found.
3. **Verify, in a separate pass.** Review the estimate as if someone else made it,
   preferably in a fresh reviewing agent that sees the question, the sources and the
   estimate but not your reasoning. Look for invented facts, unit errors, stale data,
   overconfidence and steps that contradict each other. Adjust the low, the high or
   the median if the review finds a problem, and say what changed.

## Evidence, and its limits

An earlier, shorter prompt that the calibration instructions above are based on was
compared against a short bare prompt on 100 forecasts, with one model (Claude Opus 5.5
at medium effort). All were finance and macroeconomic series, one to four months
ahead, and some questions appear more than once from different start dates. The
questions and raw results are not published with this skill, so you cannot check
these figures from here.

| Prompt | Actual values inside the 90% range | Mean relative interval score (lower is better) |
|---|---|---|
| Short bare prompt | 86 of 100 | 0.555 |
| Shorter calibration prompt without the per-tail check | 89 of 100 | about 0.518 |
| Shorter calibration prompt with the per-tail check (the basis of this skill) | 88 of 100 | 0.512 |

The two calibrated versions cannot be told apart on this data. This skill builds on
the one with the per-tail check because it contains everything in the other plus
that check. The gap to the short bare prompt is small. In every version most misses
were above the high.

What this does not show: how this skill's full text does, or how the method does on
other kinds of question, with other models, or on yes/no questions. It is one
comparison on 100 forecasts, not a general accuracy claim. Do not quote it as one.

## Things that go wrong

- **A range that hugs the median.** The commonest error. Run the tail check and the
  bet test.
- **Forgetting the horizon.** A range that would suit next week, given for next year.
- **Units that drift.** Thousands versus millions, per month versus per year. State
  the unit once and check every figure against it.
- **Stale figures presented as current.** Say how old each figure is.
- **An invented range passed off as data.** When a range is your judgment, say so.
  When another task asked for it, it must reach the user labelled as a guess.
