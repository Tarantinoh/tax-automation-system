import pandas as pd
from config import INPUT_DIR, OUTPUT_DIR

INPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

INPUT_FILE = INPUT_DIR / "raw_tax_data.xlsx"
OUTPUT_FILE = OUTPUT_DIR / "cleaned_tax_data.xlsx"
SUMMARY_FILE = OUTPUT_DIR / "summary_report.txt"


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    if "Status" in df.columns:
        df["Status"] = (
            df["Status"]
            .astype(str)
            .str.strip()
            .str.title()
            .replace({"Pending": "Pending", "Overdue": "Overdue"})
        )

    if "VAT_Amount" in df.columns:
        df["VAT_Amount"] = pd.to_numeric(df["VAT_Amount"], errors="coerce").fillna(0).astype(int)

    if "Due_Date" in df.columns:
        df["Due_Date"] = pd.to_datetime(df["Due_Date"], dayfirst=True, errors="coerce").dt.strftime("%d/%m/%Y")

    return df


def build_summary(df: pd.DataFrame) -> str:
    total_rows = len(df)
    total_vat = df["VAT_Amount"].sum()
    overdue_count = int((df["Status"] == "Overdue").sum()) if "Status" in df.columns else 0
    pending_count = int((df["Status"] == "Pending").sum()) if "Status" in df.columns else 0
    average_vat = df["VAT_Amount"].mean() if "VAT_Amount" in df.columns else 0
    top_companies = df.groupby("Company")["VAT_Amount"].sum().sort_values(ascending=False).head(5)

    lines = [
        "Tax Data Processing Summary",
        "===========================",
        f"Total rows processed: {total_rows}",
        f"Total VAT amount: Ugx {total_vat:,.0f}",
        f"Average VAT amount: Ugx {average_vat:,.0f}",
        f"Overdue filings: {overdue_count}",
        f"Pending filings: {pending_count}",
        "",
        "Top 5 companies by VAT amount:",
    ]

    for company, amount in top_companies.items():
        lines.append(f"- {company}: Ugx {amount:,.0f}")

    return "\n".join(lines)


def main() -> int:
    if not INPUT_FILE.exists():
        print(f"❌ Missing input file: {INPUT_FILE.name}")
        return 1

    df = pd.read_excel(INPUT_FILE)
    df_clean = clean_data(df)
    df_clean.to_excel(OUTPUT_FILE, index=False)

    summary_text = build_summary(df_clean)
    SUMMARY_FILE.write_text(summary_text, encoding="utf-8")

    print(f"✅ Cleaned data saved to '{OUTPUT_FILE}'")
    print(f"✅ Summary saved to '{SUMMARY_FILE}'")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


