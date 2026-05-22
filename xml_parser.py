import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Pooja SEC Research Project pooja@email.com"
}


def build_filing_url(cik, accession_number):

    cik = str(cik).lstrip("0")

    accession_clean = accession_number.replace("-", "")

    filing_url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{accession_clean}/"

    return filing_url


def get_filing_index_page(url):

    response = requests.get(url, headers=HEADERS)

    if response.status_code != 200:
        print("Error downloading filing page")
        return None

    return response.text

def extract_xml_link(html, base_url):

    soup = BeautifulSoup(html, "lxml")

    links = soup.find_all("a")

    possible_xml_files = []

    for link in links:

        href = link.get("href")

        if href and href.lower().endswith(".xml"):

            possible_xml_files.append(href)

    print("\nFound XML files:")

    for file in possible_xml_files:
        print(file)

    for file in possible_xml_files:

        lower_file = file.lower()

        if (
            "infotable" in lower_file
            or "informationtable" in lower_file
            or "13f" in lower_file
            or "primary" not in lower_file
        ):

            if file.startswith("/"):
                return "https://www.sec.gov" + file

            return base_url + file

    return None


if __name__ == "__main__":

    cik = "0001067983"

    accession_number = "0001193125-26-054580"

    filing_url = build_filing_url(cik, accession_number)

    print("\nFiling URL:")
    print(filing_url)

    html = get_filing_index_page(filing_url)

    if html:

        xml_link = extract_xml_link(html, filing_url)

        print("\nXML FILE:")
        print(xml_link)