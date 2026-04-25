CREATE TABLE IF NOT EXISTS vendors (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    criticality_score INTEGER NOT NULL CHECK (criticality_score BETWEEN 0 AND 100),
    payment_preference TEXT NOT NULL CHECK (payment_preference IN ('card', 'ach', 'wire'))
);

CREATE TABLE IF NOT EXISTS invoices (
    id SERIAL PRIMARY KEY,
    vendor_id INTEGER NOT NULL REFERENCES vendors(id),
    amount NUMERIC(12, 2) NOT NULL CHECK (amount >= 0),
    due_date DATE NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending'
);

CREATE TABLE IF NOT EXISTS payments (
    id SERIAL PRIMARY KEY,
    invoice_id INTEGER NOT NULL REFERENCES invoices(id),
    method TEXT NOT NULL CHECK (method IN ('card', 'ach', 'wire')),
    status TEXT NOT NULL,
    executed_at TIMESTAMP NULL
);
