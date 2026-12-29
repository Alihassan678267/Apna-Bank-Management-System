
# Data Flow Diagram - Level 1

```mermaid
flowchart TD
    U[Bank User]

    P1[1. Account Management]
    P2[2. Deposit Management]
    P3[3. Withdraw Management]
    P4[4. Transfer Management]
    P5[5. Transaction History]

    C[(Customers Table)]
    A[(Accounts Table)]
    T[(Transactions Table)]

    U --> P1
    U --> P2
    U --> P3
    U --> P4
    U --> P5

    P1 <--> C
    P1 <--> A
    P2 <--> A
    P2 --> T
    P3 <--> A
    P3 --> T
    P4 <--> A
    P4 --> T
    P5 <--> T
```
