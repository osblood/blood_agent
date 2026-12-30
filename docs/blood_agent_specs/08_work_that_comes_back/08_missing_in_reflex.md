# What Is Missing in Reflex

Read in the code of hero_reflex at `3cd8f75` and asked of the program that runs here. **Nothing on this list blocks us:** for each there is a way around, in blood_agent. The last column says if we would ask for it.

| Need | Today | Our way around | Ask for it? |
|---|---|---|---|
| **A time zone** in a schedule | cron in UTC | one moment at a time | **yes**, small |
| **Rights on a schedule** | `run_flow` takes `allow_services`, `allow_methods`, `allow_mutating`. A schedule does not pass them on | the clock starts only `duty_start` | **yes**, small |
| The rights on `run_rerun` | they are not kept with the run, so a second run has none | blood_agent never uses `run_rerun` | **yes**: a run with limits, done again, has none. Only this Hero and administrators can do that |
| **The time it was due, and the last run,** as inputs | not given | in the inputs, as we set each moment | yes |
| **A flow of a service in a schedule** | `run_flow` takes `<service>/flows/<name>`, `schedule_save` refuses it | we store `duty_start` there, under our name | **yes**, small |
| All calls of a flow from `check_document` | it lists only the steps at the top | we read the flow as JSON, with all its parts | later |
| **Start by an event** | a trigger can name a flow, but nothing starts it: `event_raise` only gives back which triggers match | blood_agent follows `event_follow` and starts it | **yes**: the field is there and does nothing |
| **Wait for a person** inside a flow | not there | two flows with a proposal between | no. Two flows are better |
| Conditions on arguments in the list of allowed methods | only names | the flow is a fixed file that was checked; its inputs come from us | no |
| **A key on `run_flow`,** so that a second start does nothing | not there | the key of `DutyRun`, written before, and a label for each start that we look for | yes |
| **A limit on money** per run | not there. Only the coordinator has one | models are used in tasks, which have limits | later |
| Tell about a start that was refused, an `unknown` run, and a run that went on after a restart | only `failed` and `done` | blood_agent asks for the state | yes |
| Tell through blood_communicator | hero_communicator only, which does not run on this machine | blood_agent tells by itself | yes, together with a notification service in Blood |
| Keep runs longer than 24 hours | a setting for all | `DutyRun` keeps what matters | no |
| Go on from the step that failed | only from the start | keys: finished tasks give their answer at once | later |
| The time now, in an expression | not there | `today` as an input | no |
| Start under another identity than this Hero or an administrator | not there | blood_agent starts it, for a person | see [Security](../09_security.md) |

**Not of Reflex, but needed for the first example:** on this machine hero_router has no model for searching the web (`ai_role_list` has no role `web`). The method exists. Without a connection for it, `weekly_brief` fails at its first step.
