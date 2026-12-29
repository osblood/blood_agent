# Conditions and People

The example is: *search the internet, and if that works, make a document, and so on.* These are the four places where it branches, and who decides there.

| Point | Who decides | How |
|---|---|---|
| Is there anything new? | code, then the employee | the date in `mark`; a task with a fixed form |
| Is it good enough? | the employee, `skill = sort_sources` | `enough: bool`, **and** the flow counts by itself: at least 3 pages |
| Is the document good? | the checks of the skill | a rule, a method, another model |
| May it go out? | a person | a proposal |

**A model never decides alone.** `enough` comes from a model, the count of pages from the flow. When one of both says no, it stops.

## Stopping is a good end

`duty_end(nothing=true, why=...)` means: looked, found nothing worth it. It is not a failure, the manager is not disturbed, and `why` can be read in the list. After four times in a row with nothing, blood_agent asks the manager if the duty still makes sense.

## The yes

hero_reflex cannot wait for a person inside a run. One could write a loop that looks each minute. We do not, for three reasons: it holds one of the 64 places for running flows; a run ends after 24 hours at most; and after a restart, a run that was in the middle of a call can end as `unknown`.

So **the flow ends with a proposal, and the yes starts the next flow:**

1. `proposal_open` keeps the title, the reason, the exact document, the next flow with its inputs, and a deadline: 48 hours if nothing is said.
2. The run ends. Nothing waits anywhere, except a row.
3. The person sees the exact thing. They say yes, no, or change it first.
4. On yes, blood_agent checks everything once more: the employee, the rights, and that the document did not change. Then it starts the flow, for the person who said yes.
5. No answer is a no. Half-way the deputy is asked.

## Handing on

One duty can start another: the flow ends with `duty_end`, and the outputs stand in the row. "When the brief is good, make slides of it" is a second duty with `start = event`, that listens to the first. We keep it at that: a chain of small flows, each with its own rights, is easier to stop and to read than one large one.
