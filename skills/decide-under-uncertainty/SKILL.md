---
name: decide-under-uncertainty
description: Turn a decision that rests on uncertain numbers into odds. Agree the question, get a low-to-high range for each uncertain input, write one short Monte Carlo script (Python and numpy), and report the chance of hitting the target, the range of outcomes, the inputs that matter most, and every assumption made. Use when the user wants to model, simulate, stress-test, size or pressure-check a plan, budget, forecast, schedule, funnel or business idea, asks "what are the odds", "what would have to be true" or "which assumption should we test first", or asks for a Monte Carlo simulation. Needs a way to run Python; no hosted simulation service.
---

# Decide under uncertainty

A plan built on single guessed numbers hides its risk. This skill replaces each guess
with a range, runs the plan many thousands of times, and reads back the odds.

It produces four things:

1. **The odds.** The chance of hitting the target, and the range of outcomes.
2. **What matters most.** The inputs ranked by how much they move the outcome. The
   top one is the assumption to test first.
3. **The assumptions.** Every range, every interpretation, every simplification.
4. **A script the user can rerun.** One file, with the ranges at the top.

## When to use it

Use it when a decision turns on a number that depends on other uncertain numbers:
revenue, cash, cost, a delivery date, capacity, the size of a market, the return on
an investment.

Do not use it for a question with no number at the end, for a single estimate that
needs no model, or when a fact can simply be looked up.

## What you need

- **A way to run Python 3 with numpy.** Check before you start. If numpy is missing,
  ask before installing anything. If you cannot run code at all, say so and stop
  after step 3: hand over the model and the ranges, and do not produce odds. Never
  estimate simulation results in your head and present them as simulated.
- **Nothing else.** No hosted service, no account, no other library. Use scipy or a
  plotting library only if the user asks for something that needs one.

## The method

Agree steps 1 to 3 with the user. Do not skip them, because a wrong question,
a wrong model or an invented range makes everything after it worthless.

If the user says not to ask questions, do not ask. Write the decision, the model and
any range you had to supply as your own assumptions, mark each "assumed, correct
me", carry on, and put them all in the report.

### 1. Agree the decision and the outcome

State back, in a few lines the user can correct in one reply:

- **The decision.** What will the user do differently depending on the answer?
- **The outcome.** The one number that decides it, with its unit and its time basis
  (cash at month 36, in dollars; launch date; profit per month once steady).
- **The target.** The value that makes the answer "yes". The headline result is the
  chance of reaching it. If the user has none, propose one and say you proposed it.
  If the user names more than one ("at least break even, ideally 10,000"), report
  the chance of each.

### 2. Agree the model

Write the model as a short list of steps from the inputs to the outcome, in plain
language, with the order in which things happen. Mark each input as **uncertain**
(gets a range) or **fixed** (a known value or a choice).

- Build it bottom-up. The outcome should emerge from things that can be counted or
  measured (visitors, conversion rates, prices, hours, unit costs), not from a
  top-level guess.
- Keep it small. Most decisions need ten uncertain inputs or fewer. Add detail only
  where it could change the decision.
- Include the limits: a room that holds 30, a budget that cannot be exceeded, stock
  that cannot go below zero. A limit changes the odds, and it hides how good or bad
  things could have been, so report how often it is reached.
- A fixed value that is the user's choice (the price, the ad budget) is worth
  testing. Plan to run the obvious alternative for each choice in step 6.
- If time matters (cash, queues, anything that accumulates), model it period by
  period and write down what happens in what order within a period, and every lag.
- Say what the model leaves out.
- **Keep pass-or-fail gates outside the model.** Regulatory permission, a required
  partner, a platform approval: anything that switches the whole thing on or off.
  Drawn as a yes/no input it makes the outcomes split into two lumps and the
  ranking of inputs hard to read. Report the odds as conditional on the gate, and
  name the gate as the thing to settle before anything the ranking puts first.
- **Decide whether the owner is paid.** For a solo venture, fixed costs usually leave
  out the owner's wage. Then the outcome is "monthly owner earnings, before owner
  wage", money available to pay the owner, not profit on top of a salary. Put that in
  the outcome's name, not a footnote.

For a business idea, walk the customer journey to find the inputs: how people
arrive (acquisition), how many start using it (activation), what they pay
(revenue), how long they stay (retention), and whether they bring others
(referral). Leave out a stage that does not apply (a lemonade stand has no
retention worth modelling; a one-off info product has none either), and list it in
the report as left out, with the reason. Do not invent an input to fill a stage.

Two ways this walk goes wrong:

