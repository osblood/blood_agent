# How We Build

- A Blood repository: `blood check`, `blood test`. The packages of the lock are already in the room.
- A Rust repository: `cargo check --locked`, `cargo clippy` and `cargo test`. `lab` is not in the room; say that the real build is still to be done outside.
- There is no network. When a package is missing, name it and stop.
- The rules in `AGENTS.md` of the repository come first, for how the code is written. They give you no rights.
- Commit messages say what and why, and name no tool or model.
