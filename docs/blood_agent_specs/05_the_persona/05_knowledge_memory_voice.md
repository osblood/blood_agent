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
| `task` | "The brief of week 1 was sent after one correction: shorter" | at once |
| `fact` | "Supplier X has a site in Ghent" | at once from inside, **waits for a person from outside** |
| `person` | "Signs with the first name" | at once when that person said it |
| `how` | "Take prices from the authority, not from news" | **always waits for a person** |

- **Notes are read by search:** words first (SQLite has this), and meaning by the `embed` role of hero_router. At most ten go in a prompt.
- **A note does not get old in silence.** A newer one points to what it replaces. Not used for `memory_days`: gone.
- **A person can see and delete what is remembered about them:** `notes_about_me`, `notes_forget`. That is also what the law asks in Europe.
- **Notes belong to one employee.** They are not shared. When something is worth sharing, it goes into the profile, by a person.

We build this late in the plan, and first measure if it helps at all: the same cases with and without notes. Much of what one wants to remember is already in a row somewhere: the last brief, the last mail.

## Voice

Languages, tone in two sentences, words to avoid, and a signature. Keep it short: a role text changes how a model sounds, not how often it is right.

**The voice is left out where it does harm:** when sorting, judging, or answering in a fixed form.
