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
| May look at the same workspace | yes, when none of its tools can change a file. The first one waits meanwhile |
| May change it | no: one holds it. A helper that changes gets its own copy |
| May have more rights | no |
| How deep | one level. A helper has no helpers |

This keeps the context of the coder small. **It costs more tokens, not fewer,** so the profile must name it in `hands_to`. Our coder does not, to begin with.

**How it works.** The model calls `hand_over` with a name and an assignment. That makes an ordinary task of the colleague, and the first task waits. It holds no worker, so it can wait long, also through a restart. When the colleague is done, fails or is stopped, the first one goes on and gets the answer, marked as material.

- **Who:** only a persona that `hands_to` names, and only when that colleague also works for the person who asked. Else a person would reach through one employee what another keeps from them.
- **Money:** at most what is left of the first task. What the colleague spends counts for that task, and in the day and month of the colleague, not in those of the first.
- **What was read goes along:** outside stays outside. An address that the first one wrote counts as made up by a model, and what the first one saw of private things counts for the second.
- **One at a time.** Two calls in one answer are done one after the other.
- A colleague who is paused does its task when it works again. The first one waits until then, or until somebody stops it.
- A new version of a persona with more names in `hands_to` needs the yes of the manager.

## Review

Who wrote it is the worst judge of it [4]. So a review is **another task, by another employee, with another model**, which gets the issue and the change, not the story of the coder. It has no edit tools. It can run something in the room to show that a case breaks.

**Its answer is an opinion.** It goes along to the person, and does not stop or allow anything. Facts block, opinions inform. A review that says "good" about everything is worth nothing, so we measure it: how often did it name what a person found later?

A review of a pull request of a colleague is the same skill. Its text is then from outside, and placing it as a comment asks a yes.
