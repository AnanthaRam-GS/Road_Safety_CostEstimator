import pandas as pd
from modules.price_scraper import (
    scrape_cpwd_prices,
    scrape_gem_prices
)

fallback_df = pd.read_csv("data/price_list.csv")

cache_df = pd.read_csv("data/price_cache.csv")

def price_from_cache(item):
    df = pd.read_csv("data/price_cache.csv")
    row = df[df["item"].str.lower() == item.lower()]

    if len(row) == 0:
        return None

    col = "rate" if "rate" in row.columns else "price"

    try:
        return float(row.iloc[0][col])
    except:
        return None

def save_to_cache(item, price):
    global cache_df

    new_row = pd.DataFrame({"item": [item], "price": [price]})
    cache_df = pd.concat([cache_df, new_row], ignore_index=True)
    cache_df.to_csv("data/price_cache.csv", index=False)

def price_from_fallback(item):
    row = fallback_df[fallback_df["item"].str.lower() == item.lower()]
    if len(row) == 0:
        return None

    for col in ["price", "rate"]:
        if col in row.columns:
            val = row.iloc[0][col]
            try:
                return float(val)
            except:
                return None

    return None

def get_price(item):
    item = item.strip()

    cached = price_from_cache(item)
    if cached is not None:
        return cached

    cpwd_price = scrape_cpwd_prices(item)
    if isinstance(cpwd_price, dict):  
        cpwd_price = None
    if cpwd_price:
        save_to_cache(item, cpwd_price)
        return cpwd_price

    gem_price = scrape_gem_prices(item)
    if gem_price:
        save_to_cache(item, gem_price)
        return gem_price

    fallback_price = price_from_fallback(item)
    if fallback_price:
        save_to_cache(item, fallback_price)
        return fallback_price

    save_to_cache(item, 0.0)
    return 0.0
