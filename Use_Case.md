
# Use Case Diagram - Apna Bank

```mermaid
flowchart LR
    U[Bank User]

    subgraph System[Apna Bank Management System]
        A((Create Account))
        B((Deposit Money))
        C((Withdraw Money))
        D((Transfer Money))
        E((View Accounts))
        F((View Transaction History))
        G((Save Receipt))
        H((Close Account))
        I((Reactivate Account))
        J((Archive Transaction))
    end

    U --> A
    U --> B
    U --> C
    U --> D
    U --> E
    U --> F
    U --> G
    U --> H
    U --> I
    U --> J
```
