# The Schemas

The files are in `services/blood_agent/oschemas`: 10 domains, 19 stored types, 58 methods of our own. The generator makes 269 methods from it, with the usual ones for stored types.

**What was tested:** `oschema ids` and `oschema gen` accept them, and `blood check` accepts the 5,000 lines of Blood that come out, with version 0.0.26. `lab tools intent check` finds no error in the `intent.otoml` files. It does warn that they are shorter than its target, and that the generated methods have no sentences yet.

| Domain | Holds | In one sentence |
|---|---|---|
| `persona` | `Persona`, `PersonaVersion` | what the job is |
| `staff` | `Employee`, `StageChange` | who has the job, and how far they may go |
| `work` | `Task`, and `Step` | one piece of work |
| `chat` | `Conversation`, `Message` | talking, where each answer is a task |
| `duty` | `Duty`, `DutyRun` | work that comes back |
| `approval` | `Proposal`, `Rule` | may I do this? |
| `memory` | `Note` | what it learned |
| `shadow` | `Shadow`, `ShadowCase`, `ShadowDraft` | learning from somebody |
| `quality` | `Check`, `Verdict`, `Case` | is it good? |
| `audit` | `Spend`, and `Entry` | what was done, and what it cost |

## Choices you may wonder about

- **`Step` and `Entry` are not stored types,** so there is no method that writes them. See [Security](07_security.md).
- **Arguments of calls are text with JSON.** The schema language has no "any", and rightly so. Beside it stands the hash.
- **`TaskResult` is flat and small.** It is what flows read, and each field costs a flow a check for "is it there".
- **`stages` is a map from skill to stage,** and a skill that is not in it is at `observe`. So a new skill never starts with trust.
- **An `otime` cannot be an index** in the generator of today. For lists by date we read by row number, or by the key of a run, which starts with the moment.
- **Domains need each other in one direction only:** all may use `persona`, some use `work`. The generator refuses circles.

The next chapter draws all of them.
