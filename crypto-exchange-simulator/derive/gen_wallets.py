import psycopg2
from collections import defaultdict

conn = psycopg2.connect(
    dbname="crypto_db",
    user="crypto_user",
    password="crypto_pass",
    host="127.0.0.1",
    port=5432
)
cur = conn.cursor()

print("Generating wallets from trades...")

cur.execute("""
    SELECT user_id, asset_id, side, quantity
    FROM trades
""")

rows = cur.fetchall()

balances = defaultdict(float)

for user_id, asset_id, side, qty in rows:
    if side == "BUY":
        balances[(user_id, asset_id)] += float(qty)
    else:
        balances[(user_id, asset_id)] -= float(qty)

wallets = [
    (user_id, asset_id, balance)
    for (user_id, asset_id), balance in balances.items()
]

cur.executemany("""
    INSERT INTO wallets (user_id, asset_id, balance)
    VALUES (%s, %s, %s)
""", wallets)

conn.commit()

cur.close()
conn.close()

print("Wallets generated")