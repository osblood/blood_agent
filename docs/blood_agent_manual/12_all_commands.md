# All commands

**`hagent` alone shows this list too.** The commands call the running service; they never open its files.

| People | |
|---|---|
| `personas` | the profiles that are here |
| `check FOLDER`, `load FOLDER` | look what is wrong; store one, or a folder of them |
| `prompt PERSONA` | what a model gets of it |
| `hire PERSONA NAME [--all]` | make an employee |
| `staff`, `tools NAME` | who works here; what one can call |
| `stage NAME SKILL STAGE WHY` | how far it may go: `observe` or `propose` |
| `upgrade NAME [--accept]` | to the version that is loaded now |
| `pause NAME WHY`, `resume NAME`, `leave NAME` | stop, go on, be gone |

| Work | |
|---|---|
| `ask NAME TEXT` | with `--skill`, `--usd`, `--shape`, `--in`, `--quiet`, `--json` |
| `job -- TEXT` | one question of a script, as `hproc` asks it: only the answer comes out. With `--agent NAME`, `--role ROLE`, and `--plan` or `--yolo` with `--in FOLDER` |
| `talk [FOLDER]` | with `--with NAME`, `--test COMMAND`, `--posture look`, `ask` or `work`, `--model NAME` |
| `acp` | the same for an editor |
| `tasks [NAME]`, `steps TASK`, `watch TASK` | the newest; what it did; live |
| `say TASK TEXT`, `stop TASK`, `again TASK` | while it works, and after |
| `stop --all WHY` | everybody stops |

| Questions | |
|---|---|
| `mine` | what waits for your yes |
| `yes QUESTION [NOTE]`, `no QUESTION [NOTE]` | answer |
| `rule NAME SKILL METHOD CONDITION [--uses N] [--days N]` | a yes in advance |
| `rules`, `rule-end RULE` | those that hold; take one back |

| Work that comes back | |
|---|---|
| `duty NAME for EMPLOYEE SKILL CRON [KEY=VALUE ..]` | give one. `hand` in the place of the cron: only by you |
| `duty NAME on`, `off`, `now`, `drop` | switch, start, take away |
| `duties`, `duty NAME` | all; the runs of one |

| Code | |
|---|---|
| `places`, `room PLACE`, `room-try` | open folders; what a command reaches; try to get out |
| `undo PLACE [MOMENT]` | the moments, or go back to one |
| `copy EMPLOYEE ORG/REPO [BRANCH]`, `copy-away PLACE` | a copy to work in |
| `commit PLACE TITLE WHY` | what is in a copy, as one change |
| `changes`, `change SID`, `change SID diff [PATH]` | look |
| `change SID prove [--own LINE FILE,..] LINE ..` | run the tests on clean copies |
| `change SID ask`, `change SID drop` | may it be published; or away with it |

| Money and log | |
|---|---|
| `spent [NAME]` | what was spent, by day |
| `log [NAME]`, `log-check` | everything with an effect; whether nobody changed it |

| The service | |
|---|---|
| `--start`, `--stop`, `--restart` | under `hero_proc` |
| `--status`, `--health`, `--list` | does it run |
| `--logs [-n 200] [-f]` | the last lines, or follow |
| `--version`, `--info`, `--meta` | who it is; what is in the app |
| `--register`, `--delete` | tell `hero_proc` about it; take it out. The data stays |
| `--server`, `--screen` | here in the foreground; in `screen` |
