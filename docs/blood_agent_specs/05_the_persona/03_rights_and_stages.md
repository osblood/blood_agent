# Rights and Stages

Two questions decide each call. **May this employee do this at all?** That is a right. **May it do it without asking?** That is the stage.

## A right

```toml
[[rights]]
method  = "blood_office.document.document_create"
effect  = "write_own"
only_if = "args.request.path.startsWith('employees/market_researcher/')"
per_day = 10
```

- **What no right names is refused.** There is no default list. A right for less than the call does is none: `document_*` with `read` does not open `document_save`.
- `effect` says what the call does to the world. A method that its schema does not mark `@readonly` and that a profile calls `read` is shown to who loads it, and must be accepted by name.
- `only_if` looks at the arguments, in CEL, the expression language that hflow uses too.
- `after_outside` says what happens when the task has read something from outside: `ask`, the default, or `go`. We use `go` for one method only: [a pull request](../14_open_questions.md).
- The manager gives an employee a part of the rights of the profile, never more.

| Effect | Meaning | Example |
|---|---|---|
| `read` | changes nothing | read a mail, search the web |
| `write_own` | makes something that only it and its manager see | a draft, a document in its own folder, **an edit or a command in its workspace** |
| `write_shared` | changes what others use | a row in the CRM |
| `send_out` | somebody else gets something | a message, a mail, a public page, a pushed branch |
| `spend` | costs money or binds us | an order, an invoice |
| `destroy` | cannot be undone | delete |

**Files and commands are not rights.** They are tools of a skill, and end at the edge of the [room](../07_coding/02_the_room.md). That is why a coder can run a hundred commands without a question, and still not send one letter.

**Some methods can never be a right:** running commands, reading files, containers and Git of hero_system_sal, the secrets and users of hero_router, hero_proc, starting or changing flows in hero_reflex, and everything of blood_agent itself that has to do with staff, stages, approvals and the log. An employee that could change its own rights has none.

## Four stages, per skill

![Four stages: observe, propose, act and report, act](../images/stages.svg)

What a person is asked, for each stage and effect:

| | observe | propose | act_report | act |
|---|---|---|---|---|
| `read` | goes | goes | goes | goes |
| `write_own` | refused | goes | goes | goes |
| `write_shared` | refused | asks | goes, reports | goes |
| `send_out` | refused | asks | goes, reports | goes |
| `spend` | refused | asks | asks | asks |
| `destroy` | refused | asks | asks | asks |

**When the task has read something from outside, every effect above `write_own` asks a person, at every stage.** This is the rule of two from the previous chapter: private data and outside text and sending out are never together without a person.

That sounds strict for a researcher or a coder, whose whole day is outside text. It works because almost all of the work is `write_own`, and because the flow does the sending, with a thing that a person has seen, and not the task that read the pages. **There is one exception:** a proven change may leave as a [pull request in its own repository](../14_open_questions.md).

## Going up and down

- **A new employee starts at `observe`** for each skill. The one exception is `work_along`, where you sit beside it: it starts at `propose`. The manager puts it at `propose` when its trial on examples is good.
- **To `act_report`:** a shadowing with at least 20 cases, 90% the same or better, none harmful.
- **To `act`:** after that, 50 real tasks without a failed check. Many skills should never get there; `stage_max` says so.
- **Down to `propose`, by itself:** a check fails after something was sent, or a person says that the work was wrong. Also after a new major version, and when another model answers for the role than those of the evidence. That is looked at before the calls that this model asks for are made. hero_router takes another model when one does not answer, and that counts too.
- Every change is a row with who, why and which evidence.

**What these numbers say, and what not.** With 18 good cases of 20, the real share can be as low as 70%. With none harmful in 20, one in seven can still be harmful. So the numbers open the door for the manager; they prove nothing. That is why `spend` and `destroy` ask at every stage.

## A yes in advance

When the same question comes each week, the manager can give a rule: this employee, this skill, this one method, with a condition on the arguments, at most 90 days, and a number of uses. A rule without a condition is refused, and a rule never covers `destroy`, nor a task that has read something from outside. At `observe` it does nothing.
