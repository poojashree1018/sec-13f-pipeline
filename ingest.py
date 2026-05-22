from sec_fetcher import fetch_company_filings, get_13f_filings

from xml_parser import (
    build_filing_url,
    get_filing_index_page,
    extract_xml_link
)

from holdings_parser import (
    download_xml,
    parse_holdings
)

from save_holdings import save_holdings_to_db

from db import SessionLocal
from models import Fund


FUNDS = [
    {
        "name": "Pershing Square",
        "cik": "0001336528"
    },
    {
        "name": "Appaloosa",
        "cik": "0001006438"
    },
    {
        "name": "Coatue",
        "cik": "0001336652"
    },
    {
        "name": "Third Point",
        "cik": "0001040273"
    },
    {
        "name": "Starboard Value",
        "cik": "0001517767"
    }
]


def save_fund(cik, name, filing_date):

    db = SessionLocal()

    existing_fund = db.query(Fund).filter(
        Fund.cik == cik
    ).first()

    if not existing_fund:

        fund = Fund(
            cik=cik,
            name=name,
            last_filing_date=filing_date
        )

        db.add(fund)

    else:

        existing_fund.last_filing_date = filing_date

    db.commit()

    db.close()


def run_pipeline():

    total_holdings = 0

    for fund in FUNDS:

        name = fund["name"]
        cik = fund["cik"]

       
        print(f"PROCESSING: {name}")
       

        company_data = fetch_company_filings(cik)

        if not company_data:
            print("Failed to fetch filings")
            continue

        filings = get_13f_filings(company_data)

        if not filings:
            print("No 13F filings found")
            continue

        latest_filing = filings[0]

        accession_number = latest_filing["accession_number"]

        filing_date = latest_filing["filing_date"]

        print("Latest Filing:", accession_number)

        save_fund(cik, name, filing_date)

        filing_url = build_filing_url(
            cik,
            accession_number
        )

        html = get_filing_index_page(filing_url)

        if not html:
            print("Failed to load filing page")
            continue

        xml_link = extract_xml_link(
            html,
            filing_url
        )

        if not xml_link:
            print("XML not found")
            continue

        print("XML Found")

        xml_data = download_xml(xml_link)

        if not xml_data:
            print("Failed to download XML")
            continue

        holdings = parse_holdings(xml_data)

        print(f"Parsed {len(holdings)} holdings")

        for holding in holdings:

            holding["fund_cik"] = cik

            holding["period_of_report"] = filing_date

        save_holdings_to_db(holdings)

        total_holdings += len(holdings)

  
    print("PIPELINE FINISHED")
    print(f"Total Holdings Parsed: {total_holdings}")
   


if __name__ == "__main__":

    run_pipeline()