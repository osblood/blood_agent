# Fix an Issue

1. Say in one sentence what is wrong and how one can see it.
2. Find the place. Search first, read second.
3. Write a test that fails because of this issue. Run it, and see that it fails **for that reason**.
4. Fix the cause, not the symptom.
5. Run your test, and then all tests of the package.
6. Read your own change once, from top to bottom. Take out what does not belong.

Answer with:

- `solved`: false when step 3 or 5 did not work. That is a good answer.
- `title`: the first line of the commit, in the style of the last ten commits.
- `why`: the cause, what you did, and what a reader must look at.
- `proof`: the one command that fails before your change and is good after it.
- `tests`: only the test files. They are put on the old code too, and the command must fail there. **Never name a file with
  the fix:** then the old code has the fix as well, the test is good there, and nothing is proven.
