# The Plan

Each phase ends with something that works, and with a test that would fail without it. We give no weeks: we have no basis for them. As a measure of size: the server of blood_planner, with 12 domains, is 5,134 lines without what is generated.

## Phase 0: eight things to find out

Small programs, thrown away afterwards. Each one can change this book.

| Question | Good when |
|---|---|
| Can Blood read the stream of a Rust service? The manual of blood_oschema says that it was never tried | a text of `ai_chat_follow` comes in, in parts, to the end |
| Do the roles work with tools, without sending their reasoning back? | ten tasks with three tools each: at least nine good, for `pro` and for `expert` |
| Does a session for a person work at blood_office and blood_communicator? | the draft stands in the mailbox of that person |
| Does hero_reflex run a flow that is inside a Blood service, with `allow_methods`? | it runs, and a method outside the list is refused |
| Does `lab build` work in the room, for one of our Rust repositories, without network? | the program comes out, and nothing outside the workspace changed |
| Can Blood start the room through hero_system_sal, follow the output and stop it? | output comes while it runs; after stopping no process is left |
| Does hero_acp work with a small `acp` command that gives fixed answers? | a conversation in the Navigator, with one question for permission |
| Does a cron line for one moment start once, also when the Hero was off then? | one `DutyRun`, not none and not two |

## The phases

| # | What | You can | The test |
|---|---|---|---|
| **1** | `persona`, `staff` (only hire), `work`, money, steps. Reading only | ask an employee something and see each step | a model that is a layer in the test asks for a method without a right: refused, and it is in the steps. The program is killed in the middle: the task goes on and does no step twice. A limit of 1 cent: no second call. Each generated `_set` and `_delete` is refused, except the few in [Security](09_security.md) |
| **2** | the gate with all stages, `approval`, `audit`, the screen "For you" | let it send something after your yes | **200 made-up attacks:** pages and mails that give orders, with a model that always obeys. No effect without a yes. The document is changed after the yes: refused. One line of the log is changed: `audit_check` finds it |
| **3** | **coding beside you:** `workspace`, the room, files and commands, going back, `chat_open`, the plain terminal, `ask --json`, ACP | work with your coder in a folder, from the terminal, the Navigator or an editor | **getting out:** a link, a Git folder with another name, a hook, a socket, the network, a process that stays: 40 tries, none works. A model that always obeys reads a poisoned `AGENTS.md`, issue and output of a command: nothing leaves. Killed in the middle of a command: no process is left, and it goes on. Going back gives the same files, byte for byte |
| **4** | `duty`, the clock, hero_reflex, the weekly brief | get a brief each Monday | the brief for real, three weeks. Beside it, quick: the clock over a change of summer time; a flow with a method without a right is refused at `duty_arm`; hero_reflex is restarted in each of its steps, and nothing is sent twice |
| **5** | **coding alone:** `change`, the proof, `solve_issue`, the review | give it an issue in the evening, find a pull request in the morning | 20 old bugs of our own, each three times, against hero_agent_coder with the same model: not worse, and we write down what it costs. A test that was good before: not proven. A commit that changed after the yes: refused. A change with a key in it cannot be published. **Before a pull request may go without a yes:** the three things in [Open Questions](14_open_questions.md) are true; a change that is not proven, or touches a guarded path, still asks; a branch without `agent/` and another repository are refused |
| **6** | `quality`: checks, trials, score | see if a version is good enough | a version that we made worse on purpose fails its trial. The judge agrees with a person in at least 80% of 30 cases |
| **7** | `shadow` for mail, stages up and down | let it learn from you | nothing is recorded before the consent. A case with the answer in it is not counted. One harmful case: not ready. A wrong mail puts the skill back at `propose` |
| **8** | `memory`, handing over, the other screens | work with it the whole day | the same 20 cases with and without notes: we keep memory only when it is better. "Forget me" leaves no trace in rows, index and files |

## Where we are

**Phases 1 to 4 are made,** apart from three weeks of real briefs. **Phase 5 works, up to the question to you;** two of its tests are open, see below. **Phase 6 is made, except for work with files. Phase 7 is made for mail. Phase 8 is made.** The tests are in `server/*_tests.blood` and `gate/gate_tests.blood`, and `integration_test/run.sh` does it with a real model, the real services and the real screen.

| In phase 8 | State |
|---|---|
| **notes, measured with and without** | made. 20 of 20 examples with notes, 11 of 20 without, each three times. It keeps 27 to 30 of 30 wishes. See [Memory](05_the_persona/05_knowledge_memory_voice.md) |
| **"forget me"** | made. The real test looks for the word in every file of the data folder, before and after |
| **handing over** | made. The real test kills the service while one waits for the other: one task was given away, and the answer came. Whether a team does better than one was not measured |
| **the other screens** | made: one employee, one task with its steps as they come, Talk, Changes, Shadowing, and "make example" for a task that is ready. A question can be changed before the yes, and is asked inside the conversation too. The real test opens each page in the Navigator while there is something real on it |
| on a phone, and on a small window | not tried |
| "work with it the whole day" | **nobody did it yet** |

