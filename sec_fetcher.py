import requests
import json

HEADERS = {
    "User-Agent": "Pooja SEC13F Pipeline pooja@email.com"
}


def fetch_company_filings(cik):
    """
    Fetch SEC company submission data
    """

    cik = str(cik).zfill(10)

    url = f"https://data.sec.gov/submissions/CIK{cik}.json"

    response = requests.get(url, headers=HEADERS)

    if response.status_code != 200:
        print("Error fetching SEC data")
        return None

    return response.json()


def get_13f_filings(data):
    """
    Extract only 13F filings
    """

    filings = []

    recent = data.get("filings", {}).get("recent", {})

    forms = recent.get("form", [])
    accession_numbers = recent.get("accessionNumber", [])
    filing_dates = recent.get("filingDate", [])

    for i in range(len(forms)):
        if forms[i] == "13F-HR":

            filings.append({
                "form": forms[i],
                "accession_number": accession_numbers[i],
                "filing_date": filing_dates[i]
            })

    return filings


if __name__ == "__main__":

    cik = "0001067983"

    data = fetch_company_filings(cik)

    if data:

        filings = get_13f_filings(data)

        print(json.dumps(filings[:5], indent=4))