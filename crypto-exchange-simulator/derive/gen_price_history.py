import psycopg2
import random
from datetime import datetime, timedelta

conn = psycopg2.connect(
    dbname="crypto_db",
    user="crypto_user",
    password="crypto_pass",
    host="127.0.0.1",
    port=5432
)
cur = conn.cursor()

print("Generating price history...")

cur.execute("SELECT asset_id FROM assets")
asset_ids = [r[0] for r in cur.fetchall()]

price_history = []

for asset_id in asset_ids:
    price = random.uniform(50, 50000)

    for i in range(24 * 30):
        timestamp = datetime.now() - timedelta(hours=i)

        price *= random.uniform(0.97, 1.03)
        price = max(price, 0.01)

        price_history.append((
            asset_id,
            round(price, 2),
            timestamp
        ))

cur.executemany("""
    INSERT INTO price_history (asset_id, price, timestamp)
    VALUES (%s, %s, %s)
""", price_history)

conn.commit()

cur.close()
conn.close()

print("Price history generated")