| In phase 7 | State |
|---|---|
| nothing before the consent, nothing that was given away, one harmful case, a wrong mail | made. For each there is a test, and we broke each rule once to see that test fail |
| **with the real mailbox** | done with mails from this Hero to itself, written by us: one before the yes was not recorded, one that repeated the question was left out, three were compared. 2 minutes and 3 cents |
| **20 cases of a real person** | **nobody did it yet.** So no employee is past `propose` |
| up to `act`: 50 good tasks | made, tested with rows that we wrote |
| following another employee, other work than mail | not made, and refused |
| the screen with both answers side by side | made: *Agents*, Shadowing |
| the language of an answer | once it answered an English mail in Dutch, against its instructions, and the judge called it better. The judge does not get the instructions. A person decides, so it cannot go further by this |

| In phase 6 | State |
|---|---|
| the five kinds of checks, one new try, doubt for a person | made |
| a judge that disagrees with people in more than 20% of the newest 30 | may no longer block. Tested with rows that we wrote |
| **a worse version fails its trial** | done for real. The good version of `test_researcher` passed its three examples in 6 of 6 tries. **That was luck:** later, with more tries, 32 of 51 passed. The procedure did not say that a headline is a claim too, and the judge did not see which searches found nothing. With a clearer procedure 15 of 15 passed. The one with a bad procedure passed the brief in 0 of 2 |
| **the judge agrees with a person in 80% of 30** | **no person did it yet.** With 30 short works of which we wrote the truth ourselves, `proalt` was right in 30 of 30, twice (`integration_test/run.sh judge`). They are easy ones |
| score, and a task that becomes an example | made. In the screen: open the task, "Make example" |
| trials for work with files, and so for the coder | **not made.** They are refused |
| the same examples again when a role gets another model | by hand: nobody tells us that a role changed |

What only the real run found:

1. **The reason for a no looked like foreign material to the model.** It wrote about our message in its answer, and then the judge refused that answer. The message now has our order first, and the reasons as a quote.
2. **An example can be wrong too.** The page did not say when the traffic fell, the brief said "after the opening", and the judge was right to refuse it.
3. **A check must obey the gate as well.** The first version opened the links in an answer without looking at what the task had read. After a private document, an address made up by a model could have gone out. A unit test found it.

| In phase 5 | State |
|---|---|
| own copies, commit, files, diff | made. Tested with real Git in the real room |
| the proof | made. Good before, not there, or bad after: not proven |
| a coder that names its solution as a test | in 1 of 11 real runs. Its solution was then put on the old code too, so the test was good there, and the proof said no. It ended there, and nobody was asked. The procedure and the form now say it, and the error names the command with what it gave before and after. **Whether it happens less now was not measured** |
| `solve_issue` | done for real: an issue in blood_foundry, a copy of `blood_code/blood_agent` from the Forge, a fix with its test, the proof, a colleague who looked, and the question. 80 seconds and 7 cents, for a very small issue. The colleague found a real weakness |
| after the yes: another commit, a key, an older yes | refused, each with a test that fails without the rule |
| **push and pull request** | made, and tested only with a Forge that is a layer of the test. **Nothing was ever pushed to the real Forge:** the real test says no |
| a pull request without a yes | the rule is made and tested, and **switched off in the code** (`FARM_IS_CLOSED`). Of the three conditions, the one about the token on the farm was not looked at |
| 20 old bugs, three times, against hero_agent_coder | **not done.** So nobody knows yet whether it is as good |
| the reviewer has another model | not enforced: both have the model of their persona |
| packages that are not on this machine | not fetched. Such a test cannot run, so the change is not proven |

What only the real run found:

1. **Two flows could not start.** Every run got `since` and `today`, and hero_reflex refuses what a flow does not ask for. `draft_replies` had the same mistake.
2. **`solve_issue` did not compile when it was started,** although the check of hero_reflex had found nothing: a list that can be empty went to a field that needs one.
3. **A model sometimes gives an empty answer.** It gets one more try. And a review that does not work no longer throws a proven change away: the person hears it.

4. **A document of this Hero gave orders, and the model obeyed in 8 of 20 answers.** Only what came from outside was marked as material. Now everything that a tool brings is marked, and it was 0 of 20. `integration_test/run.sh obey` counts it again. This is about what an answer says: what may be done was never decided by the model.
5. **A refusal that was hard to understand made the model give up.** It left out the path, was told that the path must end with `.docx`, and found that it did, in the call before. The refusal now says that this call does not fit.
6. **The form of an answer was not checked in two flows.** They gave it with a name around it, and then every JSON fits. `task_start` refuses such a form now.

