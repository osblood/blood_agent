# Inside, and calling it

**One app with everything in it:** the server, the commands, the schemas, the window and six flows. It listens on one socket, `rpc_bin.sock`, and opens no port.

<!-- mdbooklet:image width="100%" align="center" caption="Blood Agent architecture: callers on the left, the single SQLite-backed binary with its gate, room, and log in the center, and downstream Hero services on the right." -->
![Who asks Blood Agent, and what it calls](svg/parts.svg)

```mindmap
# Blood Agent
- People & Profiles
  - Personas (job rules, rights, limits)
  - Employees (hired instances you manage)
  - Memory (reviewable notes per employee)
- Everyday Work
  - Talk & Ask (one-off questions and chats)
  - Duties (scheduled recurring flows)
  - Coding (beside you or alone on an issue)
- Guardrails in Code
  - Gate (checks rights, CEL rules, trust stage)
  - Closed Room (bubblewrap sandbox, no network)
  - Approvals (human yes on exact arguments)
  - Audit Log (hash-chained, append-only)
- Surfaces
  - Agents happ in hnav (7 views)
  - hagent CLI (terminal and scripts)
  - Editor bridge (ACP over stdio)
```

## One task

1. The task is a row. A worker takes it.
2. The model gets the persona, the procedure of the skill, and the task. It answers, or asks for a call.
3. The gate looks at the call. It goes, it asks a person, or it is refused, and the model is told why.
4. What came back is marked as material, and goes to the model. Then again from 2.

Each step is stored before the next begins. A call that had an effect, and of which the answer was lost in a crash, is **not** made again. The task says so.

A call to another service needs a value that only the gate can make. So a check that somebody forgot does not compile.

## From a job of hproc

A job with the interpreter `ai` is a question for `hagent`. Its output is the answer, and its exit code says whether it went well.

```bash
hproc job submit morning --interpreter ai --exec "Give one good question to begin a meeting with."
hproc job submit look --interpreter ai --agent --persona Kim --dir ~/hero/code/blood_planner \
  --exec "Which tests are missing?"
```

| Options | What happens |
|---|---|
| none | a model answers, without tools. `--aiconfig fast` chooses which |
| `--persona Mira` | that employee does it, with its own model and rights |
| `--agent` | it looks in `--dir`, a Git repository, and changes nothing |
| `--yolo` | it also changes files and runs commands there. What leaves the folder still asks a person |

A job that is stopped takes its task along. One that waits for a yes keeps waiting: see `hagent mine`.

## Call it from another program

Other services and flows use the same methods as `hagent`. A session of a person sees what is theirs.

| Domain | Purpose | Main methods |
|---|---|---|
| `persona` | profiles | `persona_check`, `persona_load`, `persona_prompt` |
| `staff` | employees | `employee_hire`, `employee_stage`, `right_ask` |
| `work` | tasks | `task_start`, `task_wait`, `task_follow`, `task_stop` |
| `approval` | questions | `proposal_mine`, `proposal_decide`, `rule_give` |
| `duty` | recurring work | `duty_give`, `duty_arm`, `duty_fire`, `duty_runs` |
| `chat` | conversations | `chat_open`, `chat_say`, `chat_posture`, `chat_model`, `chat_models` |
| `workspace` | closed rooms | `workspace_open`, `room_show`, `room_try`, `undo_to` |
| `change` | code changes | `change_make`, `change_prove`, `change_ask` |
| `audit` | log & spend | `audit_search`, `audit_check`, `spend_by_day` |
| `quality` | checks & trials | `verdict_give`, `score_get`, `case_from` |
| `shadow` | shadowing | `shadow_start`, `shadow_consent`, `case_judge` |
| `memory` | employee notes | `note_add`, `note_search`, `note_accept` |

An example: **ask the gate, without making the call.** May Mira save a document?

```bash
hrouter call blood_agent staff right_ask '{"question":{"employee_sid":"0001",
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
