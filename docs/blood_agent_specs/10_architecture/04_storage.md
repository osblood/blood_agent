# Storage

One SQLite file, `~/hero/var/blood_agent/blood_agent.sqlite`, through the library `store`. Large texts lie beside it as files, named by their hash.

| What | Rows | Kept |
|---|---|---|
| Personas and versions | some tens | for ever |
| Employees, stages | some tens | for ever |
| Tasks | hundreds a day | 1 year |
| Steps | ten per task | 90 days. Then the short form: what, cost, outcome |
| Large texts, pages | beside the steps | 30 days |
| Workspaces | a folder beside the file | until no change waits, at most 7 days |
| Output of commands, snapshots | beside the steps | 30 days, or until the workspace goes |
| Changes with their proofs | tens a day | 1 year |
| Duty runs, proposals | tens a day | 1 year |
| Log of effects | some per task | for ever |
| Notes | hundreds per employee | see the profile |
| Shadow cases | hundreds | 90 days after the end |

The days are a proposal. They can be changed per Hero, and never below what the log needs.

- **`Step`, `Entry`, `Command` and `UndoPoint` have their own tables**, not made by `store`, because no method may write them.
- **What an employee makes is not here.** A document lies in blood_office, a mail in blood_communicator. We keep where it is.
- A call with an effect is written in two transactions: *sent* before it, the outcome after it. Between them no transaction is open.
- **Disk is the first thing that runs out,** with builds. Each workspace has a limit, and all together too; when it is reached, no new copy is made.
- No settings in files. The few there are, are settings of hero_router.
