# Saying yes

**A yes is for one thing: exactly what you saw.** When an employee wants to save over something, or send, the task stops and a question comes to its manager.

<!-- mdbooklet:image width="100%" align="center" caption="The For you tab in hnav: Wim asks to save choir_letter.docx, showing exact JSON arguments, full document preview, Note field, Change editor, and How it came to this." -->
![The question of Wim, with the letter as it would be saved](img/01_for_you.png)

On top is who asks and what would be called. Then why it asks, the exact arguments, and the thing itself: here the text of the letter. In `hnav`, you can also click **Change** to edit the arguments before approving (**Yes, with my changes**), or click **How it came to this** to inspect every step that led up to the request.

```bash
hagent mine                      # what waits for you, with what would be sent
hagent yes 0001
hagent no 0001 "Too formal. Say 'Hello all'"
```

The note goes to the employee. After a no it goes on without that call, and can try something better: then you get a new question.

## What happens behind it

<!-- mdbooklet:image width="100%" align="center" caption="How a proposed side effect moves from the model through the gate, to your decision, and back through the gate before execution." -->
![From the wish of a model to the call: the gate, you, and the gate again](svg/one_yes.svg)

- **The arguments are compared just before the call.** Something else than you saw is not sent.
- **All other questions are asked again too.** A yes takes away one question. It does not give a right.
- **An employee cannot say yes,** not to itself and not to another. No right can ever name that method.
- **After 48 hours it is a no.** A flow can give another time; the one of the coder gives 72.
- While it waits, the task costs nothing. It also survives a restart.

## Read this line

When you see **IT READ TEXT FROM OUTSIDE BEFORE THIS**, the employee has read a page, a mail or an issue written by somebody else. Then look twice: a stranger may have had a say in what is proposed.

## The same question each week

You can give a yes in advance. It is narrow, and it ends:

```bash
hagent rule Wim write blood_office.document.document_save \
  "args.request.path.startsWith('/home/me/letters/')" --uses 10 --days 30
hagent rules
hagent rule-end 0001
```

The condition is in CEL, over `args`: the arguments of the call. A rule has one method and no star, at most 90 days and at most 1,000 uses. It never covers what cannot be undone, and it does not hold when the task has read something from outside.
