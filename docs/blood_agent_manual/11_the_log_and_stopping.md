# The log, and stopping

**Everything with an effect has a line before it and a line after it.** Who, for whom, what, and by which right or whose yes. When the line cannot be written, the call is not made.

<!-- mdbooklet:image width="100%" align="center" caption="The Log tab in hnav: searchable, filterable by outcome (ok, refused, sent), showing hires, stage promotions, memory notes, duties, and a CEL gate refusal on line 16." -->
![The Log tab in hnav with search, outcome filter pills, and a CEL refusal on line 16](img/07_audit_log.png)

In `hnav`, the **Log** tab lets you search across entries and filter by outcome (`ok`, `refused`, `sent`). Above, line 16 records a real gate refusal when Wim attempted to save a `.txt` file against a CEL rule that permits only `.docx`.

```bash
hagent log            # the newest first
hagent log Wim
hagent log-check      # did nobody change it?
```

Two real lines:

```text
20  ok    write_shared  blood_office.document.document_save  for box  task 0401  the yes of box
19  sent  write_shared  blood_office.document.document_save  for box  task 0401  the yes of box
```

`box` is this Hero itself: a command that you type on it. With persons registered in `hero_router`, their name stands there.

**No method can write the log.** Each line holds the hash of the line before it, so a line that was changed or taken out shows. It does not show that lines were cut off at the end.

## Stop

| | Command |
|---|---|
| one task | `hagent stop 0301` |
| one employee | `hagent pause Mira "why"` |
| everybody | `hagent stop --all "why"`, or the red button in the window |

These work without a model. Running commands end too. Afterwards `hagent resume NAME` for each who may go on. **A message that has left cannot be taken back.**

## When something is wrong

| You see | Do |
|---|---|
| `nobody who works for you works with a person in a folder` | `hagent hire coder Kim`, and give it the stage |
| `at the stage observe it only reads` | `hagent stage NAME SKILL propose "why"` |
| `the profile says at most observe` | the persona does not go further. Use another one |
| `only a ready one can be hired` | it is a draft: finish it, set `status`, load it again |
| `limit: ... was spent today` | wait until tomorrow (UTC). A higher limit in the persona counts only for who is hired after that |
| `not the top of a Git repository` | go to the top folder, or `git init` |
| an answer that ends in `failed` | `hagent steps TASK`: the reason is at the last step |
| nothing answers | `hagent --status`, `hagent --logs` |
