# ============================================================
#   main.py
#   Project  : Personal & Company Budget Tracker (2024)
#   Author   : Shriram Padhy
#   Purpose  : Entry point — orchestrates all analysis and
#              chart generation by calling analysis.py
#              and visualizations.py
#
#   Run with : python main.py
#   Output   : Printed analysis in terminal + 6 chart PNGs
#              saved to the charts/ folder
# ============================================================

from analysis       import *
from visualizations import *


# ────────────────────────────────────────────────────────────
# STEP 1 — LOAD & EXPLORE DATA
# ────────────────────────────────────────────────────────────

print("\n" + "🔷" * 25)
print("  PHASE 3 — BUDGET ANALYSIS (2024)")
print("🔷" * 25)

# Load and preprocess the dataset
df = load_data()

# Print structural overview of the dataset
explore_data(df)


# ────────────────────────────────────────────────────────────
# STEP 2 — NUMPY: BASIC STATISTICAL SUMMARY
# ────────────────────────────────────────────────────────────

basic_stats(df)


# ────────────────────────────────────────────────────────────
# STEP 3 — PANDAS: BUSINESS ANALYSIS (12 Questions)
# Results are also stored in variables for use in charts
# ────────────────────────────────────────────────────────────

print("\n\n" + "=" * 50)
print("  PANDAS BUSINESS ANALYSIS")
print("=" * 50)

# Analysis 1  — Spend per department (used in Chart 1)
dept_spend    = dept_analysis(df)

# Analysis 2  — Monthly spending trend (used in Chart 2)
monthly_spend = monthly_analysis(df)

# Analysis 3  — Budget vs Actual by department (used in Chart 4)
bva           = budget_vs_actual(df)

# Analysis 4  — Top 5 expense categories (used in Chart 3)
top_cat       = top_categories(df)

# Analysis 5  — Over budget transaction count and total
over_budget_analysis(df)

# Analysis 6  — Manager wise approval summary
manager_analysis(df)

# Analysis 7  — Department + category breakdown
dept_category_breakdown(df)

# Analysis 8  — Best and worst month per department
best_worst_month(df)

# Analysis 9  — Overspend percentage per department
overspend_percentage(df)

# Analysis 10 — Quarterly budget vs actual (used in Chart 5)
quarterly     = quarterly_summary(df)

# Analysis 11 — Top 10 biggest individual overspends
top_overspends(df)

# Analysis 12 — Pearson correlation: budget vs actual
correlation_analysis(df)


# ────────────────────────────────────────────────────────────
# STEP 4 — MATPLOTLIB: GENERATE & SAVE ALL 6 CHARTS
# ────────────────────────────────────────────────────────────

print("\n\n" + "=" * 50)
print("  MATPLOTLIB VISUALIZATIONS")
print("  Generating 6 charts — close each window to continue")
print("=" * 50)

# Chart 1 — Vertical bar: spend by department
chart_dept_spend(dept_spend)

# Chart 2 — Line chart: monthly spending trend
chart_monthly_trend(monthly_spend)

# Chart 3 — Pie chart: top 5 expense categories
chart_category_pie(top_cat)

# Chart 4 — Grouped bar: budget vs actual by department
chart_budget_vs_actual(bva)

# Chart 5 — Grouped bar: quarterly budget vs actual
chart_quarterly(quarterly)

# Chart 6 — Horizontal bar: all categories by spend
chart_category_horizontal(df)


# ────────────────────────────────────────────────────────────
# COMPLETION SUMMARY
# ────────────────────────────────────────────────────────────

print("\n" + "✅" * 25)
print("  PHASE 3 COMPLETE!")
print("  12 business analyses printed above")
print("  6 charts saved to the charts/ folder:")
print("    → charts/dept_spend.png")
print("    → charts/monthly_trend.png")
print("    → charts/category_pie.png")
print("    → charts/budget_vs_actual.png")
print("    → charts/quarterly_summary.png")
print("    → charts/category_horizontal.png")
print("✅" * 25 + "\n")