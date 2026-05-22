import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Pooja SEC Research Project pooja@email.com"
}


def download_xml(xml_url):

    response = requests.get(xml_url, headers=HEADERS)

    if response.status_code != 200:
        print("Error downloading XML")
        return None

    return response.text


def parse_holdings(xml_data):

    soup = BeautifulSoup(xml_data, "xml")

    holdings = []

    info_tables = soup.find_all("infoTable")

    for info in info_tables:

        company = info.find("nameOfIssuer")
        cusip = info.find("cusip")
        value = info.find("value")
        shares = info.find("sshPrnamt")

        holding = {
            "company": company.text if company else None,
            "cusip": cusip.text if cusip else None,
            "value_thousands": value.text if value else None,
            "shares": shares.text if shares else None
        }

        holdings.append(holding)

    return holdings


if __name__ == "__main__":

    xml_url = "https://www.sec.gov/Archives/edgar/data/1067983/000119312526054580/50240.xml"

    xml_data = download_xml(xml_url)

    if xml_data:

        holdings = parse_holdings(xml_data)

        print("\nTOTAL HOLDINGS:")
        print(len(holdings))

        print("\nFIRST 10 HOLDINGS:\n")

        for holding in holdings[:10]:
            print(holding)