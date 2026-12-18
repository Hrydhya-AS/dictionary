#import pandas as pd 
#df=pd.read_csv(r"C:\smec\workspace\pymysqlworks\G.csv")
#df.columns = df.columns.str.strip().str.replace(' ', '_')
#print(df.columns)

"""import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# 1. Load the dataset
df = pd.read_csv(

# 2. Data Cleaning
# Strip '$' and spaces from currency columns, then convert to numeric (invalid strings like '0.xf' become NaN)
for col in ['Sales', 'Profit', 'Shipping Cost']:
  df[col] = df[col].astype(str).str.replace('$', '', regex=False).str.strip()
  df[col] = pd.to_numeric(df[col], errors='coerce')

# Clean Quantity and Discount columns (invalid strings like 'abc' or 'xxx' become NaN)
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Discount'] = pd.to_numeric(df['Discount'], errors='coerce')

# Clean Segment column and drop rows with missing Segment, Profit, or Sales
df['Segment'] = df['Segment'].astype(str).str.strip()
valid_segments = ['Consumer', 'Corporate', 'Home Office']
df_clean = df[df['Segment'].isin(valid_segments)].dropna(
    subset=['Sales', 'Profit']
)

# 3. Aggregate Metrics by Segment
segment_summary = (
    df_clean.groupby('Segment')
    .agg(
        Total_Orders=('Order ID', 'count'),
        Total_Quantity=('Quantity', 'sum'),
        Total_Sales=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Avg_Profit_Per_Order=('Profit', 'mean'),
    )
    .reset_index()
)

# Calculate Profit Margin (%)
segment_summary['Profit_Margin_%'] = (
segment_summary['Total_Profit'] / segment_summary['Total_Sales']
) * 100

# Sort by Total Profit descending
segment_summary = segment_summary.sort_values(
    by='Total_Profit', ascending=False
)

print('--- Cleaned Segment Performance Summary ---')
print(segment_summary.to_string(index=False))

# 4. Generate Visual Justification Graphs
sns.set_theme(style='whitegrid')
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# Graph 1: Total Profit by Segment
sns.barplot(
    data=segment_summary,
    x='Segment',y='Total_Profit',
    hue='Segment',
    palette='viridis',
    legend=False,
    ax=axes[0],
)
axes[0].set_title(
    'Total Profit by Segment ($)', fontsize=13, fontweight='bold'
)
axes[0].set_xlabel('Customer Segment', fontsize=11)
axes[0].set_ylabel('Total Profit ($)', fontsize=11)
for p in axes[0].patches:
  axes[0].annotate(
      f'${p.get_height():,.0f}',
      (p.get_x() + p.get_width() / 2.0, p.get_height()),
      ha='center',
      va='bottom',
      fontsize=10,
      fontweight='bold',
  )"""

"""
import matplotlib.pyplot as plt
import pandas as pd

# 1. Load data
df = pd.read_csv()

# 2. Clean Profit and Segment columns
df['Profit'] = pd.to_numeric(
    df['Profit'].astype(str).str.replace('$', '', regex=False).str.strip(),
    errors='coerce',
)
df['Segment'] = df['Segment'].astype(str).str.strip()
df = df[df['Segment'].isin(['Consumer', 'Corporate', 'Home Office'])].dropna(
    subset=['Profit']
)

# 3. Calculate Total Profit per Segment
profit_by_segment = (
    df.groupby('Segment')['Profit'].sum().sort_values(ascending=False)
    )

# 4. Plot Single Graph
plt.figure(figsize=(8, 5))
bars = plt.bar(
    profit_by_segment.index,
    profit_by_segment.values,
    color=['#2ecc71', '#3498db', '#95a5a6'],
)

plt.title('Total Profit by Customer Segment ($)', fontsize=14, fontweight='bold')
plt.xlabel('Segment', fontsize=12)
plt.ylabel('Total Profit ($)', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Add profit values on top of bars
for bar in bars:
  yval = bar.get_height()
  plt.text( bar.get_x() + bar.get_width() / 2,
      yval,
      f'${yval:,.0f}',
      ha='center',
      va='bottom',
      fontweight='bold',
  )

plt.tight_layout()
plt.show()"""


import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv(r"C:\smec\workspace\pymysqlworks\G.csv")

# Remove spaces from column names
df.columns = df.columns.str.strip()

# Display first 5 rows
display(df.head())

# Check missing values
print(df.isnull().sum())

# Remove missing Segment values
df = df.dropna(subset=['Segment'])

# Convert Profit into numeric
df['Profit'] = pd.to_numeric(
    df['Profit'].astype(str)
    .str.replace('$', '', regex=False)
    .str.replace(',', '', regex=False)
    .str.strip()
)

# Group by Segment and calculate total profit
result = df.groupby('Segment')['Profit'].sum()

print("\nTotal Profit by Segment:")
display(result)

# Find highest profit
print("\nHighest Profit Segment:", result.idxmax())
print("Highest Profit:", result.max())

# Bar chart
result.plot(kind='bar', color='skyblue')
plt.title('Total Profit by Segment')
plt.xlabel('Customer Segment')
plt.ylabel('Total Profit')
plt.show()

# Pie chart
result.plot(kind='pie', autopct='%1.1f%%')
plt.title('Profit Contribution by Segment')
plt.ylabel('')
plt.show()