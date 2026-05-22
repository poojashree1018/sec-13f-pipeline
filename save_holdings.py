from sqlalchemy.exc import IntegrityError

from db import SessionLocal

from models import Holding


def save_holdings_to_db(holdings):

    db = SessionLocal()

    inserted = 0

    skipped = 0

    try:

        for item in holdings:

            holding = Holding(

                fund_cik=item["fund_cik"],

                ticker=None,

                cusip=item["cusip"],

                company_name=item["company"],

                shares=int(item["shares"])
                if item["shares"]
                else 0,

                market_value_usd=int(item["value_thousands"])
                if item["value_thousands"]
                else 0,

                pct_of_portfolio=None,

                period_of_report=item["period_of_report"]
            )

            try:

                db.add(holding)

                db.commit()

                inserted += 1

            except IntegrityError:

                db.rollback()

                skipped += 1

        print(f"Inserted: {inserted}")
        print(f"Skipped duplicates: {skipped}")

    finally:

        db.close()