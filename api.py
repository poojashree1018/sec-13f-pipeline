from fastapi import FastAPI
from sqlalchemy import func

from db import SessionLocal
from models import Fund, Holding


app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "SEC 13F Pipeline API Running"
    }


@app.get("/funds")
def get_funds():

    db = SessionLocal()

    funds = db.query(Fund).all()

    result = []

    for fund in funds:

        holdings_count = db.query(func.count(Holding.id)).filter(
            Holding.fund_cik == fund.cik
        ).scalar()

        result.append({
            "cik": fund.cik,
            "name": fund.name,
            "last_filing_date": fund.last_filing_date,
            "total_positions": holdings_count
        })

    db.close()

    return result


@app.get("/funds/{cik}/holdings")
def get_holdings(
    cik: str,
    period: str = None,
    limit: int = None,
    company: str = None,
    sort: str = "desc"
):
    print("FILTER API WORKING")
    db = SessionLocal()

    query = db.query(Holding).filter(
        Holding.fund_cik == cik
    )


    # Filter by reporting period
    if period:

        query = query.filter(
            Holding.period_of_report == period
        )

    # Filter by company name
    if company:

        query = query.filter(
            Holding.company_name.ilike(f"%{company}%")
        )

    # Sorting
    if sort == "asc":

        query = query.order_by(
            Holding.market_value_usd.asc()
        )

    else:

        query = query.order_by(
            Holding.market_value_usd.desc()
        )

    # Limit results
    if limit:

        query = query.limit(limit)

    holdings = query.all()

    result = []

    for holding in holdings:

        result.append({
            "company_name": holding.company_name,
            "cusip": holding.cusip,
            "shares": holding.shares,
            "market_value_usd": holding.market_value_usd,
            "period_of_report": holding.period_of_report
        })

    db.close()

    return result