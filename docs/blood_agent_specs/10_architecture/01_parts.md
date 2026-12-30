# The Parts

One program, `blood_agent`, with its schemas, flows and screens inside, as every Hero service in Blood. It listens only on `rpc_bin.sock`.

```text
blood_agent/
├── services/blood_agent/       goes into the program
│   ├── service.otoml
│   ├── oschemas/<domain>/      the contract: 12 domains
│   ├── flows/<flow>/           duty_start, and the examples
│   └── happs/staff/            the screens
├── gate/                       may this call be made? It can do nothing else
├── room/                       the walls around a command, as a command line, and the forty ways out
├── server/                     the package with `main`
│   ├── main.blood              wiring, workers, own commands
│   ├── <domain>_live.blood     the methods
│   ├── <domain>_rules.blood    what a row must obey
│   ├── turn.blood              one task, from start to answer
│   ├── tools.blood             methods as tools for a model
│   ├── files.blood             read, search, patch; each in the room
│   ├── runs.blood              the commands, from their row to their end
│   ├── pictures.blood          going back
│   ├── place.blood             what the room of a workspace holds
│   ├── forge.blood             fetch, push, open a pull request; the only one with the key
│   ├── copies.blood            own copies: made, used, put away
│   ├── change_git.blood        the commit, its files and diff, a command on a clean copy
│   ├── talk_window.blood       the plain terminal
│   ├── editor_window.blood     ACP, the window for editors
│   ├── money.blood             limits and what was spent
│   ├── clock.blood             moments, zones, hero_reflex
│   └── log.blood               steps and the log of effects
├── examples/personas/
└── integration_test/
```

| Package or file | May touch | Why it is apart |
|---|---|---|
| `gate` | nothing. Facts in, answer out | the most tested part. A function without `needs` cannot make a call |
| `turn` | the model, the tools, the store | the only place where a model speaks |
| `tools` | other services, **only through the gate** | |
| `room` | nothing. Workspace and profile in, argument list out | tested like the gate: one wrong word is a hole |
| `files` | folders of workspaces | opens each part of a path without following a link |
| `repo` | the Forge, with a key | the model cannot reach it, only `change_publish` |
| `clock` | hero_reflex | |

**Live and alone use the same workers.** A person who waits comes first: two of the eight places are kept for live tasks.

**Blood helps here.** A function says what it needs, and the compiler refuses the rest. The type for making a call to another service needs a `Passed` value, and only the gate makes one. So a forgotten check is an error when compiling, not a hole. It does not help with data: *which* document is still a check while running.

## Who works when

| Worker | Number | Does |
|---|---|---|
| Methods | 32, from rpcbin | short answers from rows. **No task runs in here** |
| Commands | as many as the profiles allow | run in hero_system_sal, not in our process. We follow their output |
| Tasks | 8 | each does one task at a time, and lets go of it when it waits for a person |
| Clock | 1 | moments, deadlines of proposals, end of shadowing |
| Runs | 1 | asks hero_reflex how the started runs are |

At a start, tasks that were `running` go back in the queue and go on from their steps. blood_buildmaster has this pattern: rows with a state, workers, and `recover`.
