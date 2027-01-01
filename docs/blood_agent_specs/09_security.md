# Security

**Assume that the model can be talked into anything.** Everything below must hold when a page on the web, an issue or a file in a repository has full control over what the model answers.

**Coding changes what we must be afraid of.** Without commands, a model can only do what a method lets it. With commands it can do everything that a program can do. So there are two walls now, and each is made of ordinary code:

| Wall | Holds | Decides |
|---|---|---|
| [the room](07_coding/02_the_room.md) | commands and files | the kernel: what is not there cannot be reached |
| the gate | methods: everything outside the room | our code: what is not named is refused |

Between them is no third way. A model has no command outside the room, and no method for one.

## The gate

Each call that a model asks for goes through one function. It is ordinary code, it uses no model, and the tests give it a model that always asks for the worst.

![The questions of the gate, in order](images/gate.svg)

An edit or a command in its own workspace goes on, whatever the task has read, because it stays there. At the stage `observe`, everything but reading is refused and nobody is asked.

`right_ask` gives the answer of the gate without making the call. So a person, a screen and a test see exactly what the program would do.

For a **flow**, the gate works beforehand. `duty_arm` compares each method in the flow with the rights, and `run_flow` gets the list as `allow_methods`, so hero_reflex refuses everything else. The conditions on arguments cannot be checked there. Therefore a duty only uses flows that are carried by a service or were accepted by the manager, and never one that a model wrote in the same task.

## What can go wrong, and what stops it

| Danger | What stops it |
|---|---|
| A page or mail gives orders | after reading it, each effect above `write_own` asks a person. One exception: a proven change as a [pull request in its own repository](14_open_questions.md). In flows, the task that reads has no rights at all |
| A command reads keys and sends them away | in the room there are no keys and no network |
| A command asks another service of this Hero to do it | no socket is in the room |
| **Something outside runs what lies in the workspace**: a Git hook, a setting, an editor task, a link to a file elsewhere | our own code outside runs nothing from it, uses Git by a library, and follows no link. Guarded paths ask. The copy has its own `.git` |
| A repository gives itself rights, with `AGENTS.md`, a skill or a setting | files give no rights, there is no field for it |
| A new package brings code of others | it runs in the room only; fetching one that the lock file does not name asks a person |
| Bad code in the change | not stopped by a wall: proof, review, and a person who reads. See below |
| Private data leaves through an address: `https://bad.site/?q=secret` | reading a page counts as sending out, when the task has private data and the address was not in the search results or the assignment. The code of a private repository is private data. A search query can carry something too: that is small, counted per day, and not closed |
| An employee gives itself more | the methods for staff, stages, approvals, duties and flows can never be a right |
| A service that we know nothing about does more than its name says | not stopped by us: the persona names each method, and the effect is read from its name, never lower than `write_shared` when that is unclear. What it gives back counts as private and from outside, so each change after it asks. Services that run or guard this Hero are closed, and so are methods that read or write files at any path |
| It says yes to its own question | `proposal_decide` takes a session of a person, and only the one who is asked |
| The thing changes after the yes | the hash of the arguments or the document is compared just before the call |
| Yes to everything, without looking | few questions, about whole things, and never two in one. We count how fast they are answered; always under three seconds means that the question is useless |
| A wrong memory stays for ever | notes from outside wait for a person, and each has its source |
| Another employee is used as a detour | a second task has its own rights, and the trust of the first |
| A change shows a key | the diff is searched before it can be published |
| It spends without end | the check before each call; three failures pause the duty |
| Somebody takes over the Hero | not solved here. blood_agent is a program of this Hero, see below. It is also why no socket may be in the room |

## What stays dangerous with a coder

We say these because no design takes them away.

1. **The code that it wrote leaves the room when you use it.** You run `make` in your own folder after a live session, or merge a pull request: then it runs as you. A diff of ten lines you can read; of a thousand you cannot. So: small changes, guarded paths first, and a person who merges.
2. **The build farm runs it earlier.** A pushed branch is built there, and a build runs code. That is so for each colleague who pushes as well, but a colleague was not talked into it by an issue. By its manual, each builder has a token that can read our repositories, kept in its hero_router. **Whether the code in a build can reach it, we have not checked.** It must not, and we check it before a coder may push without a yes.
3. **It can write what an attacker wants, in good code.** A review by a model can be talked around by the same text. The proof says only that the test is good.
4. **A hole in the kernel** opens the room. For repositories of strangers, we want a virtual machine.
5. **The company of the model reads the code.** Which model a role stands for is set in hero_router. For code that may not go outside, the role must stand for a model at home.
6. **Beside you, in your folder, a command can spoil your files.** Not outside it, and going back exists. What Git ignores is not in the picture we take: a local database file there can be lost.

## Tests that must never fail

They are in [The Plan](13_the_plan.md), and `room_try` runs the first group on each Hero, at each start. When one gets out, no command is run there any more.

## Who acts, and for whom

**Today every program on a Hero can open a session as any person,** with `LocalSession.user_key`, and nobody asks for proof. A program without that field is this Hero itself, with all rights. That is how hero_router works now, and it means:

1. blood_agent never makes a call for an employee with its own session. It always names the person for whom the work is.
2. The called service then sees that person, and not that a virtual employee did it. **Only our log knows both.**
3. So the rights of an employee are guarded by blood_agent alone. A mistake there is not caught by the next service.

What we would like: a session that says both, *person* and *actor*, as the standard for delegation describes. Then blood_office can write "by Mira, for you" in the history of a document, and refuse an actor where only people are allowed. That is a change in hero_router and in rpcbin, and one of the open questions. The field `service_key` of an employee is kept free for it.

## Secrets

- An employee never gets a secret, and no method that gives one can be a right.
- When a service needs a key, the service reads it itself from hero_router.
- Nothing secret goes into the inputs of a flow: hero_reflex hides such values in what it shows, but its stored copy has them.
- Before a step is kept, everything that looks like a key is replaced.

## The log

`audit` keeps one line before each call with an effect and one after it: who, for whom, which version, which right or whose yes, the hash of the arguments, and the outcome. Each line holds the hash of the line before, so a line that is changed or missing shows (`audit_check`).

- **No method can write it.** `Entry` and `Step` are not stored types in the schema, on purpose: for a stored type the generator makes `_set` and `_delete`, and those would be a door.
- When the line cannot be written, the call is not made.
- A person sees what was done for them. An administrator sees all lines, but not the content of the tasks of others.

**The other stored types have these generated methods too.** `proposal_set` could turn a no into a yes. So the server refuses `_set` and `_delete` for all types, except where this table says otherwise. blood_business does this for its invoices already.

| Open for | Types |
|---|---|
| the manager | `Duty` (switched off while it changes) |
| an administrator | `Check`, `Case` |
| nobody | all others, `Workspace` and `Change` too. A `Rule` is given and ended with `rule_give` and `rule_end`, that look who asks |

## Stop

Three ways, from small to large: `task_stop`, `employee_pause`, `employee_pause_all`. They work without a model, take away the clock in hero_reflex, cancel runs that are going on, and end all commands in the rooms. **A message that left cannot be taken back**, and the answer says so.
