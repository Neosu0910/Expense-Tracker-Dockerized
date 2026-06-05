CREATE TABLE IF NOT EXISTS expenses (
    id         SERIAL PRIMARY KEY,
    name       VARCHAR(100) NOT NULL,
    cost       NUMERIC(10, 2) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
