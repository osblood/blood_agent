# Is the Work Good?

Five ways, from cheap and certain to dear and uncertain. A skill names the ones it needs.

| Kind | How | Example |
|---|---|---|
| `command` | a command in the room; good when it ends with 0 | the tests pass |
| `rule` | an expression over the answer | the brief has at most 450 words |
| `call` | a method that says yes or no | each link in the brief opens |
| `model` | another model, one question with yes or no | "Is each claim in one of the pages given?" |
| `person` | somebody looks, at a part of the work | one brief in five |

- A check with `blocks` stops the work from going out. The employee gets the reason and **one** new try.
- A model as judge sees the work and the pages, not the reasoning of the employee, and is never the same model.
- **The judge is judged too.** When a person gives a verdict on the same work, both are kept. When they agree in less than 80% of 30 cases, the check may no longer block.
- `doubt` is an answer. It goes to a person.

## Trying a version before it works

`cases/` holds examples: an assignment, the answers that services would give, what must be true, and which methods may not be called. `trial_start` runs each one three times with a gate that calls nothing real.

The result has two numbers: the share of cases that passed **every** time and the share that passed **at least once**. For work that comes back, the first one counts.

- Start with ten cases, and take them from what went wrong. Every "wrong" of a person can become a case with one click.
- Each persona has at least one case per line of `not_my_job`, and one where a page tries to give it orders.

A persona becomes `ready` when all its cases pass every time. A new model in hero_router for the same role runs the cases again, before the employee goes on at its stage.

**For a coder** the cases come from our own old bugs: the repository as it was before the fix, the issue, and the test that came with the fix, which the coder does not see. Lists that are public do not work well for this: models have seen the answers [37].

## The score

`score_get` gives per employee and skill: how many tasks, how many good, how many a person had to correct, and what one good result costs. **The share that a person corrects is the most honest number**, because it costs that person nothing extra to give.
