# Trust

**Two questions decide each call. May it do this at all? That is a right. May it do it without asking? That is the stage.**

<!-- mdbooklet:image width="100%" align="center" caption="The six checks the gate runs on every tool call before anything is logged or executed." -->
![The questions of the gate, from top to bottom](svg/gate.svg)

## Rights

A right names a method, what the call does, a condition, and how often a day. **What no right names is refused.** A right to read does not open a call that writes, also not when its star names it.

| Effect | Means | Example |
|---|---|---|
| `read` | changes nothing | read a document |
| `write_own` | only it and you see it | a new document, a draft, a file in its workspace |
| `write_shared` | changes what others use | save a document over a file |
| `send_out` | somebody else gets something | a message, a mail, a pull request |
| `spend` | costs money or binds you | an order |
| `destroy` | cannot be undone | delete |

**Some things can never be a right:** keys and users, starting programs, changing flows, and the staff, stages, questions and log of Blood Agent itself. An employee that could change its own rights would have none.

## Which services

**An employee can use any service of this Hero that its persona names,** such as `hero_planner.todo.todo_list_full`. Nothing is open by itself: `hagent tools NAME` shows what one really gets.

| | Known to Blood Agent | Every other service |
|---|---|---|
| Which | 17 methods: the web, `blood_office`, and contacts, messages and mail in `blood_communicator` | what the catalog of `hero_router` lists |
| What a call does | written down for each method | read from its name: `todo_list_full` reads, `todo_complete` changes, `comment_create` sends out. An unclear name counts as a change that others see |
| What it gives back | private, or from outside, as it is | **private and from outside**: after it, every change asks a person |
| What you see before a yes | the document, or who gets it | only the values of the call, not what a number in it points to |
| A star, as in `hero_planner.todo.*` | the methods with that effect | the same, but not in a duty: that needs the full name |

When a right says less than the name of a method does, the stronger one counts. `read` on `todo_delete` opens nothing.

**Never open, whatever a persona says:** services that run or guard this Hero (such as `hero_proc`, `hero_router`, `hero_db` and the ledger), domains for keys, users, sessions and administration, and the methods `export`, `seed`, `plan` and `apply`, which read and write files at any path.

<!-- mdbooklet:avoid-break-start -->
## Stages

A stage is per skill. Good at letters does not mean trusted with invoices.

| Effect | observe | propose | later |
|---|---|---|---|
| `read` | goes | goes | goes |
| `write_own` | refused | goes | goes |
| `write_shared`, `send_out` | refused | **asks** | goes |
| `spend`, `destroy` | refused | **asks** | **asks** |
<!-- mdbooklet:avoid-break-end -->

Later are two stages: `act_report` tells you afterwards, `act` only writes it in the log. You can promote a skill in the terminal or directly from **Staff → Open** in `hnav`:

```bash
hagent stage Wim write propose "the first letters were good"
```

- **Everybody begins at `observe`.** At that stage it is refused, and nobody is asked.
- `stage_max` in the persona is the end. The librarian stays at `observe`: it only reads.
- **To come past `propose` an employee needs evidence:** 20 cases of work beside a person who agreed, 90% the same or better, and none that would have done harm (`hagent shadow`). Until then everything that others see asks you.

## Text from outside

When a task has read something from outside, everything above `write_own` asks a person, at each stage. Private data, a stranger's text and a way out are never together without somebody who looks.

**Reading a page can leak too:** an address can carry something with it, as in `https://bad.site/?q=secret`. When a task has read something private, an address that nobody gave it is refused at `observe`, and asks at the other stages.
