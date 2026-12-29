# Screens and Commands

One happ, `staff`, in hview, inside the program. The Navigator shows it.

| Screen | Shows | From |
|---|---|---|
| **For you** | open questions, each with the exact thing and yes, change, no | `proposal_mine`, `proposal_follow` |
| **Staff** | who works here, what they do now, what they cost, and a stop button | `staff_overview` |
| **One employee** | profile, rights, stage per skill, duties, notes, score | |
| **One task** | each step, live, with what the gate said | `task_steps`, `task_follow` |
| **Talk** | a conversation | `chat_*` |
| **Changes** | what a coder made: guarded files, proof, review, diff, and yes or no | `change_*` |
| **Shadowing** | pairs side by side: theirs, ours | `shadow_report`, `case_judge` |

**"For you" comes first**, because it is the only one that people must use. It has to work on a small window and in ten seconds.

```bash
blood_agent hire market_researcher Mira     # you are the manager
blood_agent ask Mira "What changed for small data centres this week?"
blood_agent waiting                         # what needs your yes
blood_agent yes <proposal>
blood_agent steps <task>
blood_agent stop --all "strange mails"
```

For work in a folder, an editor or a script, see [Terminal, Editor, Phone](../07_coding/08_terminal_editor_phone.md).
