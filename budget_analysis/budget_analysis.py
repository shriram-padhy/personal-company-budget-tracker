# ── SECTION 1: IMPORTS ─────────────────────
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ── SECTION 2: LOAD & EXPLORE ──────────────
df = pd.read_csv(r"C:\Users\padhy\Documents\Personal & company Budget Tracker\budget_analysis\budget_clean.csv")

print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data Types:\n", df.dtypes)
print("Missing Values:\n", df.isnull().sum())

df['Budget_Amount'] = pd.to_numeric(df['Budget_Amount'], errors='coerce')
df['Actual_Amount'] = pd.to_numeric(df['Actual_Amount'], errors='coerce')
df['Date'] = pd.to_datetime(df['Date'])

# ── SECTION 3: NUMPY STATISTICS ────────────
print("=" * 40)
print("BASIC STATISTICS")
print("=" * 40)
print("Mean Actual Spend:  ", np.round(np.mean(df['Actual_Amount']), 2))
print("Median Actual Spend:", np.round(np.median(df['Actual_Amount']), 2))
print("Std Deviation:      ", np.round(np.std(df['Actual_Amount']), 2))
print("Min Spend:          ", np.round(np.min(df['Actual_Amount']), 2))
print("Max Spend:          ", np.round(np.max(df['Actual_Amount']), 2))
print("Total Spend:        ", np.round(np.sum(df['Actual_Amount']), 2))
print("Total Budget:       ", np.round(np.sum(df['Budget_Amount']), 2))
print("Overall Variance:   ", np.round(np.sum(df['Actual_Amount']) - np.sum(df['Budget_Amount']), 2))

# ── SECTION 4: PANDAS ANALYSIS ─────────────
print("=" * 40)
print("SPEND BY DEPARTMENT")
print("=" * 40)
dept_spend = df.groupby('Department')['Actual_Amount'].sum().round(2).sort_values(ascending=False)
print(dept_spend)

print("\n" + "=" * 40)
print("MONTHLY SPENDING TREND")
print("=" * 40)
monthly_spend = df.groupby('Month')['Actual_Amount'].sum().round(2)
print(monthly_spend)

print("\n" + "=" * 40)
print("BUDGET VS ACTUAL")
print("=" * 40)
budget_vs_actual = df.groupby('Department').agg(
    Total_Budget=('Budget_Amount', 'sum'),
    Total_Actual=('Actual_Amount', 'sum')
).round(2)
budget_vs_actual['Variance'] = (budget_vs_actual['Total_Actual'] - budget_vs_actual['Total_Budget']).round(2)
budget_vs_actual['Status'] = budget_vs_actual['Variance'].apply(lambda x: 'Over Budget' if x > 0 else 'Under Budget')
print(budget_vs_actual)

print("\n" + "=" * 40)
print("TOP 5 CATEGORIES")
print("=" * 40)
top_categories = df.groupby('Category')['Actual_Amount'].sum().round(2).sort_values(ascending=False).head(5)
print(top_categories)

print("\n" + "=" * 40)
print("OVER BUDGET TRANSACTIONS")
print("=" * 40)
over_budget = df[df['Actual_Amount'] > df['Budget_Amount']]
print(f"Total over budget transactions: {len(over_budget)}")
print(f"Total overspend amount: {round(over_budget['Actual_Amount'].sum() - over_budget['Budget_Amount'].sum(), 2)}")

print("\n" + "=" * 40)
print("MANAGER WISE APPROVALS")
print("=" * 40)
manager_approvals = df.groupby('Approved_By').agg(
    Total_Approvals=('Transaction_ID', 'count'),
    Total_Approved=('Actual_Amount', 'sum')
).round(2).sort_values('Total_Approved', ascending=False)
print(manager_approvals)

# ── SECTION 5: MATPLOTLIB CHARTS ───────────

