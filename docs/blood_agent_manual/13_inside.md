# Inside, and calling it

**One program with everything in it:** the server, the commands, the schemas, the window and six flows. It listens on one socket, `rpc_bin.sock`, and opens no port.

<!-- mdbooklet:image width="100%" align="center" caption="Blood Agent architecture: callers on the left, the single SQLite-backed binary with its gate, room, and log in the center, and downstream Hero services on the right." -->
![Who asks Blood Agent, and what it calls](svg/parts.svg)

## One task

1. The task is a row. A worker takes it.
2. The model gets the persona, the procedure of the skill, and the task. It answers, or asks for a call.
3. The gate looks at the call. It goes, it asks a person, or it is refused, and the model is told why.
4. What came back is marked as material, and goes to the model. Then again from 2.

Each step is stored before the next begins. A call that had an effect, and of which the answer was lost in a crash, is **not** made again. The task says so.

A call to another service needs a value that only the gate can make. So a check that somebody forgot does not compile.

## Call it from another program

Other services and flows use the same methods as `hagent`. A session of a person sees what is theirs.

| Domain | For | The main methods |
|---|---|---|
| `persona` | profiles | `persona_check`, `persona_load`, `persona_prompt` |
| `staff` | employees | `employee_hire`, `employee_stage`, `employee_pause_all`, `right_ask`, `tool_list` |
| `work` | tasks | `task_start`, `task_wait`, `task_follow`, `task_say`, `task_stop` |
| `approval` | questions | `proposal_mine`, `proposal_decide`, `rule_give` |
| `duty` | work that comes back | `duty_give`, `duty_arm`, `duty_fire`, `duty_runs` |
| `chat` | conversations | `chat_open`, `chat_say`, `chat_posture` |
| `workspace` | folders and commands | `workspace_open`, `room_show`, `room_try`, `undo_to` |
| `change` | what comes out of coding | `change_make`, `change_prove`, `change_ask`, `change_publish` |
| `audit` | log and money | `audit_search`, `audit_check`, `spend_by_day` |
| `quality` | checks on the work, trials of a version, scores | made |
| `shadow` | learning beside a person, for mail | made |
| `memory` | notes that an employee keeps | made |

An example: **ask the gate, without making the call.** May Mira save a document?

```bash
hero_router call blood_agent staff right_ask '{"question":{"employee_sid":"0001",
  "skill":"look_up","method":"blood_office.document.document_save","args":"","trust":"person"}}'
```

```json
{"allowed":false,"why":"the right is for less than this call does: write_shared","yes_by":""}
```

To give work from a program, call `task_start` with a `key` of your own. The same key gives the same task, so a call that is made twice does the work once.

The generated methods that write a row, such as `proposal_set`, are closed for everybody. One of them could turn a no into a yes. Only the examples and checks for trials are open, for an administrator.

## Who acts

**Another service sees the person for whom the work is, and not that an employee did it.** Only the log here knows both. And today a program on your Hero can open a session as any person: `hero_router` asks no proof. So the walls hold for what a *model* wants. They do not hold against a bad program that already runs on your Hero.

For the complete data model and RPC signatures of all 12 domains — rendered directly from `services/blood_agent/oschemas` — see the **Service Schemas** chapter at the end of this manual.
