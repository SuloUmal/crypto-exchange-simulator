CREATE TABLE IF NOT EXISTS wallets (
    wallet_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    asset_id INT REFERENCES assets(asset_id),
    balance NUMERIC DEFAULT 0
);

CREATE TABLE IF NOT EXISTS price_history (
    price_id SERIAL PRIMARY KEY,
    asset_id INT REFERENCES assets(asset_id),
    price NUMERIC,
    timestamp TIMESTAMP
);