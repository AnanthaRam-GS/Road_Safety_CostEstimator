import pandas as pd
import math

irc_df = pd.read_csv("data/irc_standards.csv")

def clean(s):
    if pd.isna(s):
        return None
    return str(s).strip()


def get_rule_row(intervention):
    row = irc_df[irc_df["intervention"] == intervention]
    return row.iloc[0] if len(row) > 0 else None

def get_irc_rules(intervention):
    row = get_rule_row(intervention)
    if row is None:
        return {}

    return {
        "irc_code": clean(row.get("irc_code")),
        "clause": clean(row.get("clause")),
        "description": clean(row.get("description")),
        "pole_height_m": row.get("pole_height_m"),
        "foundation_m3": row.get("foundation_m3"),
        "stripe_width_mm": row.get("stripe_width_mm"),
        "gap_width_mm": row.get("gap_width_mm"),
        "thickness_mm": row.get("thickness_mm"),
        "beads_rate": row.get("beads_rate"),
        "spacing_m": row.get("spacing_m"),
        "notes": clean(row.get("notes"))
    }


def validate_against_irc(intervention, quantities):
    row = get_rule_row(intervention)
    if row is None:
        return []

    issues = []

    if "pole_length_m" in quantities and not pd.isna(row.get("pole_height_m")):
        expected = row["pole_height_m"]
        actual = quantities["pole_length_m"]
        if abs(expected - actual) > 0.25:
            issues.append(
                f"Pole height mismatch: IRC requires {expected} m, but computed {actual} m."
            )

    if "foundation_m3" in quantities and not pd.isna(row.get("foundation_m3")):
        expected = row["foundation_m3"]
        actual = quantities["foundation_m3"]
        if abs(expected - actual) > 0.02:
            issues.append(
                f"Foundation volume mismatch: IRC requires {expected} m³, but computed {actual} m³."
            )

    if "stripe_width_mm" in quantities and not pd.isna(row.get("stripe_width_mm")):
        expected = row["stripe_width_mm"]
        actual = quantities["stripe_width_mm"]
        if actual != expected:
            issues.append(
                f"Stripe width mismatch: IRC requires {expected} mm, got {actual} mm."
            )

    if "spacing_m" in quantities and not pd.isna(row.get("spacing_m")):
        expected = row["spacing_m"]
        actual = quantities["spacing_m"]
        if expected != actual:
            issues.append(
                f"Road stud spacing mismatch: IRC requires {expected} m spacing."
            )

    if "thickness_mm" in quantities and not pd.isna(row.get("thickness_mm")):
        expected = row["thickness_mm"]
        actual = quantities["thickness_mm"]
        if actual != expected:
            issues.append(
                f"Marking thickness mismatch: IRC requires {expected} mm."
            )

    return issues

def generate_engineering_note(intervention):
    row = get_rule_row(intervention)
    if row is None:
        return "As per IRC guidelines, this intervention is recommended for ensuring road user safety."

    text = (
        f"**Engineering Justification (IRC Standard)**\n\n"
        f"- **IRC Code:** {clean(row['irc_code'])}\n"
        f"- **Clause:** {clean(row['clause'])}\n"
        f"- **Requirement:** {clean(row['description'])}\n\n"
    )

    if not pd.isna(row.get("notes")):
        text += f"- **Notes:** {row['notes']}\n\n"

    text += (
        "This intervention is proposed in compliance with mandatory design\n"
        "requirements specified by the Indian Roads Congress for ensuring safety,\n"
        "proper visibility, and operational consistency along the road corridor."
    )

    return text
