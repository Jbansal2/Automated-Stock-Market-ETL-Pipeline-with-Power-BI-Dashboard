-- =============================================
-- Stock Pipeline Database Schema
-- =============================================

-- Main table
CREATE TABLE IF NOT EXISTS stock_prices (
    id              SERIAL PRIMARY KEY,
    timestamp       TIMESTAMP NOT NULL,
    symbol          VARCHAR(20) NOT NULL,
    open            NUMERIC(12, 4),
    high            NUMERIC(12, 4),
    low             NUMERIC(12, 4),
    close           NUMERIC(12, 4),
    volume          BIGINT,
    price_change_pct NUMERIC(8, 2),
    price_range     NUMERIC(12, 4),
    created_at      TIMESTAMP DEFAULT NOW(),

    CONSTRAINT uq_symbol_timestamp UNIQUE (timestamp, symbol)
);

CREATE INDEX IF NOT EXISTS idx_symbol ON stock_prices(symbol);
CREATE INDEX IF NOT EXISTS idx_timestamp ON stock_prices(timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_symbol_timestamp ON stock_prices(symbol, timestamp DESC);

-- =============================================
-- Views for Power BI
-- =============================================

CREATE OR REPLACE VIEW latest_prices AS
SELECT DISTINCT ON (symbol)
    symbol,
    close           AS current_price,
    price_change_pct,
    price_range,
    volume,
    timestamp       AS last_updated
FROM stock_prices
ORDER BY symbol, timestamp DESC;

CREATE OR REPLACE VIEW daily_summary AS
SELECT
    DATE(timestamp)     AS date,
    symbol,
    MAX(high)           AS day_high,
    MIN(low)            AS day_low,
    ROUND(AVG(close)::NUMERIC, 4)  AS avg_close,
    SUM(volume)         AS total_volume,
    ROUND(AVG(price_change_pct)::NUMERIC, 2) AS avg_change_pct
FROM stock_prices
GROUP BY DATE(timestamp), symbol
ORDER BY date DESC, symbol;

CREATE OR REPLACE VIEW hourly_trend AS
SELECT
    timestamp,
    symbol,
    close,
    volume,
    price_change_pct
FROM stock_prices
ORDER BY symbol, timestamp;

CREATE OR REPLACE VIEW pipeline_health AS
SELECT
    symbol,
    COUNT(*)            AS total_rows,
    MIN(timestamp)      AS earliest_record,
    MAX(timestamp)      AS latest_record,
    MAX(created_at)     AS last_inserted_at
FROM stock_prices
GROUP BY symbol;
