# ============================================================
#   visualizations.py
#   Project  : Personal & Company Budget Tracker (2024)
#   Author   : Shriram Padhy
#   Purpose  : All Matplotlib charts for the budget analysis
#              Each function saves a PNG to the charts/ folder
# ============================================================

import matplotlib.pyplot as plt

# Correct calendar order for month-based charts
MONTH_ORDER = [
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December'
]


# ────────────────────────────────────────────────────────────
# CHART 1 — BAR CHART: Total Spend by Department
# Shows which department spent the most in 2024
# ────────────────────────────────────────────────────────────

def chart_dept_spend(dept_spend):
    """
    Vertical bar chart showing total actual spend
    per department, sorted highest to lowest.
    Saved to: charts/dept_spend.png
    """
    print("\n[ Generating Chart 1 — Spend by Department ]")

    plt.figure(figsize=(10, 6))

    # Plot department spend as vertical bars
    dept_spend.plot(kind='bar', color='steelblue', edgecolor='black')

    # Labels and formatting
    plt.title('Total Spend by Department (2024)', fontsize=14, fontweight='bold')
    plt.xlabel('Department', fontsize=11)
    plt.ylabel('Amount (USD)', fontsize=11)
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()

    # Save and display
    plt.savefig('charts/dept_spend.png', dpi=150)
    plt.show()
    print("  ✅ Chart 1 saved → charts/dept_spend.png")


# ────────────────────────────────────────────────────────────
# CHART 2 — LINE CHART: Monthly Spending Trend
# Shows how total company spend changed each month
# ────────────────────────────────────────────────────────────

def chart_monthly_trend(monthly_spend):
    """
    Line chart showing total actual spend per month
    from January to December in correct calendar order.
    Saved to: charts/monthly_trend.png
    """
    print("\n[ Generating Chart 2 — Monthly Spending Trend ]")

    # Reorder months into correct Jan → Dec sequence
    monthly_ordered = monthly_spend.reindex(MONTH_ORDER)

    plt.figure(figsize=(12, 6))

    # Plot monthly trend as a line with data point markers
    plt.plot(
        monthly_ordered.index,
        monthly_ordered.values,
        marker='o',
        color='darkorange',
        linewidth=2,
        markersize=8,
        label='Actual Spend'
    )

    # Labels and formatting
    plt.title('Monthly Spending Trend (2024)', fontsize=14, fontweight='bold')
    plt.xlabel('Month', fontsize=11)
    plt.ylabel('Amount (USD)', fontsize=11)
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()
    plt.tight_layout()

    # Save and display
    plt.savefig('charts/monthly_trend.png', dpi=150)
    plt.show()
    print("  ✅ Chart 2 saved → charts/monthly_trend.png")


# ────────────────────────────────────────────────────────────
# CHART 3 — PIE CHART: Top 5 Expense Categories
# Shows percentage share of the 5 biggest expense types
# ────────────────────────────────────────────────────────────

def chart_category_pie(top_categories):
    """
    Pie chart showing the percentage breakdown of the
    top 5 expense categories by total actual spend.
    Saved to: charts/category_pie.png
    """
    print("\n[ Generating Chart 3 — Top 5 Category Pie Chart ]")

    plt.figure(figsize=(8, 8))

    # Plot as pie with percentage labels
    top_categories.plot(
        kind='pie',
        autopct='%1.1f%%',
        startangle=140,
        shadow=True
    )

    # Labels and formatting
    plt.title('Top 5 Expense Categories (2024)', fontsize=14, fontweight='bold')
    plt.ylabel('')   # Hide default y-label on pie charts
    plt.tight_layout()

    # Save and display
    plt.savefig('charts/category_pie.png', dpi=150)
    plt.show()
    print("  ✅ Chart 3 saved → charts/category_pie.png")


# ────────────────────────────────────────────────────────────
# CHART 4 — GROUPED BAR CHART: Budget vs Actual by Department
# Side-by-side bars to compare planned vs actual spend
# ────────────────────────────────────────────────────────────

