# 🪙 Crypto Exchange Simulator

A simulated cryptocurrency exchange backend built with Python and PostgreSQL. This project models real-world exchange architecture — users, assets, trades, wallet balances, and market price history — using synthetically generated data. Built as a portfolio/learning project to practice relational database design, data pipelines, and financial data modeling.

---

## 📌 Overview

The system simulates a simplified crypto exchange:

- Users can buy and sell crypto assets
- Trades are stored in a normalized relational database
- Wallet balances are derived from cumulative trade history
- Market price history is generated using a random-walk model
- Synthetic data is generated using Python and the Faker library

---

## 🏗️ Architecture

```
Users ─────────┐
               │
Assets ────────┼───> Trades ────> Wallets (derived)
               │
               └───> Price History (simulated)
```

---

## 📊 Database Schema

### Core Tables
| Table | Description |
|-------|-------------|
| `users` | Exchange account holders |
| `assets` | Crypto assets (BTC, ETH, etc.) |
| `trades` | Buy/sell transactions |

### Derived Tables
| Table | Description |
|-------|-------------|
| `wallets` | Computed holdings per user, derived from trade history |
| `price_history` | Time-series asset prices generated via random walk |

---

## ⚙️ Tech Stack

- Python 3.10+
- PostgreSQL 14+
- psycopg2
- Faker

---

## 📁 Project Structure

```
crypto-exchange-simulator/
│
├── connect_db/
│   └── connection.py              # DB connection config
│
├── sql/
│   ├── createTable_UsersAssetsTrades.sql
│   └── createTable_WalletsPriceHistory.sql
│
├── seed/
│   └── seed_UsersAssetsTrades.py  # Generates core data
│
├── derive/
│   ├── gen_wallets.py             # Derives wallet balances from trades
│   └── gen_price_history.py       # Simulates market price history
│
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL 14+ running locally
- A database user with create/write permissions

### 1. Clone the repo

```bash
git clone https://github.com/SuloUmal/crypto-exchange-simulator.git
cd crypto-exchange-simulator
```

### 2. Install dependencies

```bash
pip install psycopg2 faker
```

### 3. Configure the database connection

Update `connect_db/connection.py` with your PostgreSQL credentials:

```python
DB_CONFIG = {
    "host": "localhost",
    "database": "crypto_db",
    "user": "your_user",
    "password": "your_password"
}
```

---

## 🔄 Data Pipeline

Run the following steps in order:

### Step 1 — Create the database

```bash
psql -U postgres -c "CREATE DATABASE crypto_db;"
```

### Step 2 — Create core tables

```bash
psql -U your_user -d crypto_db -f sql/createTable_UsersAssetsTrades.sql
```

### Step 3 — Seed core data

```bash
python seed/seed_UsersAssetsTrades.py
```

### Step 4 — Create derived tables

```bash
psql -U your_user -d crypto_db -f sql/createTable_WalletsPriceHistory.sql
```

### Step 5 — Derive wallet balances

```bash
python derive/gen_wallets.py
```

### Step 6 — Generate price history

```bash
python derive/gen_price_history.py
```

---

## 🧩 Key Design Decisions

- **Wallets as derived state** — balances aren't stored directly; they're computed from trade history. This keeps the data consistent and avoids update anomalies.
- **Random-walk price model** — price history is generated stochastically, loosely mimicking real market volatility.
- **Separation of core and derived data** — the pipeline is split so core tables (users, assets, trades) can be re-seeded independently without breaking derived tables.

---

## 📄 License

MIT