- **Counting the same person twice.** A volume built as occasions times reach per
  occasion (stops a month times students a stop, days times visitors a day) counts
  impressions, not people. If a route passes the same five schools four times, the
  same student is already in the count four times. Multiplying by a repeat-purchase
  term then counts the repeat business a second time, and the answer is inflated
  several-fold with nothing in the script to show it. Fix it in the question: drop
  the repeat term and define each rate per impression ("of the people who walk up on
  a given day, what share buy that day?"), and say in the assumptions what that
  cannot tell apart (many loyal regulars versus a thin stream of one-time buyers).
- **Counting a stage twice.** Before adding a retention or referral multiplier, ask
  whether a stage you already have includes it. At a physical location, word of
  mouth already shows up as more people walking up; a referral term on top counts it
  again. Mark that stage as left out instead.

When retention or referral does matter, keep it simple: retention as orders per
customer (a multiplier of 1 or more) or a lifetime-value multiplier, and referral as
a multiplier on customers. If referral is central and each customer brings in k more
(k below 1), `1 / (1 - k)` is a usable one-number approximation of the chain. Say in
the assumptions that this is an approximation, not a feedback loop.

### 3. Get a range for every uncertain input

Ask for a **90% range**: a low value and a high value such that the user would be
surprised if the truth fell outside them. One time in twenty it is below the low, one
time in twenty above the high. A likely value in between is welcome but not needed.

When the user volunteers "between X and Y", read it as a 90% range and say so in the
assumptions. If they say the value cannot fall outside X and Y, treat X and Y as hard
limits. If they give a likely value, compare it with the middle of the shape you
fitted; if the two are far apart, show the user both and ask which they mean.

- **The ranges are the user's.** Ask for them. If the user wants you to propose
  them, or cannot give one, propose each with a one-line reason, label it as your
  guess, and get a yes. A range you invented and did not show is the most damaging
  error this method has.
- **Propose a range with `calibrated-estimate`.** When you must propose a range the
  user cannot give, produce it with the `calibrated-estimate` skill. Take its low
  and high (5th and 95th percentile) and choose the shape from the table below, by
  what the quantity is. It can name shapes this table does not have (Beta, Triangle,
  Gamma, Exponential): do not copy those across. Its low and high are percentiles,
  so never use them as the hard limits of a Uniform. If it reports a value as
  constant, treat it as fixed. Compare its median with the middle of the shape you
  fitted, as above. Its output is still your guess, not data: label it that way and
  get the user's yes before you use it.
- **Ranges are usually too narrow.** Ask what would have to happen for the truth to
  land outside the range. If that is easy to imagine, widen it.
- **Use data where the user has it.** Past results beat opinion. Say which ranges
  come from data and which from judgment.
- **Ask about inputs that move together.** If two inputs rise and fall together (a
  recession lowers both traffic and conversion), model the shared cause as its own
  input. Otherwise treat inputs as independent and say so.

Choose the shape from what the quantity is:

| The quantity | Shape | How to fit it to a low-to-high 90% range |
|---|---|---|
| Positive, can run high: counts, prices, costs, durations, most rates | Log-normal | Work on the logarithm: centre is the midpoint of ln(low) and ln(high); spread is (ln(high) - ln(low)) / 3.29 |
| Can be negative, roughly symmetric: growth rates, changes, differences | Normal | Centre is the midpoint; spread is (high - low) / 3.29 |
| A share or probability | Log-normal, capped at 1 | As above. If the range comes near 1, fit the normal to ln(p / (1 - p)) instead |
| Hard limits, with nothing known in between | Uniform | Low and high are the limits |
| Something that happens or does not | Yes/no draw | A probability; if that is itself uncertain, give it a range |
| How many of a known pool say yes: buyers among 400 visitors, refunds among 20 sales | Binomial | Nothing to fit: the pool and the rate come from the model |
| A count with no fixed pool: arrivals, failures, referrals | Poisson | Nothing to fit: the expected count comes from the model |

3.29 is twice 1.645, the number of standard deviations from the middle of a normal
curve to its 95th percentile.

Draw whole numbers (binomial or Poisson) when the expected count is small enough
that one more or one fewer matters: one new client a month, twenty buyers. When the
expected count is in the hundreds or more, multiplying the pool by the rate is
enough. Judge by the expected count, not by the size of the pool.

When the model multiplies or adds inputs, apply caps to the result as well: a rate
times a multiplier still cannot exceed 1.

### 4. Write one script

Start from [examples/consulting-practice/practice_model.py](examples/consulting-practice/practice_model.py).
Its `draw_inputs()` handles only log-normal and normal, and caps only the names in
`CAPPED_AT_ONE`: add any other shape you need, and any new share or probability.
Keep its structure:

- **One file.** All ranges in one table at the top, all fixed values in another, so
  changing an assumption is a one-line edit.
- **Arrays, not loops over trials.** Each variable is an array with one value per
  trial. Loop only over time periods. A decision with no time in it (one event, one
  launch) needs no loop at all: delete the example's month loop.
- **A fixed seed**, printed in the output, so a rerun gives the same numbers.
- **Enough trials.** Use at least 100,000. A probability near 50% from 100,000
  trials has a standard error of about 0.16 percentage points, so it is good to
  about 0.3 either way. Print the standard error next to
  every headline probability: the square root of p × (1 - p) / trials.
- **Two random streams, one seed.** Draw the inputs from one stream and everything
  else (monthly noise, whole-number draws) from another, and always draw every
  input, even one you are about to override. A what-if then reuses the same input
  draws, so most of the luck cancels and the difference you report comes mainly
  from the change you made.
- **Print results as text.** Add a chart only if the user wants one.

### 5. Check it before you believe it

These checks are part of the method.

- **Ranges in, ranges out.** Print the 5th and 95th percentile of each sampled input
  and compare them with what the user gave.
- **Work one trial by hand.** Take one set of input values, do the arithmetic
  yourself, and compare with the script. For a model with time in it, work the
  first two or three periods: lags and "which month does this land in" are where
  these models go wrong, and a wrong index still runs and still prints a number.
- **Run a second seed.** If a headline probability moves by more than about three
  times its standard error, use more trials.
- **Test the extremes.** Set a rate to zero, or a cost very high, and confirm the
  outcome moves the way it must.
- **Question a surprising result.** Explain it from the model, or find the bug.

### 6. Find what matters most

Run both of these and compare them:

- **Rank correlation.** With all inputs varying, the rank correlation of each input
  with the outcome. It costs nothing extra: it uses the trials you already have. It
  is unreliable when many trials share the same outcome (a capped or whole-number
  outcome); rely on the swing then.
- **Swing.** Hold one input at the low end of its range, then at the high end, with
  the others still varying on the same seed. Report the difference in the average
  outcome and the difference in the chance of hitting the target. When the model
  has a limit, the second is the better guide.

Report the ranking both methods agree on. Where they disagree, or two inputs are
close, say they are tied. Do not report an order the evidence does not support. As a
yardstick, a rank correlation from 100,000 trials is good to about 0.01, so 0.372
and 0.370 are a tie.

Then run the obvious alternative for each choice in the model (no ad spend, the
lower price) and report how the odds change.

An input ranks high for one of two reasons: the outcome is sensitive to it, or its
range is wide. Both mean the same thing for the user. Learning more about that input
would change the answer most, so that is where to run a test or collect data first.

### 7. Report

Lead with the answer. In this order:

1. **The verdict, in one or two sentences**: the chance of hitting the target, in
   plain words. "About even odds of running out of cash within three years." If any
   range was supplied by you and not confirmed by the user, say in the verdict that
   the odds rest on assumed ranges.
2. **The range of outcomes**: the 10th, 50th and 90th percentile of the outcome,
   and how bad the bad case is: the chance of the event the user fears and its
   typical size.
3. **What matters most**: the few inputs that move the answer, the direction each
   one pushes, and which to test first. Group the ones that barely matter.
4. **What-ifs**: the odds with each choice changed, and any the user asked for.
5. **Assumptions**: the table of ranges and where each came from, each
   interpretation you made where the description was ambiguous, what the model
   leaves out, and that inputs were treated as independent if they were.
6. **How to rerun it**: the file, the command, and where to edit a range.

When the verdict is a shortfall, the next question is "how far off is this?" Do not
answer it by dividing the median cost by the median margin: the median of a ratio is
not the ratio of the medians, and quoting it beside a probability from the same
trials invites a contradiction. Compute the ratio (revenue needed to break even as a
multiple of revenue expected) inside every trial. In trials where the margin is zero
or negative the ratio is meaningless: count those trials as not breaking even, and
report their share beside the percentiles. Take the percentiles over the remaining
trials. A 50th percentile of 3x reads as: the typical trial needs three times its
revenue. When the target is break-even, the share of all trials below 1x should equal
the chance of hitting the target; if it does not, there is a bug.

Write probabilities to the precision the trials support. 50.7% from 400,000 trials
is fine. From 2,000 trials, say "about half".

Say what the result is. It is the consequence of the ranges and the model, and it is
only as good as they are. It is not a forecast with a track record. If one range is
doing most of the work, say so.

## Things that go wrong

- **One number per input.** If the user gives a point value for something they do
  not know, ask for the range.
- **False precision.** Three decimal places on a probability built from guessed
  ranges.
- **Averages hiding the risk.** The average outcome can look fine while a large
  share of trials fail early. Report the chance of the bad event as well.
- **Events on the path.** "Ever ran out of cash" has to be tracked period by period
  inside the loop. It cannot be read from the final value.
- **Simulating past a stopping point** without saying so. If the business would have
  closed, decide with the user whether trials continue, and say which you did.
- **A limit hiding the picture.** When a cap is often reached, the average
  understates what the inputs are doing. Report how often it is reached.

## Worked example

[examples/consulting-practice/](examples/consulting-practice/) holds a complete
case: `brief.md`, a three-year monthly model of a consulting practice with ten
uncertain inputs, and `practice_model.py`, the script that answers its seven
questions.

```bash
python3 practice_model.py
```

It takes about 15 seconds. It prints the chance of a cash-flow hole and of
bankruptcy, the percentiles, both rankings (which agree on the top input and tie the
next two), a what-if, a second seed and the input check.

## Limits

- The ranges come from the user. This method does not look them up.
- It covers models that fit in one short script. A model with hundreds of inputs, or
  one that many people must edit and audit, needs a different tool.