def chart_budget_vs_actual(bva):
    """
    Grouped bar chart comparing Total Budget (blue) vs
    Total Actual (red) for each department.
    Saved to: charts/budget_vs_actual.png
    """
    print("\n[ Generating Chart 4 — Budget vs Actual ]")

    x     = range(len(bva))
    width = 0.35   # width of each bar

    plt.figure(figsize=(12, 6))

    # Budget bars (left of centre)
    plt.bar(
        [i - width / 2 for i in x],
        bva['Total_Budget'],
        width,
        label='Budget',
        color='royalblue',
        edgecolor='black'
    )

    # Actual bars (right of centre)
    plt.bar(
        [i + width / 2 for i in x],
        bva['Total_Actual'],
        width,
        label='Actual',
        color='tomato',
        edgecolor='black'
    )

    # Labels and formatting
    plt.title('Budget vs Actual by Department (2024)', fontsize=14, fontweight='bold')
    plt.xlabel('Department', fontsize=11)
    plt.ylabel('Amount (USD)', fontsize=11)
    plt.xticks(x, bva.index, rotation=45, ha='right')
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()

    # Save and display
    plt.savefig('charts/budget_vs_actual.png', dpi=150)
    plt.show()
    print("  ✅ Chart 4 saved → charts/budget_vs_actual.png")


# ────────────────────────────────────────────────────────────
# CHART 5 — GROUPED BAR CHART: Quarterly Budget vs Actual
# Shows budget performance across Q1, Q2, Q3, Q4
# ────────────────────────────────────────────────────────────

def chart_quarterly(quarterly):
    """
    Grouped bar chart comparing Budget vs Actual
    for each quarter (Q1 through Q4).
    Saved to: charts/quarterly_summary.png
    """
    print("\n[ Generating Chart 5 — Quarterly Budget vs Actual ]")

    x     = range(len(quarterly))
    width = 0.35

    plt.figure(figsize=(10, 6))

    # Budget bars
    plt.bar(
        [i - width / 2 for i in x],
        quarterly['Total_Budget'],
        width,
        label='Budget',
        color='royalblue',
        edgecolor='black'
    )

    # Actual bars
    plt.bar(
        [i + width / 2 for i in x],
        quarterly['Total_Actual'],
        width,
        label='Actual',
        color='tomato',
        edgecolor='black'
    )

    # Labels and formatting
    plt.title('Quarterly Budget vs Actual (2024)', fontsize=14, fontweight='bold')
    plt.xlabel('Quarter', fontsize=11)
    plt.ylabel('Amount (USD)', fontsize=11)
    plt.xticks(x, quarterly.index)
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()

    # Save and display
    plt.savefig('charts/quarterly_summary.png', dpi=150)
    plt.show()
    print("  ✅ Chart 5 saved → charts/quarterly_summary.png")


# ────────────────────────────────────────────────────────────
# CHART 6 — HORIZONTAL BAR CHART: All Categories Spend
# Shows every category ranked from lowest to highest spend
# ────────────────────────────────────────────────────────────

def chart_category_horizontal(df):
    """
    Horizontal bar chart showing total actual spend for
    all expense categories sorted from lowest to highest.
    Saved to: charts/category_horizontal.png
    """
    print("\n[ Generating Chart 6 — All Categories Horizontal Bar ]")

    # Aggregate spend per category, sorted ascending for readability
    all_categories = (
        df.groupby('Category')['Actual_Amount']
        .sum().round(2)
        .sort_values(ascending=True)
    )

    plt.figure(figsize=(10, 6))

    # Plot as horizontal bars
    all_categories.plot(kind='barh', color='mediumseagreen', edgecolor='black')

    # Labels and formatting
    plt.title('Total Spend by Category (2024)', fontsize=14, fontweight='bold')
    plt.xlabel('Amount (USD)', fontsize=11)
    plt.ylabel('Category', fontsize=11)
    plt.grid(axis='x', linestyle='--', alpha=0.5)
    plt.tight_layout()

    # Save and display
    plt.savefig('charts/category_horizontal.png', dpi=150)
    plt.show()
    print("  ✅ Chart 6 saved → charts/category_horizontal.png")