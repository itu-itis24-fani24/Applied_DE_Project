CREATE TABLE IF NOT EXISTS raw_events (
    id SERIAL PRIMARY KEY,
    record_id VARCHAR(255) UNIQUE,
    event_timestamp TIMESTAMP,
    event_type VARCHAR(100),
    user_id VARCHAR(255),
    product_id VARCHAR(255),
    price DECIMAL(10,2),
    quantity INTEGER,
    category VARCHAR(100),
    location VARCHAR(255),
    status VARCHAR(50),
    ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_event_type ON raw_events(event_type);
CREATE INDEX idx_event_timestamp ON raw_events(event_timestamp);
CREATE INDEX idx_category ON raw_events(category);

SELECT 'Database initialized successfully' AS status;