import pandas as pd
import matplotlib.pyplot as plt
from config import OUTPUT_DIR

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned data
df = pd.read_excel(OUTPUT_DIR / "cleaned_tax_data.xlsx")

# Create a figure with 2 subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Plot 1: Status breakdown
status_counts = df['Status'].value_counts()
colors = ['green', 'red'] if 'Pending' in status_counts else ['red', 'green']
ax1.bar(status_counts.index, status_counts.values, color=colors[:len(status_counts)])
ax1.set_title('Tax Filing Status', fontsize=14)
ax1.set_xlabel('Status')
ax1.set_ylabel('Count')
for i, v in enumerate(status_counts.values):
    ax1.text(i, v + 0.5, str(v), ha='center', fontsize=12)

# Plot 2: Top 10 companies by VAT
top_10 = df.nlargest(10, 'VAT_Amount')
ax2.barh(top_10['Company'], top_10['VAT_Amount'], color='skyblue')
ax2.set_title('Top 10 Companies by VAT Amount', fontsize=14)
ax2.set_xlabel('VAT Amount (Ugx)')
ax2.ticklabel_format(style='plain', axis='x')

# Add value labels
for i, v in enumerate(top_10['VAT_Amount']):
    ax2.text(v + 50000, i, f'Ugx {v:,.0f}', va='center', fontsize=9)

plt.tight_layout()
output_path = OUTPUT_DIR / 'tax_dashboard.png'
plt.savefig(output_path, dpi=300, bbox_inches='tight')
print(f"✅ Dashboard saved as '{output_path}'")
plt.show()