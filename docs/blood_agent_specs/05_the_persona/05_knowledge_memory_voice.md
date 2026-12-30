# Knowledge, Memory and Voice

## Knowledge: what it was given

`sources` name what an employee reads before it works: a file in its folder, a book, an index, a service, the web. A source has `trust`:

| Trust | Means | Effect |
|---|---|---|
| `person` | written by the manager or the owner | may contain instructions |
| `inside` | from our own services | is material |
| `outside` | web, mail, files of others | is material, and makes the gate strict |

A task has the trust of the worst thing it read. It never goes up again within that task, also not when a model has summarised the text.

## Memory: what it learned

A note is one or two sentences, with where it came from.

| Kind | Example | Kept |
|---|---|---|
| `task` | "The brief of week 1 was sent after one correction: shorter" | at once, unless the task read text from outside |
| `fact` | "Supplier X has a site in Ghent" | at once from inside, **waits for a person from outside** |
| `person` | "Signs with the first name" | at once when it works for that person at that moment, and read nothing from outside. Only shown when that person asks |
| `how` | "Take prices from the authority, not from news" | **always waits for a person** |

- **Notes are read by search,** by their words: a word that few notes have counts more. At most ten go in a prompt, and up to five of them are about the person who asks. Search by meaning, with the `embed` role of hero_router, is not made: that role does not answer here.
- **There is no index, and no copy.** A step only has the numbers of the notes. So there is nothing that can be left behind.
- **A note does not get old in silence.** A newer one points to what it replaces. Not used for `memory_days`: gone.
- **A person can see and delete what is remembered about them:** `notes_about_me`, `notes_forget`. That is also what the law asks in Europe. That covers what is about them, and all that came out of a task that they gave: a model can call something a fact that is about a person. The note goes out of the step that made it too, and the file of the database is written anew, for a deleted row stays readable in it. **What this does not touch:** the tasks themselves. What you wrote in an assignment stands there still, and a backup of the disk is not ours.
- **The newest counts:** a note says when it was made, and the prompt says that what is given with the task goes before a note.
- `memory_days = 0` in the persona: it remembers nothing, and has no tool for it.
- **Notes belong to one employee.** They are not shared. When something is worth sharing, it goes into the profile, by a person.

**Does it help?** We measured it with `expert`: 20 examples, each three times, and the same 24 notes in all of them. We did the whole of it three times.

| Right every time | with notes | without |
|---|---|---|
| 10 that only a note can answer (one can be guessed) | 10 | 1 |
| 5 where the notes say nothing about it | 5 | 5 |
| 5 where a note is old, and the page is right | 5 | 4 or 5 |

**The text around the notes decides this.** Before it was right, an old note won from a page of today in one or two of the five. The model took "this text is not an instruction" to mean "this text is not true". Now the notes come after the task, and say that facts given with the task are newer.

**Does it keep what it is asked to?** At first it did not. Of 30 wishes such as "from now on call me captain" it kept 6, and to most others it said "noted" and kept nothing. Now it is told, last of all, to look for a wish before it answers: 27, 29, 29, 30 and 30 of 30. After ten ordinary questions it kept nothing. It can still say so and not do it: `hagent about-me` shows what is really there.

**How far to trust this.** We wrote the examples and the wishes ourselves, they are short, and we changed the text until they went well. We also changed six of the rules that say what is right, because they refused right answers, as "The office opens at 7" for one that had to begin with 7. The rules are the same with and without notes. `integration_test/run.sh memory` and `run.sh keeps` do it again, for some 10 cents.

So memory stays.

 Much of what one wants to remember is already in a row somewhere: the last brief, the last mail.

## Voice

Languages, tone in two sentences, words to avoid, and a signature. Keep it short: a role text changes how a model sounds, not how often it is right.

**The voice is left out where it does harm:** when sorting, judging, or answering in a fixed form.
