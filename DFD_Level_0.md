
# Data Flow Diagram - Level 0

```mermaid
flowchart LR
    U[Bank User] -->|Banking Requests| S((Apna Bank System))
    S -->|Account Details and Transaction Results| U
    S <-->|Store and Retrieve Data| DB[(PostgreSQL Database)]
```
