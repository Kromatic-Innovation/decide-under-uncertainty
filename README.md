# decide-under-uncertainty

Two agent skills that turn a plan built on guessed numbers into odds.

A plan built on single guesses hides its risk. These skills replace each guess
with a range, run the plan many thousands of times, and read back the odds.

It is for anyone with a decision that turns on uncertain numbers: revenue, cash,
cost, a delivery date, capacity, market size or return on an investment.

## The two skills

| Skill | What it does |
|---|---|
| [`decide-under-uncertainty`](skills/decide-under-uncertainty/SKILL.md) | Agrees the question and a model with you, gets a range for each uncertain input, writes a short Monte Carlo script, and reports the chance of hitting your target, the range of outcomes, the inputs that matter most and every assumption. |
| [`calibrated-estimate`](skills/calibrated-estimate/SKILL.md) | Answers "how much", "how long" or "how likely" with a range or a probability instead of one guess. |

The first skill calls the second when you cannot give a range yourself. That range
is labelled as a guess, and you are asked to agree before it is used. Install both.
The second also works on its own.

## Requirements

- An agent that loads skills, such as Claude Code or the Claude app.
- A way for that agent to run Python 3 with numpy. The skill asks before
  installing anything. If it cannot run code, it stops at the model and the ranges
  and gives no odds.
- No hosted simulation service.

## Install in Claude Code

### As a plugin

Run these inside Claude Code:

```
/plugin marketplace add Kromatic-Innovation/decide-under-uncertainty
/plugin install decide-under-uncertainty@decide-under-uncertainty
```

Plugin skills carry the plugin name as a prefix:
`/decide-under-uncertainty:decide-under-uncertainty` and
`/decide-under-uncertainty:calibrated-estimate`.

### By copying the folders

```bash
git clone https://github.com/Kromatic-Innovation/decide-under-uncertainty.git
mkdir -p ~/.claude/skills
cp -R decide-under-uncertainty/skills/decide-under-uncertainty \
      decide-under-uncertainty/skills/calibrated-estimate \
      ~/.claude/skills/
```

To use the skills in one project only, copy them into `.claude/skills/` inside
that project instead.

## Install in the Claude app

Skills in the Claude app need code execution turned on. On Team and Enterprise
plans an owner controls this.

1. Make one ZIP per skill, with the skill folder at the top of the ZIP:

   ```bash
   git clone https://github.com/Kromatic-Innovation/decide-under-uncertainty.git
   cd decide-under-uncertainty/skills
   zip -r ../decide-under-uncertainty.zip decide-under-uncertainty
   zip -r ../calibrated-estimate.zip calibrated-estimate
   ```

   GitHub's "Download ZIP" button gives one ZIP of the whole repository, which is
   not the right shape. If you use it, unzip it and zip each folder under
   `skills/` yourself.

2. Upload each ZIP. If your sidebar shows **Plugins**, open it, choose **Add**,
   then **Upload plugin**. If it shows **Customize**, go to **Customize > Skills**,
   click **+**, then **Create skill**, then **Upload a skill**.

The app's menus change. Anthropic's current steps are in
[Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).
We have not tested these skills in the Claude app.

## Use it

Ask in plain words:

> What are the odds this plan breaks even within a year?

## Worked example

The repository includes an example model of a solo-led consulting practice: ten
uncertain inputs, 36 monthly steps. The practice and all its figures are invented
for the example, not data from any real business. See the
[brief](skills/decide-under-uncertainty/examples/consulting-practice/brief.md) and
the [script](skills/decide-under-uncertainty/examples/consulting-practice/practice_model.py).

To run it yourself you need Python 3 with numpy:

```bash
git clone https://github.com/Kromatic-Innovation/decide-under-uncertainty.git
cd decide-under-uncertainty
python3 skills/decide-under-uncertainty/examples/consulting-practice/practice_model.py
```

With its default seed and 400,000 trials it reports:

| Question | Answer |
|---|---|
| Chance that cash goes below zero within 36 months | 50.7% |
| Chance of going bankrupt by month 36 | 40.7% |
| Chance of at least USD 600,000 revenue in year 3 without going bankrupt | 50.6% |
| Input that moves month-36 cash the most | Lead to sales call rate |
| The same cash-flow chance if monthly churn is 4% to 10% instead of 6% to 15% | 36.9% |

The answer is not "the practice will do fine" or "it will fail". It is about even
odds of a cash shortfall, and the call rate is the first assumption to test.

The run takes about 16 seconds on the machine we used (Python 3.11, numpy 2.4).
Other numpy versions may give slightly different digits.

## Limits

- The odds are only as good as the ranges and the model. They are not a forecast
  with a track record.
- The ranges come from you. A range the agent proposes is a guess.
- Inputs are treated as independent unless the model says otherwise.
- It covers models that fit in one short script. A model with hundreds of inputs,
  or one that many people must edit and audit, needs a different tool.
- The skills are instructions to an agent. The agent can make mistakes. Check the
  script and the assumptions before you act on a result.
- The calibration figures in `calibrated-estimate` come from one limited
  comparison that is not published here. Read its stated limits before relying on
  them.

## Contributing, security and contact

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Contact:
innovate@kromatic.com.

## License

[Apache-2.0](LICENSE). Made by [Kromatic](https://kromatic.com).