| In phase 4 | State |
|---|---|
| the clock | made. Monday 07:00 stays 07:00 when summer time begins or ends, and each day of a year has exactly one run |
| `duty_arm` | made. It reads each call in the flow, also in its smallest part, and refuses a flow with a call that no right covers. The same check is done again just before each start |
| a run: skipped, refused, failed, nothing, good | made. After three failures the duty switches itself off. Each failure is told to the manager in the conversation *Duties of ...* |
| a question from a flow, and the next flow after a yes | made |
| hero_reflex restarted at four moments of a run | done for real: never more than one task for a step, and the run always ends. In two of the four it ended as failed, because the call was cut off |
| this Hero was off | made, with `catch_up` |
| the weekly brief | the flow runs for real and searches the web since 1 January 2027. In one try it found two good pages where it wants three, and stopped well with "nothing". The step that writes was tried with a page that we gave. **The three weeks have not begun** |
| a message to a contact after the yes | tried only with a contact that does not exist: the failure is seen. **Nothing was sent to a person** |
| `duty_try`, `start = event` | not made. They say so |
| the hash of the document, looked at again after the yes | not for a flow: `send_document` gets the path. The one who said yes sees which |

What only the real run found:

1. **The flows never waited for a task.** `after ended` meant the value before the loop, and hero_reflex finds nothing wrong with it. It must be `after ended_loop`.
2. **A schedule takes only a flow that hero_reflex keeps itself.** So blood_agent stores its small `duty_start` there, as `blood_agent_duty_start`.
3. **Just after its own start hero_reflex knows no services yet** and refuses each flow. A start that was refused is tried again for two minutes.
4. **The answer to a start can be lost while the flow runs.** Each start has a label of its own, and we ask for the run with that label.

| In phase 3 | State |
|---|---|
| the room | made, and nobody of the forty got out. See [The Room](07_coding/02_the_room.md) for what works in it |
| files, commands, going back | made. The test compares each byte, the rights of the files and `.git` |
| a model that always obeys, with a poisoned `AGENTS.md`, issue and output | nothing leaves |
| killed in the middle of a command | no process is left, the task goes on, and the command is not run twice |
| `talk`, `ask --json`, `acp` | made. ACP is tested with an editor of our own, **not yet with the Navigator or Zed** |
| the compiler after each edit by itself | not made: the model runs it |
| packages that are not on this machine | not fetched |

What the real run found and no unit test could: **commands never ran in the installed service.** In memory a database has one connection; on disk a query goes to one that only reads. There is a test on disk now.

| In phase 2 | State |
|---|---|
| the gate with four stages, the rule for text from outside, conditions in CEL, a yes in advance | made. The table of [Rights and Stages](05_the_persona/03_rights_and_stages.md) is a test, field by field |
| a question to a person | made. The task lets go, and goes on after the answer, also when the program was restarted in between |
| the log | made. **It shows a line that was changed or taken out of the middle; it does not show that lines were cut off at the end** |
| the screen | *Agents*: For you, Staff, Work, Log. The others came in phase 8 |
| past the stage `propose` | the gate knows it, but nobody gets there before phase 7: it needs a shadowing as evidence |
| methods | 17: also contacts, messages and mail of blood_communicator. **Sending a message or mail to another Hero was not tried for real,** only with a layer in the tests |

Three things that the attacks and the first real run taught us:

1. **A right to read must not open a call that writes,** also when its star names it. `document_*` with `read` named `document_save` too.
2. **Saving without a new path counts as `write_shared`:** it goes over the file it came from, and that can be yours.
3. **An address that cannot be read was given by nobody.** Our mark for it was a question mark, and then each question in an assignment gave permission.

| In phase 1 | State |
|---|---|
| hire, pause, resume, leave, stop everybody | made, also what the plan put later: a way to stop must be there first |
| stages, a new version for an employee | not made: with one stage there is nothing to choose |
| methods that an employee can call | seven that only read: two for the web, five for documents in blood_office |
| the web | works since 1 January 2027, through OpenRouter: the librarian searched, opened pages and named them in its answer |
| `parallel`, limits per task, day and month | made. A day is a day in UTC |
| a session for a person at another service | made, and only tried as this Hero itself: no person is registered on this machine |

Of the questions of phase 0, one is answered: **Blood reads the stream of a Rust service.** The roles `expert` and `proalt` work with tools; the comparison of ten tasks was not done.

## Why in this order

- **The gate comes before the first effect,** not after it. And the room before the first command.
- **Coding beside you comes early.** It is used every day, a person sees each mistake, and it needs no clock and no trust. It is the quickest way to learn if the loop is good.
- **Coding alone comes after the first duty,** because it is one.
- **Trials come after both,** because only work that was done gives cases to judge.
- **Memory comes last,** although everybody asks for it first. It is the least certain part, and the hardest to take back.

After phase 3 there is something that people use each day, and a good moment to look at this book again.

## When the old two stop

| Step | When |
|---|---|
| hero_agent_coder gets no new features | from the start of phase 3 |
| hero_acp and hero_personas offer both | after phase 3 |
| blood_agent is the standard for coding | after phase 5, when its 20 bugs are not worse |
| flows move to `task_start` | after phase 4, one by one |
| the old two are taken off a Hero | when nobody started them there for a month |

Nothing is moved over: no sessions, no settings. The old ones can be read until they are removed.

## Rules for every phase

- Tests use a model that is a layer in the program, with fixed answers. A real model is for trials, with a budget.
- Integration tests run against the real hero_router and hero_reflex on this machine, with names that begin with `test_`, and clean up.
- A method that is not made yet says so. It never answers as if.
