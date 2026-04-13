# 📈 Automated Stock Market ETL Pipeline with Power BI Dashboard

An end-to-end data pipeline that fetches real-time stock & crypto data from Yahoo Finance,
stores it in PostgreSQL, and visualizes it in Power BI — fully containerized with Docker.

## 🛠️ Tech Stack

| Layer | Tool |
|-------|------|
| Data Source | Yahoo Finance API (yfinance) |
| Language | Python 3.11 |
| Pipeline | pandas, SQLAlchemy |
| Scheduler | APScheduler |
| Database | PostgreSQL 15 |
| Containerization | Docker + Docker Compose |
| Visualization | Power BI |

## 🚀 Setup & Run

### Prerequisites
- Docker Desktop installed and running

### Step 1 — Clone & enter project
```bash
git clone 
cd stock-pipeline
```

### Step 2 — Start everything
```bash
docker-compose up --build
```

This will:
- Start PostgreSQL container with schema auto-created
- Build and start the pipeline container
- Run first fetch immediately, then every 15 minutes

### Step 3 — Verify data is being inserted
Open a new terminal:
```bash
docker exec -it stock_db psql -U stockuser -d stockdb

SELECT * FROM pipeline_health;

SELECT * FROM latest_prices;

SELECT * FROM daily_summary LIMIT 10;
```

## 📊 Connect Power BI

1. Open Power BI Desktop
2. Click **Get Data → PostgreSQL database**
3. Enter:
   - Server: `localhost`
   - Database: `stockdb`
4. Enter credentials:
   - Username: `stockuser`
   - Password: `stockpass`
5. Select these views/tables:
   - `latest_prices`
   - `daily_summary`
   - `hourly_trend`
   - `pipeline_health`

### Suggested Visuals

| Visual | Data | Chart Type |
|--------|------|-----------|
| Current Price by Symbol | latest_prices | Card |
| % Change by Symbol | latest_prices | Bar Chart |
| Price Trend Over Time | hourly_trend | Line Chart |
| Daily High vs Low | daily_summary | Clustered Bar |
| Total Volume | daily_summary | Area Chart |
| Pipeline Health | pipeline_health | Table |

## ⚙️ Configuration

Edit `config/settings.py` to change:
- `SYMBOLS` — add/remove stocks or crypto
- `FETCH_INTERVAL_MINUTES` — how often pipeline runs

## 📋 Logs

Pipeline logs are saved to `logs/pipeline.log` and also printed to console.

## 🛑 Stop

```bash
docker-compose down          # Stop containers
docker-compose down -v       # Stop + delete DB data
```
