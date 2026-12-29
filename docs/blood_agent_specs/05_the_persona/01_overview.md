# What a Virtual Employee Is

**A persona is the profile of a job. An employee is that profile at work: on this Hero, for this person, with these rights and this budget.** The question to ask of each field is the one you would ask about a person: would we hire somebody without knowing this?

![A persona becomes an employee, and an employee does tasks](../images/persona_employee_task.svg)

## Three things, three lives

| | Persona | Employee | Task |
|---|---|---|---|
| What it is | the job profile | somebody in that job | one piece of work |
| Example | `market_researcher` 1.0.0 | "Mira", reports to you | the brief of this week |
| Where | files in Git, then a row per version | a row on this Hero | a row, with its steps |
| Who changes it | who writes the profile | the manager | nobody, afterwards |
| Shared between Heroes | yes | no | no |

This split solves three questions that one file cannot answer. The same profile can work for two people, with different rights. A new version of a profile does not silently change who is at work. And each task can say exactly with which text and which rights it was done.

## What the profile answers

| Question | Field | In this chapter |
|---|---|---|
| What is this job, and why does it exist? | `title`, `line`, `mission`, `goals` | [The Profile](02_the_profile.md) |
| What work does it do, and how? | `skills`, with a procedure and a flow | [The Profile](02_the_profile.md) |
| What does it not do? | `not_my_job` | [The Profile](02_the_profile.md) |
| What may it touch? | `rights` | [Rights and Stages](03_rights_and_stages.md) |
| How far is it trusted? | `stage_max`, and the stage of the employee | [Rights and Stages](03_rights_and_stages.md) |
| Who is responsible, when does it work, what may it cost? | `owner`, `reports_to`, `hours`, `limits`, `escalations` | [Manager, Hours and Budget](04_manager_hours_budget.md) |
| What does it know, and what does it remember? | `sources`, and notes | [Knowledge, Memory and Voice](05_knowledge_memory_voice.md) |
| How does it write? | `voice` | [Knowledge, Memory and Voice](05_knowledge_memory_voice.md) |
| How do we see that the work is good? | `checks`, `measure`, trials | [Is the Work Good?](06_is_the_work_good.md) |
| What happens when the profile changes? | `version` | [Versions](07_versions.md) |
| How does it learn the job? | shadowing | [Shadowing](08_shadowing.md) |

## An employee is never a person in disguise

Everybody who gets something from it can see that it is a virtual employee: the signature says so, and the check at load refuses a profile that can send out and has no such line. It cannot be a manager, say yes to a proposal, or hire.
