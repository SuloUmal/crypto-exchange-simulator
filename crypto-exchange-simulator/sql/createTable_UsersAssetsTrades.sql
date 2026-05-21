CREATE TABLE IF NOT EXISTS users (
    user_id SERIAL PRIMARY KEY,
    username TEXT,
    email TEXT
);

CREATE TABLE IF NOT EXISTS assets (
    asset_id SERIAL PRIMARY KEY,
    symbol TEXT,
    name TEXT
);

CREATE TABLE IF NOT EXISTS trades (
    trade_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    asset_id INT REFERENCES assets(asset_id),
    side TEXT,
    quantity NUMERIC,
    price NUMERIC,
    timestamp TIMESTAMP
);