import pandas as pd
import re

irc_df = pd.read_csv("data/irc_standards.csv")
fallback_df = pd.read_csv("data/intervention_master.csv")

def clean(s):
    if pd.isna(s):
        return None
    return str(s).strip()


def parse_size(text):
    if not isinstance(text, str):
        return None

    text = text.lower().replace(" ", "").replace("mm", "")

    if "x" in text:
        w, h = text.split("x")
        return (int(w), int(h))

    if text.isdigit():
        return int(text)

    return None

def get_irc(intervention):
    row = irc_df[irc_df["intervention"] == intervention]

    if len(row) == 0:
        return {}

    r = row.iloc[0]

    return {
        "irc_code": clean(r.get("irc_code")),
        "clause": clean(r.get("clause")),
        "description": clean(r.get("description")),
        "pole_height_m": r.get("pole_height_m", None),
        "foundation_m3": r.get("foundation_m3", None),
        "stripe_width_mm": r.get("stripe_width_mm", None),
        "gap_width_mm": r.get("gap_width_mm", None),
        "thickness_mm": r.get("thickness_mm", None),
        "beads_rate": r.get("beads_rate", None),
        "spacing_m": r.get("spacing_m", None),
        "notes": clean(r.get("notes"))
    }

def get_fallback(intervention):
    row = fallback_df[fallback_df["intervention"] == intervention]

    if len(row) == 0:
        return {}

    r = row.iloc[0]

    return {
        "category": clean(r.get("category")),
        "shape": clean(r.get("shape")),
        "default_size_mm": parse_size(clean(r.get("default_size_mm"))),
        "aluminium_thickness_mm": r.get("aluminium_thickness_mm", None),
        "wastage": r.get("wastage", 0),
        "stripe_width_mm": r.get("stripe_width_mm", None),
        "gap_width_mm": r.get("gap_width_mm", None),
        "thickness_mm": r.get("thickness_mm", None),
        "beads_rate": r.get("beads_rate", None),
        "spacing_m": r.get("spacing_m", None)
    }

def normalize_category(cat):
    if not cat:
        return "other"

    cat = cat.lower().strip()

    if "sign" in cat:
        return "sign"

    if "mark" in cat:
        return "road_marking"

    if "furniture" in cat or "delineator" in cat or "fmm" in cat:
        return "road_furniture"

    if "light" in cat or "blinker" in cat or "electrical" in cat:
        return "electrical"

    if "pothole" in cat or "pave" in cat:
        return "pavement"

    return "other"

def get_intervention_specs(intervention):
    fb = get_fallback(intervention)
    irc = get_irc(intervention)

    category = normalize_category(fb.get("category"))

    specs = {
        "intervention": intervention,
        "category": category,
        "shape": fb.get("shape"),
        "default_size_mm": fb.get("default_size_mm"),
        "irc": irc,
        "fallback": fb
    }

    return specs
