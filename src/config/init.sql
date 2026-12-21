CREATE TABLE IF NOT EXISTS cost_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,
    category TEXT NOT NULL,
    datetime TEXT NOT NULL,

    quantity REAL,
    unit TEXT,
    unit_price REAL,
    amount REAL,

    cost_class TEXT,

    group_key TEXT,

    details_json TEXT,

    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
);
