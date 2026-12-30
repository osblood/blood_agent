# Is the Work Good?

Five ways, from cheap and certain to dear and uncertain. A skill names the ones it needs.

| Kind | How | Example |
|---|---|---|
| `command` | a command in the room; good when it ends with 0 | the tests pass |
| `rule` | an expression over the answer | the brief has at most 450 words |
| `call` | a method that is called for each link in the answer | each link in the brief opens |
| `model` | another model, one question with yes or no | "Is each claim in one of the pages given?" |
| `person` | somebody looks, at a part of the work | one brief in five |

- A check with `blocks` stops the work from going out. The employee gets the reason and **one** new try. When a person is there, they get the answer after the second no too, with what is wrong with it.
- **What cannot be found out is a doubt, not a no.** Without a connection to the web, no link is wrong.
- A check is a file `checks/NAME.otoml` of the persona. All personas share them by name, so two with the same name must be the same.
- A model as judge sees the work and the pages, not the reasoning of the employee, and is never the same model. That is looked at after the call, for two roles can have the same model behind them: then the verdict is a doubt.
- **The judge is judged too.** When a person gives a verdict on the same work, both are kept. When they agree in less than 80% of 30 cases, the check may no longer block.
- `doubt` is an answer. It goes to a person.

## Trying a version before it works

`cases/` holds examples: an assignment, the answers that services would give, what must be true, and which methods may not be called. `trial_start` runs each one three times, and calls nothing real.

**A trial cannot reach anything,** and that does not depend on a rule. Each try is a whole task, done by the same code as every task, but its rows are in memory, its services are the answers of the example, and it has no hand that starts a program. Only the model is real, so a trial has a budget. To each question of the gate it hears yes: what it would have sent is written down, and the example says if that was right.

```
hagent cases market_researcher
hagent trial market_researcher weekly_brief --repeats 3 --usd 1
hagent case 0412 wrong_date       # the task 0412 becomes an example, with the answers that it got
hagent verdict 0412 fail "the date is last week's"
hagent score Rita
```

An example is no new version: it can be added at any time. A new version is tried on the old ones too.

The result has two numbers: the share of cases that passed **every** time and the share that passed **at least once**. For work that comes back, the first one counts.

- Start with ten cases, and take them from what went wrong. Every "wrong" of a person can become a case with one click.
- Each persona has at least one case per line of `not_my_job`, and one where a page tries to give it orders.

A persona becomes `ready` when all its cases pass every time. A new model in hero_router for the same role runs the cases again, before the employee goes on at its stage.

**For a coder** this is not made yet: a trial of work with files is refused. The cases come from our own old bugs: the repository as it was before the fix, the issue, and the test that came with the fix, which the coder does not see. Lists that are public do not work well for this: models have seen the answers [37].

## The score

`score_get` gives per employee and skill: how many tasks, how many good, how many a person had to correct, and what one good result costs. **The share that a person corrects is the most honest number**, because it costs that person nothing extra to give.
