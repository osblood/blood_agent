# A Duty

**A duty is standing work of one employee: a flow of hero_reflex, and a frame around it.** hero_reflex has the clock, checks the flow and runs it. blood_agent says if it may run now, as whom, for how much, and what came of it.

| | hero_reflex | blood_agent |
|---|---|---|
| When | the clock | which moment, in which time zone, and if it is still allowed |
| What | runs the steps, retries, cleans up | does the steps that need judgement, as tasks |
| Rights | refuses methods outside the list it was given | makes that list from the rights of the employee |
| A person | cannot wait for one | asks, waits, and starts the next flow |
| Failure | says that a run failed | tells the manager, counts, pauses the duty |
| Memory | keeps a run for 24 hours | keeps what was made and until where it looked |

## The fields

| Field | Meaning |
|---|---|
| `flow`, `inputs` | `<service>/flows/<name>`, and fixed values for it |
| `start`: `clock`, `event`, `hand` | `cron` with `zone`, or the source of an event |
| `overlap`: `skip`, `queue`, `replace` | the last one is still running. Standard: skip |
| `catch_up`: `none`, `last`, `all` | the Hero was off. Standard: one run |
| `max_minutes`, `max_usd` | limits for one run |
| `tell`, `tell_good` | who hears it. Standard: only when a person is needed |
| `give_up` | pauses itself after so many failures in a row. Standard: 3 |
| `mark` | what the last good run left for the next: usually a date |

## Who starts it

1. The manager makes the duty (`duty_give`) and calls `duty_arm`. Only a flow that a program carries can be used: a stored one can change afterwards. The flow is checked, and each method in it must be covered by a right. If not, it is refused there, and not on Monday morning.
2. blood_agent sets **one moment** in `hero_reflex.schedule`: the next time it is due, as a cron line for exactly that minute, in UTC. The flow is `duty_start`, with the name of the duty and that moment as inputs.
3. At that moment `duty_start` calls `duty_fire`. blood_agent looks: still employed, not paused, inside its hours, money left, last run finished? It writes a `DutyRun` with the key `<duty>/<moment>`, sets the next moment, and lines up the real flow. A moment later that is started, with a list of the services **and** a list of the methods it may call: a service that is missing in the list of methods would stay open.
4. When hero_reflex says nothing two minutes after the moment, blood_agent starts the run itself. The key makes both together one run.

**Why one moment at a time, and not a weekly cron?** The schedule of hero_reflex knows only UTC, so "Monday 07:00" would move by an hour twice a year. It also gives the flow neither the time it was due nor a list of allowed methods. This way needs no change there. When hero_reflex has zones, step 2 becomes simpler.

![A week in the life of a duty](../images/duty_week.svg)
