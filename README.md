````md
# SEC 13F Holdings Pipeline

A FastAPI-based backend data pipeline that fetches SEC 13F filings from the SEC EDGAR system, parses XML holdings data, stores it in PostgreSQL, and exposes REST APIs for querying hedge fund portfolio holdings.

---

# Features

- Fetch latest SEC 13F filings
- Parse XML holdings data
- Store holdings in PostgreSQL
- Duplicate handling using unique constraints
- Multi-fund ingestion pipeline
- FastAPI backend APIs
- Swagger API documentation
- Holdings filtering support
- Sorting and limiting API responses

---

# Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- Requests
- BeautifulSoup4
- Uvicorn

---

# Project Structure

```bash
sec-13f-pipeline/
│
├── sec_api.py
├── run_pipeline.py
├── db.py
├── models.py
├── sec_fetcher.py
├── xml_parser.py
├── holdings_parser.py
├── save_holdings.py
├── create_tables.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
````

---

# Setup Instructions

## Clone Repository

```bash
git clone <your-github-repo>
cd sec-13f-pipeline
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Configure Environment Variables

Create a `.env` file:

```env
DB_URL=postgresql://postgres:password@localhost/sec13f_db
```

---

# Create Database Tables

```bash
python create_tables.py
```

---

# Run Data Ingestion Pipeline

```bash
python run_pipeline.py
```

This pipeline:

* Fetches SEC 13F filings
* Parses XML holdings
* Stores holdings in PostgreSQL
* Prevents duplicate inserts

---

# Run FastAPI Server

```bash
uvicorn sec_api:app --reload
```

---

# API Endpoints

## Get All Funds

```http
GET /funds
```

Returns:

* fund name
* cik
* filing date
* total holdings count

---

## Get Fund Holdings

```http
GET /funds/{cik}/holdings
```

Supports query parameters:

* `limit`
* `company`
* `period`
* `sort`

Example:

```http
GET /funds/0001336528/holdings?limit=5
```

---

# Swagger API Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

---

# Database

PostgreSQL is required for storing holdings data.

---

# Example Output

```json
{
  "company_name": "AMAZON COM INC",
  "cusip": "023135106",
  "shares": 11451981,
  "market_value_usd": 2385104083
}

---

# Author

Pooja

```
```
