# When It Fails

| What goes wrong | What happens | Who hears it |
|---|---|---|
| The search does not answer | hero_reflex tries again when the method is safe to repeat; else the step fails. With `mode collect`, one topic that fails does not stop the others | nobody |
| Too few pages | `duty_end(nothing=true)` | nobody |
| A task fails its checks | one new try with the reason. Then the task and the run fail | the manager |
| The money of the run is used up | no new call to a model. The run fails | the manager |
| The flow takes too long | hero_reflex ends it at its `limits timeout` | the manager |
| blood_agent restarts | tasks go on from their last step. A call of which the answer never came is `unknown` in the log, and is **not** made again if it had an effect | the manager, when it had an effect |
| hero_reflex restarts | it goes on by itself, unless a call was under way that is not safe to repeat. Then the run is `unknown`. blood_agent sees that and does not start it again | the manager |
| The answer to a start is lost | blood_agent asks for the run with the label of that start. Is it there, then it goes on with it. If hero_reflex does not know it after half a minute, it is started again | nobody |
| The Hero was off on Monday | `catch_up`: one run, with the time it should have been | nobody |
| The last run is still busy | `overlap`: skipped, with a row that says so | nobody |
| Three failures in a row | the duty pauses itself | the manager |
| The person says no, or nothing | nothing is sent. The note goes to the employee | nobody |
| The yes comes after the document was changed | the hash differs: a new proposal | the same person |

Two rules behind it:

1. **A thing with an effect is done at most once.** When we do not know if it was done, a person looks. Two reminders to a customer are worse than none.
2. **Silence means that all is well,** so everything else must make a sound. blood_agent asks hero_reflex for the state of each run it started, and does not wait to be told: hero_reflex says nothing about a start that was refused, or a run that ended as `unknown`.

A message to the manager says what happened, what was done and not done, and one thing to press: try again, look, or pause.
