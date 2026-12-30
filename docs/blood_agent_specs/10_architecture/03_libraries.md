# Libraries

## There already

| Need | Library | Used by |
|---|---|---|
| Methods, sessions, calls to others, streams out and in | `rpcbin` | all services. blood_agent is the first that reads a stream of another service |
| Rows | `store` | planner, business, office |
| Commands and hero_proc | `command_line` | all services |
| Cron with time zones | `schedule` and `time`, in the toolchain | nobody of us yet |
| Search in text | FTS5, in the SQLite of the toolchain | nobody of us yet |
| Unknown JSON | `std.json` | |
| State and diff of Git, without starting `git` | `git_work`. Its commits do start `git`, so we do not use those | blood_code |
| Commits, clones and pushes by a library (libgit2) | `git` of hero_system_sal | hero services |
| Finding repositories, staying inside a folder | `code_tree`, `drive` | blood_code |
| Skills in Markdown | `skill_book` | blood_code |
| Starting a program, live output, stopping | `cmd` and `op` of hero_system_sal | hero services. **From Blood no user yet** |
| Tasks, time limits, cancelling | `std.tasks`, in the language | all services |

## Missing in blood_lib

| Missing | Smallest version | First needed | Useful for others |
|---|---|---|---|
| **A client for models** | the generated types of `aimodels`, and one function: ask, give me the text as it comes, and the result | phase 1 | blood_office, blood_code |
| **Sessions that stay** | open as a person, open again when it ended (10 minutes idle, 24 hours at most), and a time limit on each call: rpcbin has none. `others.blood` of blood_planner is the start | phase 1 | all |
| **Work that lasts** | rows with a state, workers, going on after a restart. Now inside blood_buildmaster | phase 1 | blood_publisher, blood_buildmaster |
| **A chained log** | add a line, check the chain | phase 2 | blood_business, blood_foundry |
| **CEL** | the part that conditions use: compare, `startsWith`, `in`, `size`, and, or, not | phase 2 | flows and screens in Blood |
| **Pack JSON by a schema** | from the shapes of `oschema ids` | phase 4 | the Navigator, blood_code |
| **A room** | an argument list for bubblewrap from a small record, and the tests that try to get out | phase 3 | blood_code, blood_buildmaster, blood_foundry |
| **A patch** | find a place by its text, exactly one | phase 3 | blood_code, blood_office |
| **ACP** | JSON lines over standard input and output | phase 3 | blood_code |
| **Search in notes** | made in `server/memory_rules.blood`, 40 lines, without an index: nobody has more than 500 notes | when a second one needs it | blood_communicator, blood_office |

CEL deserves a word. hero_reflex has its own in Rust. We do not copy it: a small one is enough, and an expression that it does not know **is refused at load**, not guessed.

## What Blood itself lacks here

- **No sandbox for programs.** bubblewrap does it, and it must be on each Hero: a small package to install.
- **`blood check` wants to write in its package cache,** and without one it goes to the network. In the room it gets a copy of its own.
- **The language moves.** `workspace.blood` names version 0.0.28, and we move on purpose.
- **TLS has not been reviewed by others.** For models we need none: hero_router does that traffic. A push to the Forge does need it: through hero_system_sal, which has its own.
- A check that is good can still fail to build, when `provide` and `scope` stand in one function. Use two.
