import pandas as pd

def load_price_table():
    encodings = ["utf-8-sig", "utf-8", "latin1", "ISO-8859-1"]
    df = None

    for enc in encodings:
        try:
            df = pd.read_csv("data/price_list.csv", encoding=enc)
            break
        except:
            continue

    if df is None:
        raise Exception("Could not load price_list.csv in any encoding.")

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace("\ufeff", "")   
        .str.replace("ï»¿", "")      
    )

    if "item" not in df.columns or "rate" not in df.columns:
        raise Exception(" price_list.csv must contain columns: item, rate")

    return df


def get_price(item_name):
    """Returns the price of an item without raising KeyError."""
    df = load_price_table()

    search = item_name.strip().lower()

    matches = df[df["item"].str.strip().str.lower() == search]

    if len(matches) == 0:
        return 0   

    return float(matches.iloc[0]["rate"])