# Chart 1 — Bar Chart: Spend by Department
plt.figure(figsize=(10, 6))
dept_spend.plot(kind='bar', color='steelblue', edgecolor='black')
plt.title('Total Spend by Department (2024)', fontsize=14, fontweight='bold')
plt.xlabel('Department')
plt.ylabel('Amount (USD)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('charts/dept_spend.png')
plt.show()
print("Chart 1 saved!")

# Chart 2 — Line Chart: Monthly Trend
month_order = ['January','February','March','April','May','June',
               'July','August','September','October','November','December']
monthly_ordered = monthly_spend.reindex(month_order)

plt.figure(figsize=(12, 6))
plt.plot(monthly_ordered.index, monthly_ordered.values, 
         marker='o', color='darkorange', linewidth=2, markersize=8)
plt.title('Monthly Spending Trend (2024)', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Amount (USD)')
plt.xticks(rotation=45)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('charts/monthly_trend.png')
plt.show()
print("Chart 2 saved!")

# Chart 3 — Pie Chart: Category Breakdown
plt.figure(figsize=(8, 8))
top_categories.plot(kind='pie', autopct='%1.1f%%', startangle=140)
plt.title('Top 5 Expense Categories (2024)', fontsize=14, fontweight='bold')
plt.ylabel('')
plt.tight_layout()
plt.savefig('charts/category_pie.png')
plt.show()
print("Chart 3 saved!")

# Chart 4 — Grouped Bar: Budget vs Actual
x = range(len(budget_vs_actual))
width = 0.35

plt.figure(figsize=(12, 6))
plt.bar([i - width/2 for i in x], budget_vs_actual['Total_Budget'], 
        width, label='Budget', color='royalblue', edgecolor='black')
plt.bar([i + width/2 for i in x], budget_vs_actual['Total_Actual'], 
        width, label='Actual', color='tomato', edgecolor='black')
plt.title('Budget vs Actual by Department (2024)', fontsize=14, fontweight='bold')
plt.xlabel('Department')
plt.ylabel('Amount (USD)')
plt.xticks(x, budget_vs_actual.index, rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig('charts/budget_vs_actual.png')
plt.show()
print("Chart 4 saved!")

print("\n✅ All 4 charts saved to charts/ folder!")

# Analysis 7 — Spend by Department and Category
print("=" * 40)
print("DEPT + CATEGORY BREAKDOWN")
print("=" * 40)
dept_cat = df.groupby(['Department', 'Category'])['Actual_Amount'].sum().round(2)
print(dept_cat)

# Analysis 8 — Which month was best/worst for each department
print("=" * 40)
print("BEST MONTH PER DEPARTMENT")
print("=" * 40)
month_order = ['January','February','March','April','May','June',
               'July','August','September','October','November','December']

monthly_dept = df.groupby(['Department', 'Month'])['Actual_Amount'].sum().round(2)
best_month = monthly_dept.groupby('Department').idxmin().apply(lambda x: x[1])
worst_month = monthly_dept.groupby('Department').idxmax().apply(lambda x: x[1])

summary = pd.DataFrame({'Best_Month': best_month, 'Worst_Month': worst_month})
print(summary)

# Analysis 9 — Overspend percentage
print("=" * 40)
print("OVERSPEND % PER DEPARTMENT")
print("=" * 40)
overspend = df.groupby('Department').agg(
    Budget=('Budget_Amount', 'sum'),
    Actual=('Actual_Amount', 'sum')
).round(2)
overspend['Overspend_%'] = ((overspend['Actual'] - overspend['Budget']) / overspend['Budget'] * 100).round(2)
overspend['Status'] = overspend['Overspend_%'].apply(
    lambda x: '🔴 Over' if x > 0 else '🟢 Under')
print(overspend)

# Analysis 10 — Quarterly breakdown
print("=" * 40)
print("QUARTERLY SUMMARY")
print("=" * 40)
quarter_map = {
    'January': 'Q1', 'February': 'Q1', 'March': 'Q1',
    'April': 'Q2', 'May': 'Q2', 'June': 'Q2',
    'July': 'Q3', 'August': 'Q3', 'September': 'Q3',
    'October': 'Q4', 'November': 'Q4', 'December': 'Q4'
}
df['Quarter'] = df['Month'].map(quarter_map)
quarterly = df.groupby('Quarter').agg(
    Total_Budget=('Budget_Amount', 'sum'),
    Total_Actual=('Actual_Amount', 'sum')
).round(2)
quarterly['Variance'] = (quarterly['Total_Actual'] - quarterly['Total_Budget']).round(2)
quarterly['Status'] = quarterly['Variance'].apply(
    lambda x: '🔴 Over' if x > 0 else '🟢 Under')
print(quarterly)

# Analysis 11 — Top 10 biggest overspend transactions
print("=" * 40)
print("TOP 10 BIGGEST OVERSPENDS")
print("=" * 40)
df['Variance'] = (df['Actual_Amount'] - df['Budget_Amount']).round(2)
top_overspend = df[df['Variance'] > 0].nlargest(10, 'Variance')[
    ['Transaction_ID', 'Department', 'Category', 'Budget_Amount', 'Actual_Amount', 'Variance', 'Approved_By']
]
print(top_overspend.to_string())

# Analysis 12 — How closely does actual follow budget?
print("=" * 40)
print("BUDGET VS ACTUAL CORRELATION")
print("=" * 40)
correlation = df['Budget_Amount'].corr(df['Actual_Amount'])
print(f"Correlation: {round(correlation, 4)}")
if correlation > 0.8:
    print("Strong positive correlation — actual spending closely follows budget planning")
elif correlation > 0.5:
    print("Moderate correlation — some departments deviate from budget")
else:
    print("Weak correlation — spending is unpredictable vs budget")


# Chart 5 — Quarterly Budget vs Actual
x = range(len(quarterly))
width = 0.35

plt.figure(figsize=(10, 6))
plt.bar([i - width/2 for i in x], quarterly['Total_Budget'],
        width, label='Budget', color='royalblue', edgecolor='black')
plt.bar([i + width/2 for i in x], quarterly['Total_Actual'],
        width, label='Actual', color='tomato', edgecolor='black')
plt.title('Quarterly Budget vs Actual (2024)', fontsize=14, fontweight='bold')
plt.xlabel('Quarter')
plt.ylabel('Amount (USD)')
plt.xticks(x, quarterly.index)
plt.legend()
plt.tight_layout()
plt.savefig('charts/quarterly_summary.png')
plt.show()
print("Chart 5 saved!")


# Chart 6 — All categories horizontal bar
all_categories = df.groupby('Category')['Actual_Amount'].sum().round(2).sort_values()

plt.figure(figsize=(10, 6))
all_categories.plot(kind='barh', color='mediumseagreen', edgecolor='black')
plt.title('Total Spend by Category (2024)', fontsize=14, fontweight='bold')
plt.xlabel('Amount (USD)')
plt.ylabel('Category')
plt.tight_layout()
plt.savefig('charts/category_horizontal.png')
plt.show()
print("Chart 6 saved!")