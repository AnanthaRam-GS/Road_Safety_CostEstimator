import json
import pandas as pd


def categorize(intervention):
    s = intervention.lower()
    if "sign" in s:
        return "sign"
    if "crossing" in s or "marking" in s:
        return "road_marking"
    if "stud" in s or "delineator" in s or "fmm" in s:
        return "road_furniture"
    if "light" in s or "blinker" in s:
        return "electrical"
    if "pothole" in s:
        return "pavement"
    return "other"


def create_summary(results):
    df = pd.DataFrame(results)
    df["category"] = df["Intervention"].apply(categorize)

    total_cost = df["Total Cost"].sum()
    category_total = df.groupby("category")["Total Cost"].sum().to_dict()

    return {
        "total_interventions": len(df),
        "total_cost": total_cost,
        "category_totals": category_total
    }


def export_json(results):
    package = {
        "project_summary": create_summary(results),
        "interventions": results
    }
    return json.dumps(package, indent=4)
