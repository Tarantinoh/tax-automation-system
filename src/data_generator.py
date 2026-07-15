import pandas as pd
import random
from datetime import datetime, timedelta
from config import INPUT_DIR

INPUT_DIR.mkdir(parents=True, exist_ok=True)

# Ugandan company names
companies = [
    "ABC Logistics Ltd", "Kampala Traders", "Jinja Industries", "Mbarara Farms",
    "Gulu Enterprises", "Entebbe Freight", "Masaka Mills", "Fort Portal Tours",
    "Mbale Hardware", "Lira Distributors", "Soroti Packers", "Arua Imports",
    "Mukono Textiles", "Nansana Motors", "Kira Constructions", "Luwero Foods",
    "Apac Fisheries", "Kasese Cements", "Tororo Minerals", "Busia Borders",
    "Rukungiri Tea", "Ishaka Pharma", "Mityana Transport", "Kayunga Farms",
    "Wakiso Steel", "Nakuru Oils", "Kisoro Coffee", "Koboko Traders",
    "Bundibugyo Cacao", "Nebbi Fisheries", "Moroto Mining", "Kotido Livestock",
    "Ngora Mills", "Bukedea Grains", "Kapchorwa Tea", "Kumi Distributors",
    "Pallisa Cotton", "Budaka Traders", "Butaleja Rice", "Namutumba Maize"
]

# TIN prefixes
tin_prefixes = ["TIN", "URA", "R"]

# Periods
periods = ["June 2026", "July 2026", "August 2026", "September 2026"]

# Generate 100 rows
data = []
for i in range(100):
    name = random.choice(companies)
    tin = f"{random.choice(tin_prefixes)}-{random.randint(100000, 999999)}"
    period = random.choice(periods)
    vat_amount = round(random.uniform(500000, 5000000), -3)
    due_date = datetime(2026, random.randint(7, 10), random.randint(1, 28)).strftime("%d/%m/%Y")
    ntrs_code = random.choice(["VAT-001", "VAT-002", "VAT-003", "PAYE-001"])
    # Mixed statuses
    status = random.choice(["Pending", "Pending", "Pending", "Overdue"])
    
    data.append({
        "TIN": tin,
        "Company": name,
        "Period": period,
        "VAT_Amount": vat_amount,
        "NTRS_Code": ntrs_code,
        "Due_Date": due_date,
        "Status": status
    })

# Create DataFrame
df = pd.DataFrame(data)
raw_file = INPUT_DIR / "raw_tax_data.xlsx"

# Save to Excel
df.to_excel(raw_file, index=False)

print(f"✅ 100 rows generated and saved to '{raw_file}'")
print(f"📊 Total VAT Amount: Ugx {df['VAT_Amount'].sum():,.0f}")
print(f"📋 Overdue filings: {len(df[df['Status'] == 'Overdue'])}")