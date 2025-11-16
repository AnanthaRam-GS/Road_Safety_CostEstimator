import requests
import pandas as pd
import tabula
from bs4 import BeautifulSoup
import re
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

CPWD_URL = "https://cpwd.gov.in/Documents/cpwd_publication.aspx"
GEM_SEARCH_URL = "https://mkp.gem.gov.in/market/search?q="
CACHE_PATH = "data/price_cache.csv"


def clean_price(price_str):
    price = re.sub(r"[^\d.]", "", price_str)
    return float(price) if price else None

def fetch_cpwd_prices():
    print("Fetching CPWD market rates...")

    try:
        r = requests.get(CPWD_URL, timeout=10, verify=False)
        soup = BeautifulSoup(r.text, "html.parser")

        dsr_pdf = None
        for link in soup.find_all("a", href=True):
            href = link["href"]
            if "market" in href.lower() and href.endswith(".pdf"):
                dsr_pdf = "https://cpwd.gov.in" + href
                break

        if not dsr_pdf:
            print("No CPWD PDF found.")
            return {}

        pdf_data = requests.get(dsr_pdf, timeout=10, verify=False).content
        pdf_path = "temp_cpwd.pdf"
        with open(pdf_path, "wb") as f:
            f.write(pdf_data)

        tables = tabula.read_pdf(pdf_path, pages="all", multiple_tables=True)
        cpwd_dict = {}

        for table in tables:
            try:
                for i, row in table.iterrows():
                    desc = str(row.get("Description", "")).strip()
                    rate = clean_price(str(row.get("Rate", "")))
                    if desc and rate:
                        cpwd_dict[desc] = rate
            except:
                continue

        return cpwd_dict

    except Exception as e:
        print("CPWD scrape failed:", e)
        return {}

def fetch_gem_price(item_name):
    try:
        url = GEM_SEARCH_URL + item_name.replace(" ", "+")
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")

        prices = []
        for tag in soup.find_all("span", {"class": "item-cost"})[:5]:
            price = clean_price(tag.text)
            if price:
                prices.append(price)

        return sum(prices) / len(prices) if prices else None
    except:
        return None

def get_live_prices(item_list):
    price_dict = {}
    csv_price = pd.read_csv("data/price_list.csv")

    try:
        cpwd_data = fetch_cpwd_prices()
    except:
        cpwd_data = {}

    for item in item_list:
        final = None

        for desc, rate in cpwd_data.items():
            if item.lower() in desc.lower():
                final = rate
                break

        if final is None:
            gem = fetch_gem_price(item)
            if gem:
                final = gem

        if final is None:
            row = csv_price[csv_price["item"] == item]
            if len(row):
                final = float(row.iloc[0]["rate"])

        price_dict[item] = final

    pd.DataFrame(list(price_dict.items()),
                 columns=["item", "rate"]).to_csv(CACHE_PATH, index=False)

    return price_dict

def scrape_cpwd_prices(*args, **kwargs):
    return fetch_cpwd_prices()


def scrape_gem_prices(item_name=None, *args, **kwargs):
    return fetch_gem_price(item_name) if item_name else None


def scrape_live_price(item_name):
    try:
        cpwd = fetch_cpwd_prices()
        for desc, rate in cpwd.items():
            if item_name.lower() in desc.lower():
                return rate
    except:
        pass

    gem = fetch_gem_price(item_name)
    if gem:
        return gem

    try:
        csv_price = pd.read_csv("data/price_list.csv")
        row = csv_price[csv_price["item"] == item_name]
        if len(row):
            return float(row.iloc[0]["rate"])
    except:
        pass

    return None
