# Contributing

Issues and pull requests are welcome. We do not promise a response time.

Keep a change to one thing. If you change a skill, say what you asked an agent to
do with it and what happened.

Before opening a pull request, run:

```bash
python3 scripts/validate_skills.py
python3 scripts/check_example.py
```

The first needs only Python. The second runs the example and needs numpy. CI runs
both.

If you change the example's numbers, update the table in the README and the
expected values in `scripts/check_example.py`.

Contributions are licensed under Apache-2.0.

Contact: innovate@kromatic.com
