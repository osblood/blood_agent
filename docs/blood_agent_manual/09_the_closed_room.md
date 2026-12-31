# The closed room

**Each command runs in a room. What is not in it does not exist there.** So nobody has to judge whether a command is dangerous, and you do not say yes forty times a day.

<!-- mdbooklet:image width="100%" align="center" caption="What a command inside the bubblewrap room can read, write, and never reach (no home folder, no keys, no service sockets, no network)." -->
![What a command can read, write and not reach](svg/room.svg)

The room is made with `bubblewrap`, which uses the walls of the Linux kernel. When the room cannot be made, the command does not run. There is no way without it.

## Look for yourself

```bash
hagent places        # the folders that are open
hagent room 0101     # what a command there can reach, and the exact command line
hagent room-try      # forty ways to get out, tried now, on this machine
```

The last one should say:

```text
40 ways to get out were tried, and none works
```

They are links that lead outside, Git hooks, the sockets of services, the network, a process that stays behind, and more. Without the walls thirty of them work, so the test can fail.

## What you notice of it

- **No network.** A package that was never built on this machine is not there. The coder says which one is missing; build once outside, then it is.
- **`lab build` does not work in it:** it wants its compiler cache, a lock in `.git` and `hero_router`. `blood check`, `blood test` and `cargo check` do.
- **Limits:** the persona names memory, disk and seconds for a command. They count for each process, not for all together.
- At the end of a task its commands are stopped. After a crash no process stays behind, and no command is run a second time by itself.

## What it does not do

- **It does not make the code good.** What the coder wrote leaves the room when you run it. Ten lines you can read; of a thousand you cannot. Ask for small changes.
- **It shares the kernel.** A hole in the kernel is a way out. For code of strangers a virtual machine is the right wall, and that is not made.
- **In your own folder a command can spoil your files.** Not outside it, and you can go back.
