
# Apna Bank - System Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Open Bank Management System]
    B --> C[Dashboard]
    C --> D{Select Operation}

    D --> E[Create Account]
    D --> F[Deposit]
    D --> G[Withdraw]
    D --> H[Transfer]
    D --> I[View Accounts]
    D --> J[Transaction History]

    E --> K[Flask Backend]
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K

    K --> L[(PostgreSQL Database)]
    L --> M[Return Response]
    M --> N[Update Web Page]
    N --> C
```
