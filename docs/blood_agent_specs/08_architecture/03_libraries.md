# Libraries

## There already

| Need | Library | Used by |
|---|---|---|
| Methods, sessions, calls to others, streams out and in | `rpcbin` | all services. **Reading a stream from another service has no user yet** |
| Rows | `store` | planner, business, office |
| Commands and hero_proc | `command_line` | all services |
| Cron with time zones | `schedule` and `time`, in the toolchain | nobody of us yet |
| Search in text | FTS5, in the SQLite of the toolchain | nobody of us yet |
| Unknown JSON | `std.json` | |
| Tasks, time limits, cancelling | `std.tasks`, in the language | all services |

## Missing in blood_lib

| Missing | Smallest version | First needed | Useful for others |
|---|---|---|---|
| **A client for models** | the generated types of `aimodels`, and one function: ask, give me the text as it comes, and the result | phase 1 | blood_office, blood_code |
| **Sessions that stay** | open as a person, open again when it ended (10 minutes idle, 24 hours at most), and a time limit on each call: rpcbin has none. `others.blood` of blood_planner is the start | phase 1 | all |
| **Work that lasts** | rows with a state, workers, going on after a restart. Now inside blood_buildmaster | phase 1 | blood_publisher, blood_buildmaster |
| **A chained log** | add a line, check the chain | phase 2 | blood_business, blood_foundry |
| **CEL** | the part that conditions use: compare, `startsWith`, `in`, `size`, and, or, not | phase 2 | flows and screens in Blood |
| **Pack JSON by a schema** | from the shapes of `oschema ids` | phase 3 | the Navigator, blood_code |
| **Search in notes** | an FTS5 table beside `store`, vectors as bytes, nearest by comparing all | phase 6 | blood_communicator, blood_office |

CEL deserves a word. hero_reflex has its own in Rust. We do not copy it: a small one is enough, and an expression that it does not know **is refused at load**, not guessed.

## What Blood itself lacks here

- **No sandbox for programs.** That is one more reason to have no shell.
- **The language moves.** `workspace.blood` names version 0.0.26, and we move on purpose.
- **TLS has not been reviewed by others.** We need none: hero_router does all traffic to outside.
- A check that is good can still fail to build, when `provide` and `scope` stand in one function. Use two.
