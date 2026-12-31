# Personas

**A persona is data that is enforced.** Rights, limits and stages are fields that the program holds. Only how it works and how it writes is text for the model.

## One folder is one persona

```text
letter_writer/
├── persona.otoml      the fields
├── instructions.md    how it works, in general
├── skills/write.md    one procedure for each skill
└── knowledge/         files that it can read
```

This one is complete, and passes `hagent check`:

```toml
O:
name    = "letter_writer"
title   = "Letter Writer"
line    = "Writes short letters and saves them as a Word document"
mission = "A letter is ready to sign in a minute, and nothing is saved that you did not see."
version = "1.0.0"
status  = "ready"
not_my_job = ["legal letters", "sending anything"]

[[goals]]
name    = "ready_to_sign"
text    = "The letter can be signed as it is."
measure = "share of letters saved without a correction"

[[skills]]
name        = "write"
text        = "Writes a letter and saves it where it is told"
procedure   = "skills/write.md"
stage_max   = "propose"
max_steps   = 8
max_minutes = 5

[[rights]]
method  = "blood_office.document.document_create"
effect  = "write_own"
per_day = 5

[[rights]]
method  = "blood_office.document.document_save"
effect  = "write_shared"
only_if = "args.request.path.endsWith('.docx')"
per_day = 5

[voice]
languages = ["en"]
tone      = "Warm and short."
signature = "Letter Writer, a virtual employee"

[model]
work = "expert"

[limits]
task_usd  = 0.05
day_usd   = 0.50
month_usd = 5.0
parallel  = 1

[hours]
zone = "Europe/Brussels"
```

| Field | Why |
|---|---|
| `not_my_job` | what it refuses. Writing this is the quickest way to find out that a profile holds two jobs |
| `skills` | one kind of work with one kind of result. Trust is given per skill |
| `rights` | the methods it may call. More in [Trust](06_trust.md) |
| `model` | a role of `hero_router`, such as `expert`. The Hero says which model that is |
| `limits` | dollars for a task, a day and a month, and how many tasks at once |

## Check, load, look

```bash
hagent check letter_writer     # what is wrong. Nothing is stored
hagent load letter_writer      # one, or a folder of them: all, or none
hagent prompt letter_writer    # what a model gets of it, word for word
```

Only an administrator of the Hero loads a persona.

## Hire, change, let go

| You want | Command |
|---|---|
| somebody who only reads | `hagent hire librarian Mira` |
| somebody with every right of the persona | `hagent hire letter_writer Wim --all` |
| what it can call | `hagent tools Mira` |
| the version that is loaded now | `hagent upgrade Mira` |
| the same, when it may do more than before | `hagent upgrade Mira --accept` |
| it stops for a while, and works again | `hagent pause Mira "why"`, `hagent resume Mira` |
| it is gone, its work stays to read | `hagent leave Mira` |

`--all` does not let it do these things alone. It still begins by only looking, and then by asking.

## Inspect an employee and adjust stages in `hnav`

From the **Staff** tab in `hnav`, click **Open** on any employee to review everything enforced from its persona in one view:

- **Mission and 30-day score:** counts of tasks rated **Good**, **Wrong**, **In doubt**, or **Changed by a person**.
- **What it does, and how far it may go:** each skill's current stage versus its `stage_max` ceiling, with inline dropdowns and a required **Why** field to promote or demote a skill without leaving the window.
- **What it may call:** the exact RPC methods, effect levels, CEL `only_if` conditions, and daily call caps granted to the employee.

<!-- mdbooklet:image width="100%" align="center" caption="Staff → Open for Kim (Coder): mission, 30-day quality score, per-skill stage controls capped at stage_max, and granted RPC rights with CEL rules." -->
![Employee detail view for Kim showing skills, stage selector, and allowed RPC methods](img/03_employee_kim.png)
