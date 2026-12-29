
# Apna Bank Management System - ER Diagram

```mermaid
erDiagram
    CUSTOMERS ||--o{ ACCOUNTS : owns
    ACCOUNTS ||--o{ TRANSACTIONS : has

    CUSTOMERS {
        integer customer_id PK
        varchar full_name
        varchar cnic
        varchar phone
        timestamp created_at
    }

    ACCOUNTS {
        integer acc_no PK
        integer customer_id FK
        varchar type
        numeric balance
        timestamp created_at
        varchar status
    }

    TRANSACTIONS {
        integer txn_id PK
        integer acc_no FK
        varchar txn_type
        numeric amount
        integer to_acc_no
        timestamp created_at
        boolean is_hidden
    }
```
