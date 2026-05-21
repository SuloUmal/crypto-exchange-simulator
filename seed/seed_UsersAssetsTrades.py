import psycopg2
from faker import Faker
import random
from connect_db.connection import get_connection


conn = get_connection()
cur = conn.cursor()

print("Seeding users & assets & trades...")
fake = Faker()
# USERS
users = [(fake.user_name(), fake.email()) for _ in range(50)]

cur.executemany("""
    INSERT INTO users (username, email)
    VALUES (%s, %s)
""", users)

# ASSETS
assets = [
    ("BTC", "Bitcoin"),
    ("ETH", "Ethereum"),
    ("SOL", "Solana"),
    ("ADA", "Cardano"),
    ("XRP", "Ripple")
]

cur.executemany("""
    INSERT INTO assets (symbol, name)
    VALUES (%s, %s)
""", assets)

conn.commit()

# FETCH IDS
cur.execute("SELECT user_id FROM users")
user_ids = [r[0] for r in cur.fetchall()]

cur.execute("SELECT asset_id FROM assets")
asset_ids = [r[0] for r in cur.fetchall()]

# TRADES
trades = []

for _ in range(500):
    trades.append((
        random.choice(user_ids),
        random.choice(asset_ids),
        random.choice(["BUY", "SELL"]),
        round(random.uniform(0.01, 5), 4),
        round(random.uniform(100, 60000), 2),
        fake.date_time_between("-30d", "now")
    ))

cur.executemany("""
    INSERT INTO trades (user_id, asset_id, side, quantity, price, timestamp)
    VALUES (%s, %s, %s, %s, %s, %s)
""", trades)

conn.commit()

cur.close()
conn.close()

print("Seed complete")