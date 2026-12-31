# Costs and limits

**Each employee has a budget, and you see what each task cost.** The money is that of the models; `hero_router` reports it with each answer.

```bash
hagent staff          # today and this month, for each
hagent spent          # by day and by role of a model
hagent spent Mira
hagent tasks          # with what each cost
```

Real amounts, measured on 30 December 2026 with the role `expert`:

| Task | Cost |
|---|---|
| a fact from an open document, three calls to the model | $0.0032 |
| 500 words of explanation | $0.0043 |
| a document of one sentence, saved after the yes | $0.0022 |
| a very small issue solved alone, with proof and review, 80 seconds | about $0.07 |

```chart
type  = "bar"
title = "Measured task cost (US cents, role: expert)"
x     = ["Save letter", "Doc lookup", "500-word explain", "Solve issue + proof"]

[[series]]
name = "Cost (cents)"
data = [0.22, 0.32, 0.43, 7.0]
```

What you pay depends on the model that your Hero has behind the role.

<!-- mdbooklet:avoid-break-start -->
## The limits

| Limit | Where | What happens |
|---|---|---|
| `task_usd` | persona, or `--usd` | the task stops |
| `day_usd`, `month_usd` | persona | no new call to a model |
| `max_steps`, `max_minutes` | skill | the task stops |
| `per_day` | right | the call is refused |
| `parallel` | persona | more tasks wait |
<!-- mdbooklet:avoid-break-end -->

| Example | Task | Day | Month |
|---|---|---|---|
| librarian | $0.25 | $2 | $20 |
| coder | $5 | $20 | $200 |

These are guesses of ours. Set your own before you let a coder work alone.

**Know this:**

- It looks before each call whether the limit was reached, not what the next call will cost. **So the last call can go a little over.**
- A day is a day in UTC.
- `hero_router` itself limits nobody. Other programs on your Hero can spend too.
