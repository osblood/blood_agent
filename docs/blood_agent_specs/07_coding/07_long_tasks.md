# Long Tasks, Helpers, Review

## Long tasks

Agents that work long fail in two ways: they do too much at once, and they say too early that they are done [3].

- **`todo` is in the row,** not in the conversation. It survives a shorter context and a restart, and you see it.
- **One thing at a time.** A task that needs more than `max_minutes` ends with what is done and what is left. The next task reads that, with a fresh context. A flow can repeat this, with a limit.
- **The task goes on after a restart** from its steps. A command that ran is not run again by itself: the model hears that it was interrupted.
- The limits of the skill count for all of it. At 80% it hears that it should finish.

## Helpers

A coder can hand over: "find all places that call this". That is an ordinary task, with `trust` and budget of the first.

| | |
|---|---|
| May look at the same workspace | yes, at the same time |
| May change it | no: one holds it. A helper that changes gets its own copy |
| May have more rights | no |
| How deep | one level. A helper has no helpers |

This keeps the context of the coder small. **It costs more tokens, not fewer,** so the profile must name it in `hands_to`. Our coder does not, to begin with.

## Review

Who wrote it is the worst judge of it [4]. So a review is **another task, by another employee, with another model**, which gets the issue and the change, not the story of the coder. It has no edit tools. It can run something in the room to show that a case breaks.

**Its answer is an opinion.** It goes along to the person, and does not stop or allow anything. Facts block, opinions inform. A review that says "good" about everything is worth nothing, so we measure it: how often did it name what a person found later?

A review of a pull request of a colleague is the same skill. Its text is then from outside, and placing it as a comment asks a yes.
