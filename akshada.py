import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---- Step 1: Create DataFrame manually (as per your Excel) ----
data = {
    "Date": [
        "2025-01-02", "2025-01-03", "2025-01-04", "2025-01-05",
        "2025-01-06", "2025-01-07", "2025-01-08", "2025-01-09"
    ],
    "Product": [
        "Coffee Beans", "Tea Pack", "Milk Powder", "Cold Drink",
        "Sugar Packet", "Bread Loaf", "Butter Pack", "Biscuit Pack"
    ],
    "Category": [
        "Beverages", "Beverages", "Dairy", "Beverages",
        "Grocery", "Bakery", "Dairy", "Bakery"
    ],
    "Region": [
        "North Zone", "South Zone", "East Zone", "West Zone",
        "North Zone", "South Zone", "East Zone", "West Zone"
    ],
    "Quantity": [120, 90, 75, 60, 110, 85, 70, 95],
    "Unit Price": [250, 200, 180, 120, 90, 50, 150, 60],
    "Total Sales": [30000, 18000, 13500, 7200, 9900, 4250, 10500, 5700],
    "Profit": [5000, 2500, 1800, 1200, 1500, 700, 1600, 850]
}

dataset = pd.DataFrame(data)

# ---- Step 2: Show data preview ----
print("Dataset Preview:")
print(dataset.head())

# ---- Step 3: Correlation heatmap ----
plt.figure(figsize=(6, 4))
sns.heatmap(dataset.select_dtypes(include=['number']).corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# ---- Step 4: Save correlation matrix to Excel ----
corr = dataset.select_dtypes(include=['number']).corr()
output_path = "correlation_heatmap.xlsx"

with pd.ExcelWriter(output_path, engine='xlsxwriter') as writer:
    corr.to_excel(writer, sheet_name='Correlation')
    workbook = writer.book
    worksheet = writer.sheets['Correlation']
    
    # Add heatmap style color scale
    worksheet.conditional_format(
        1, 1, corr.shape[0], corr.shape[1],
        {'type': '3_color_scale',
         'min_color': '#2c7bb6',
         'mid_color': '#ffffbf',
         'max_color': '#d7191c'}
    )

print(f"✅ Excel file '{output_path}' created successfully.")
