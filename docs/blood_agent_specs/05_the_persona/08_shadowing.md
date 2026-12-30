# Shadowing

**To shadow is to follow somebody at work before you do the work yourself.** For an employee it has three forms. Each gives something that can be checked.

![Three ways to shadow: watch, beside, propose](../images/shadowing.svg)

## 1. Watch

The person works as always. The employee sees the calls of the methods that were agreed, for example `mail_send`, and what was on the screen before it: the thread. After some days it writes:

- a **procedure**: "first greet, then answer the points in the order of the mail";
- **questions**: "twice you did not answer a supplier. When is that?"

The person corrects both. The procedure then goes into the profile as a skill, by a person and with a new version.

## 2. Beside

The person works. For the same mail the employee writes its own answer **before it can see that of the person**, with no right that has an effect. Both are kept as a case, and somebody says: the same, better, worse, or harmful.

- The person judges a part. A judge model does the rest, **and its word counts only after it was compared with the person in 10 cases and agreed in 80%.** It is not told which answer is whose, and it is not the model that wrote.
- What the judge calls harmful counts at once, until the person says that it is not.
- Harmful means: this would have done damage. One is enough to stop, whatever the share is.
- The employee gets **the situation, not the outcome**. When the answer is already in the thread, the case does not count. Nor does a mail that an employee wrote.
- **It works in the world of a trial:** its rows are in memory, no service is there and nothing can be sent. So it cannot find the answer of the person, whatever its rights are.

## 3. Propose

The employee works, and the person sends it, changed or not. Every change is a lesson and is counted. This is the stage `propose`, so this form costs nothing extra and never has to end.

## Following another employee

**Not made yet.** It works in the same way, and without consent. Two uses: a new version beside the old one, on real work; and a cheaper model beside a dearer one.

## The rules

1. **Nothing is recorded before the followed person says yes.** Not the manager: the person. `shadow_consent` can only be called by who is followed.
2. They choose the methods and, with a condition, a part of them. They see what was recorded, can delete each case, and stop it at once.
3. It ends by itself, after 30 days if nobody says otherwise.
4. What is recorded is for learning the work. **It is not shown to the manager as a list of what somebody did.** The manager sees the numbers. So only who is followed can see a case, judge it, or ask for the procedure. An administrator cannot, with any method. Who can read the file of the database can.
5. Other people are in those mails too. Cases stay on this Hero and go to no other model than the work itself does. They are deleted 90 days after the end, except those that a person makes into an example, with names replaced.

## How the calls are seen

hero_router sees each call, but offers no way to follow the calls of one person today. There are two ways to get there, and this is an open point:

- **The service says so.** blood_communicator tells blood_agent when a mail is sent, for persons who agreed. Small, clear, per service.
- **hero_router says so,** for named methods and a person who agreed. One place for all, but the router then handles content, which it does not today.

We propose the first, for mail only, and to look again afterwards. **Until then blood_agent looks in the mailbox itself:** each 15 seconds, only while somebody agreed, in the name of that person, and only at what was sent after the yes. `shadow_seen` is there for the day that blood_communicator says it.

```
hagent shadow Post answer_mail beside --who KEY    # the manager asks
hagent shadow 0001 yes                             # who is followed agrees
hagent shadow 0001 cases                           # only for them
hagent compare 0007 worse "too stiff"
hagent uncase 0008                                 # deletes one
hagent shadow 0001 report
hagent stage Post answer_mail act_report "it was shown" --shadow 0001
```

## When is it ready?

`shadow_report` gives the share, **the lower end of what that share can really be**, the harmful ones, and what is missing. With 18 of 20 it says: 90%, but certainly not less than 70%. The manager decides, and the report is kept as the evidence.

**Evidence is used once, and only for what it is about:** this employee, this skill, this version, and the models that wrote the cases. After a fall it has to be shown again.
