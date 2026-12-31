# Duties

**A duty is work that comes back.** One employee, one skill, one flow of `hero_reflex`, and a clock.

<!-- mdbooklet:image width="100%" align="center" caption="A scheduled duty: hero_reflex wakes blood_agent, rights and budgets are checked, the first flow opens an approval question, and a yes starts the follow-up flow." -->
![A duty from the clock to the question, and the second flow after a yes](svg/duty.svg)

## Give one

You need an employee with a skill that has a flow, at the stage `propose`, and with the rights for what the flow calls. The `market_researcher` in the examples is a draft: finish its topics and set `status = "ready"` first.

```bash
hagent hire market_researcher Rita --all
hagent stage Rita weekly_brief propose "it asks before it sends"
hagent duty brief for Rita weekly_brief '0 7 * * 1' \
  "topics=small data centres|batteries" contact=ann folder=/home/me/briefs
hagent duty brief on
```

The five parts of the clock are minute, hour, day, month and day of the week. With `hand` in its place, only you start it. After that come the inputs of the flow, as `KEY=VALUE`. A new duty is off until you switch it on.

| You want | Command |
|---|---|
| all duties, and what comes in the next 7 days | `hagent duties` |
| its runs, and how they ended | `hagent duty brief` |
| one now | `hagent duty brief now` |
| no more | `hagent duty brief off` |
| away | `hagent duty brief drop` |

## What is looked at

**When you switch it on,** each call in the flow is compared with the rights. A flow with one call that no right covers is refused there, and not on Monday morning. The same look comes again before each start.

**Each time it is due:** is the employee at work, inside its hours, is there money left, and is the last run over? If not, a row says why.

- Monday 07:00 stays 07:00 when summer time begins or ends.
- When the Hero was off, one missed run is made up.
- **"Nothing" is a good end.** Too few new pages means no brief, and nobody is disturbed.
- After three failures in a row it switches itself off.
- Each failure is told in the conversation *Duties of ...*.

## The flows that come with it

| Flow | Does | State |
|---|---|---|
| `weekly_brief` | searches, chooses, writes a brief, asks | ran. **Without a web role in `hero_router` it finds no page** and ends with "nothing" |
| `send_document` | sends it after the yes | ran until the sending; nothing was sent to a person yet |
| `solve_issue` | [the coder alone](08_the_coder.md) | ran for real, up to the question |
| `publish_change` | the pull request after the yes | checked only |
| `draft_replies` | drafts of answers to mail | checked only |
| `duty_start` | what the clock wakes | ran |

Starting a duty by an event, such as a new mail, is not made.

## Reviewing duties and memory in `hnav`

In `hnav`, open **Staff → Open** on an employee and scroll down to see both **Work that comes back** (every scheduled duty with its cron expression rendered in plain English and its on/off state) and **What it remembers** (the employee's reviewable memory notes, filterable by `fact`, `how`, and `person`, with **Take away** to revoke a note and **Tell it something** to add one directly):

<!-- mdbooklet:image width="100%" align="center" caption="Staff → Open (scrolled) for Kim: scheduled cron duties rendered in plain English under 'Work that comes back', and filterable memory notes under 'What it remembers'." -->
![Employee detail view showing scheduled duties and editable memory notes in hnav](img/04_employee_duties_memory.png)
