# What a Hero is

A Hero is one computer, or one account on it, that runs services for a person or a team.

- **hero_proc** starts the services and keeps them running.
- **hero_router** passes calls on, knows who calls, keeps the secrets, and is the only one that talks to AI models.
- Each other **service** is one program, and listens on a socket of its own: `rpc_bin.sock`.
- **blood_agent** has the virtual employees. Each of them works for a person, who is its manager.
