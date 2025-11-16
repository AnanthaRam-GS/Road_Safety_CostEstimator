import pdfplumber
import pandas as pd
import re


def clean_text(text):
    if not text:
        return ""
    return text.replace("\u2022", "").replace("\u2023", "").replace("•", "").replace("➢", "").strip()


def extract_issues_from_table(df):
    issues = []

    potential_cols = []
    for col in df.columns:
        if "Unnamed" in str(col) or df[col].astype(str).str.contains("➢").any():
            potential_cols.append(col)

    for col in potential_cols:
        col_values = df[col].astype(str).tolist()

        for val in col_values:

            if "➢" in val or "•" in val or "-" in val:
                cleaned = (
                    val.replace("➢", "")
                    .replace("•", "")
                    .replace("-", "")
                    .strip()
                )
                if cleaned:
                    issues.append(cleaned)

    return issues


def parse_pdf_advanced(pdf_file):

    tables = []
    issues_final = []

    with pdfplumber.open(pdf_file) as pdf:

        for page in pdf.pages:

            try:
                extracted_tables = page.extract_tables()
                for t in extracted_tables:
                    if t and len(t) > 1:
                        df = pd.DataFrame(t)
                        df.columns = df.iloc[0]     
                        df = df[1:]                  
                        df = df.reset_index(drop=True)
                        tables.append(df)

          
                        table_issues = extract_issues_from_table(df)
                        issues_final.extend(table_issues)

            except Exception as e:
                print("Table extraction error:", e)

            try:
                text = page.extract_text()
                if text:
                    for line in text.split("\n"):

                        if "➢" in line or "•" in line or "-" in line:
                            cleaned = clean_text(line)
                            if cleaned:
                                issues_final.append(cleaned)

            except:
                pass

    issues_final = list(dict.fromkeys(issues_final))

    return {
        "issues": issues_final,
        "tables": tables
    }
