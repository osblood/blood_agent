# Start in five minutes

**Five minutes from install to a hired employee, a live window, a sourced answer, and your first approval.** You need a Hero with `hero_proc` and `hero_router`, and a model behind the role `expert` in `hero_router`. For documents also `blood_office`; for recurring duties `hero_reflex`; for coding, Linux with `bubblewrap` (`/usr/bin/bwrap`).

## 1. Install and start the service

In a checkout of [the repository](https://forge.ourworld.tf/blood_code/blood_agent):

```bash
make run          # build, install hagent in ~/hero/bin, and restart the service
hagent --status   # 0 = running, 3 = stopped
```

The first build also fetches the shared libraries beside this checkout and the Blood compiler if it is not installed yet.

## 2. Load personas and hire your first employees

Load the five starter personas, hire `Mira` (who only reads) and `Kim` (a coder), and promote a skill from `observe` to `propose`:

```bash
hagent load examples/personas     # five profiles (librarian and coder are ready)
hagent personas                   # inspect loaded profiles
hagent hire librarian Mira        # you are Mira's manager
hagent hire coder Kim --all       # coder with its declared rights
hagent stage Kim work_along propose "coding together in a repo"
hagent staff
```

`librarian` and `coder` are `ready`. `bookkeeper`, `mail_assistant`, and `market_researcher` ship as `draft` templates to finish before hiring — a draft cannot be hired.

## 3. Open the Agents window in `hnav`

Launch the native Blood Agent happ in Hero Navigator:

```bash
hnav --app blood_agent/agent
```

<!-- mdbooklet:image width="100%" align="center" caption="The Staff tab in hnav: every hired employee, active tasks, pending approvals, daily/monthly spend, and one-click Pause or Stop everybody." -->
![The Staff tab in the Blood Agent happ showing Mira, Wim, Kim, and Rita](img/02_staff.png)

The window stays organized around seven top-level tabs:

| Tab | What you do there |
|---|---|
| **For you** | Review pending actions, inspect the exact payload and preview, edit arguments if needed, and click **Yes, do exactly this** or **No**. |
| **Staff** | See every employee's state, open tasks, pending approvals, and spend; click **Open** to change trust stages, inspect rights, view duties, and manage memory notes, or **Stop everybody** in an emergency. |
| **Work** | Browse tasks by state (`done`, `waiting`, `failed`), open any task to trace every model/tool step and gate decision, rate answers (**Good** / **Wrong**), or turn a task into a regression example. |
| **Talk** | Start and resume multi-turn conversations with any working employee, with inline approval cards when an employee asks to write or send. |
| **Changes** | Inspect coding changes made in isolated copies: guarded-file warnings, before/after test proofs, unified diffs, and **Ask if it may go out**. |
| **Shadowing** | Review side-by-side pairs when an employee learns beside you (for example on mail), judge which reply is better, and build evidence toward higher trust stages. |
| **Log** | Search and filter the hash-chained audit log by effect and outcome (`ok`, `refused`, `sent`). |

## 4. Chat with an employee and inspect an answer

Open **Talk**, pick **New conversation**, choose `Mira`, and ask a question about your Hero or open documents — or ask the same question from the terminal:

```bash
hagent ask Mira "What is a Hero? Answer in two short sentences and name the source file."
```

<!-- mdbooklet:image width="100%" align="center" caption="The Talk tab in hnav: Mira answers from her knowledge file with an explicit source citation and a one-click 'How it came to this' audit trail." -->
![The Talk tab in hnav showing a conversation with Mira and her cited answer](img/05_talk.png)

Click **How it came to this** (or run `hagent steps 0001` in the terminal) to inspect every model call, tool call, gate decision, and dollar cost behind the answer.

## 5. Approve an action and check the log

When an employee at stage `propose` wants to save over a shared file or send something out, the task pauses and appears under **For you** (and in `hagent mine`):

1. Open **For you** in `hnav` to read the exact document or message and its JSON arguments.
2. Optionally add a note or click **Change** to adjust the arguments, then click **Yes, do exactly this** or **No**.
3. Open **Log** (or run `hagent log` and `hagent log-check`) to verify that every allowed call and every gate refusal was recorded in the hash-chained audit log.

To schedule recurring work for an employee, configure a duty with `hagent duty` (see [Duties](07_duties.md)) and review its schedule and employee memory notes under **Staff → Open**.

## Start and stop the service

`hagent --start`, `--stop`, `--restart`, `--logs`, and `--health` control the daemon under `hero_proc` (process name `hagent`). After a restart or crash, tasks resume from their last persisted step without re-running completed side effects. Data lives in `~/hero/var/blood_agent` with owner-only (`700`) permissions.
