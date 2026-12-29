# Manager, Hours and Budget

## Everybody reports to a person

| Role | Who | Does |
|---|---|---|
| **Manager** `reports_to` | a person on this Hero, required | gives rights and stages, answers proposals, hears about failures, can stop it |
| **Deputy** `deputy` | a person, optional | gets a proposal when half of its time is over |
| **Owner** `owner` of the profile | a person | answers for the text and the rights of the persona |
| **Works for** `works_for` | persons | may give it tasks. They cannot change it |

When the manager leaves the Hero, the employee is paused, not handed to an administrator. An employee nobody answers for should not work.

An employee is never the manager of another one. It may give it work, when `hands_to` names that persona. Then the second task has the rights of the second employee, the budget of both counts, and `trust` goes with it: what came from outside stays from outside.

## Hours

`hours` says when an employee may **start by itself**: the zone, the days, from and until. A person can ask at any time. There is a practical reason and a human one: a proposal at 3 in the morning is answered by nobody, and a mistake then is seen by nobody.

A duty that is due outside the hours waits until they start, and is then late by a known time.

**With you beside it** the hours do not count, and you answer the questions. The budget does count: see [Live or Alone](../06_live_or_alone.md).

## Budget

| Limit | Where | What happens |
|---|---|---|
| `max_steps`, `max_minutes` | skill | the task stops and says how far it came |
| `task_usd` | employee | the same |
| `day_usd`, `month_usd` | employee | no new tasks. At 80% the manager hears it |
| `max_usd` | duty, all tasks of one run | the run fails |

**The check is before the call, not after.** The most that a call can cost is known: the text that goes in, and the longest answer that is allowed, times the price in the catalogue of hero_router. When that does not fit in what is left, the call is not made. Afterwards the real cost goes to the row, as hero_router reports it (`cost_nano_usd`).

Two things to know. hero_router itself limits nobody: other programs can still spend. And a search on the web may cost something that hero_router does not count for us; those have a number per day in the rights.

## When it must ask

`escalations` are written in words and are part of the prompt: "when two reliable sources contradict each other, ask the manager". They are the model's own judgement, so they are no protection. What must never happen is in the rights.

An escalation is a proposal of the kind `answer`: a question, and the task waits.
