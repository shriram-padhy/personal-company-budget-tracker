# ============================================================
#   analysis.py
#   Project  : Personal & Company Budget Tracker (2024)
#   Author   : Shriram Padhy
#   Purpose  : Data loading, exploration, and business analysis
#              using Pandas and NumPy
# ============================================================

import pandas as pd
import numpy as np


# ────────────────────────────────────────────────────────────
# SECTION 1 — DATA LOADING & PREPROCESSING
# Loads the CSV, fixes data types, and adds helper columns
# ────────────────────────────────────────────────────────────

def load_data():
    """
    Loads the budget CSV file, converts data types,
    adds Quarter and Variance columns, and returns
    a clean DataFrame ready for analysis.
    """

    # Load raw CSV into a DataFrame
    df = pd.read_csv(
        r"C:\Users\padhy\Documents\Personal & company Budget Tracker"
        r"\budget_analysis\budget_clean.csv"
    )

    # Convert amount columns from text to numeric
    df['Budget_Amount'] = pd.to_numeric(df['Budget_Amount'], errors='coerce')
    df['Actual_Amount'] = pd.to_numeric(df['Actual_Amount'], errors='coerce')

    # Convert Date column from string to datetime
    df['Date'] = pd.to_datetime(df['Date'])

    # Map each month to its financial quarter
    quarter_map = {
        'January'  : 'Q1', 'February' : 'Q1', 'March'    : 'Q1',
        'April'    : 'Q2', 'May'      : 'Q2', 'June'     : 'Q2',
        'July'     : 'Q3', 'August'   : 'Q3', 'September': 'Q3',
        'October'  : 'Q4', 'November' : 'Q4', 'December' : 'Q4'
    }
    df['Quarter']  = df['Month'].map(quarter_map)

    # Calculate variance (positive = overspend, negative = underspend)
    df['Variance'] = (df['Actual_Amount'] - df['Budget_Amount']).round(2)

    return df


def explore_data(df):
    """
    Prints basic structural information about the dataset —
    shape, column names, data types, and missing values.
    """
    print("=" * 50)
    print("  DATASET OVERVIEW")
    print("=" * 50)

    # Display first 5 rows for a quick preview
    print("\n[ First 5 Rows ]")
    print(df.head())

    # Row and column count
    print(f"\n[ Shape ] {df.shape[0]} rows × {df.shape[1]} columns")

    # All column names
    print("\n[ Columns ]")
    print(df.columns.tolist())

    # Data type of each column
    print("\n[ Data Types ]")
    print(df.dtypes)

    # Count of missing values per column
    print("\n[ Missing Values ]")
    print(df.isnull().sum())
    print("=" * 50)


# ────────────────────────────────────────────────────────────
# SECTION 2 — NUMPY: BASIC STATISTICS
# High-level numerical summary of the Actual_Amount column
# ────────────────────────────────────────────────────────────

def basic_stats(df):
    """
    Uses NumPy to compute key statistical measures —
    mean, median, std deviation, min, max, and totals.
    """
    print("\n" + "=" * 50)
    print("  BASIC STATISTICS  (NumPy)")
    print("=" * 50)

    print(f"  Mean Actual Spend   : ${np.round(np.mean(df['Actual_Amount']), 2):>12,.2f}")
    print(f"  Median Actual Spend : ${np.round(np.median(df['Actual_Amount']), 2):>12,.2f}")
    print(f"  Std Deviation       : ${np.round(np.std(df['Actual_Amount']), 2):>12,.2f}")
    print(f"  Min Single Spend    : ${np.round(np.min(df['Actual_Amount']), 2):>12,.2f}")
    print(f"  Max Single Spend    : ${np.round(np.max(df['Actual_Amount']), 2):>12,.2f}")
    print(f"  ──────────────────────────────────")
    print(f"  Total Actual Spend  : ${np.round(np.sum(df['Actual_Amount']), 2):>12,.2f}")
    print(f"  Total Budget        : ${np.round(np.sum(df['Budget_Amount']), 2):>12,.2f}")
    print(f"  Overall Variance    : ${np.round(np.sum(df['Actual_Amount']) - np.sum(df['Budget_Amount']), 2):>12,.2f}")
    print("=" * 50)


# ────────────────────────────────────────────────────────────
# SECTION 3 — PANDAS: BUSINESS ANALYSIS
# Answers 12 real-world business questions using Pandas
# ────────────────────────────────────────────────────────────

def dept_analysis(df):
    """
    Q1 — Which department spent the most?
    Groups by Department and sums Actual_Amount.
    Returns the result for use in charts.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 1 — SPEND BY DEPARTMENT")
    print("  (Ranked highest to lowest)")
    print("=" * 50)
    dept_spend = (
        df.groupby('Department')['Actual_Amount']
        .sum().round(2)
        .sort_values(ascending=False)
    )
    print(dept_spend.to_string())
    return dept_spend


def monthly_analysis(df):
    """
    Q2 — How did spending change month by month?
    Groups by Month and sums Actual_Amount.
    Returns the result for use in charts.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 2 — MONTHLY SPENDING TREND")
    print("  (Jan → Dec spend totals)")
    print("=" * 50)

    # Reindex to ensure correct calendar order
    month_order = [
        'January','February','March','April','May','June',
        'July','August','September','October','November','December'
    ]
    monthly_spend = (
        df.groupby('Month')['Actual_Amount']
        .sum().round(2)
        .reindex(month_order)
    )
    print(monthly_spend.to_string())
    return monthly_spend


def budget_vs_actual(df):
    """
    Q3 — Which departments are over or under budget?
    Aggregates Budget and Actual, computes Variance and Status.
    Returns the result for use in charts.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 3 — BUDGET vs ACTUAL BY DEPARTMENT")
    print("  (Positive variance = overspent)")
    print("=" * 50)
    bva = df.groupby('Department').agg(
        Total_Budget=('Budget_Amount', 'sum'),
        Total_Actual=('Actual_Amount', 'sum')
    ).round(2)
    bva['Variance'] = (bva['Total_Actual'] - bva['Total_Budget']).round(2)
    bva['Status']   = bva['Variance'].apply(
        lambda x: '🔴 Over Budget' if x > 0 else '🟢 Under Budget'
    )
    print(bva.to_string())
    return bva


def top_categories(df):
    """
    Q4 — Where is most money going category-wise?
    Groups by Category, sums spend, returns top 5.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 4 — TOP 5 EXPENSE CATEGORIES")
    print("  (By total actual spend)")
    print("=" * 50)
    top_cat = (
        df.groupby('Category')['Actual_Amount']
        .sum().round(2)
        .sort_values(ascending=False)
        .head(5)
    )
    print(top_cat.to_string())
    return top_cat


def over_budget_analysis(df):
    """
    Q5 — How many transactions exceeded their budget?
    Filters rows where Actual > Budget and summarises.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 5 — OVER BUDGET TRANSACTIONS")
    print("  (Transactions where actual > budget)")
    print("=" * 50)
    over_budget    = df[df['Actual_Amount'] > df['Budget_Amount']]
    total_over     = len(over_budget)
    total_overspend = round(
        over_budget['Actual_Amount'].sum() - over_budget['Budget_Amount'].sum(), 2
    )
    pct = round((total_over / len(df)) * 100, 1)

    print(f"  Total Over-Budget Transactions : {total_over} out of {len(df)} ({pct}%)")
    print(f"  Total Overspend Amount         : ${total_overspend:,.2f}")


def manager_analysis(df):
    """
    Q6 — Which manager approved the most spend?
    Groups by Approved_By, counts approvals and sums amounts.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 6 — MANAGER WISE APPROVALS")
    print("  (Ranked by total amount approved)")
    print("=" * 50)
    manager = df.groupby('Approved_By').agg(
        Total_Approvals=('Transaction_ID', 'count'),
        Total_Approved =('Actual_Amount',  'sum')
    ).round(2).sort_values('Total_Approved', ascending=False)
    print(manager.to_string())


def dept_category_breakdown(df):
    """
    Q7 — How much did each department spend per category?
    Multi-level groupby on Department + Category.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 7 — DEPARTMENT + CATEGORY BREAKDOWN")
    print("  (Spend per category within each department)")
    print("=" * 50)
    dept_cat = (
        df.groupby(['Department', 'Category'])['Actual_Amount']
        .sum().round(2)
    )
    print(dept_cat.to_string())


def best_worst_month(df):
    """
    Q8 — Which was the best and worst spending month
    for each department?
    Uses idxmin/idxmax on grouped monthly totals.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 8 — BEST & WORST MONTH PER DEPARTMENT")
    print("  (Best = lowest spend | Worst = highest spend)")
    print("=" * 50)
    monthly_dept = df.groupby(['Department', 'Month'])['Actual_Amount'].sum().round(2)
    best_month   = monthly_dept.groupby('Department').idxmin().apply(lambda x: x[1])
    worst_month  = monthly_dept.groupby('Department').idxmax().apply(lambda x: x[1])
    summary      = pd.DataFrame({'Best_Month (Lowest)': best_month,
                                  'Worst_Month (Highest)': worst_month})
    print(summary.to_string())


def overspend_percentage(df):
    """
    Q9 — By what % did each department over or underspend?
    Calculates (Actual - Budget) / Budget * 100.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 9 — OVERSPEND % PER DEPARTMENT")
    print("  (% deviation from budget)")
    print("=" * 50)
    overspend = df.groupby('Department').agg(
        Budget=('Budget_Amount', 'sum'),
        Actual=('Actual_Amount', 'sum')
    ).round(2)
    overspend['Overspend_%'] = (
        (overspend['Actual'] - overspend['Budget']) / overspend['Budget'] * 100
    ).round(2)
    overspend['Status'] = overspend['Overspend_%'].apply(
        lambda x: '🔴 Over' if x > 0 else '🟢 Under'
    )
    print(overspend.to_string())


def quarterly_summary(df):
    """
    Q10 — How did each quarter perform vs budget?
    Maps months to Q1–Q4, then aggregates.
    Returns the result for use in charts.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 10 — QUARTERLY SUMMARY")
    print("  (Q1=Jan–Mar | Q2=Apr–Jun | Q3=Jul–Sep | Q4=Oct–Dec)")
    print("=" * 50)
    quarterly = df.groupby('Quarter').agg(
        Total_Budget=('Budget_Amount', 'sum'),
        Total_Actual=('Actual_Amount', 'sum')
    ).round(2)
    quarterly['Variance'] = (quarterly['Total_Actual'] - quarterly['Total_Budget']).round(2)
    quarterly['Status']   = quarterly['Variance'].apply(
        lambda x: '🔴 Over' if x > 0 else '🟢 Under'
    )
    print(quarterly.to_string())
    return quarterly


def top_overspends(df):
    """
    Q11 — Which individual transactions had the biggest overspend?
    Filters over-budget rows and returns top 10 by Variance.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 11 — TOP 10 BIGGEST OVERSPEND TRANSACTIONS")
    print("  (Individual transactions with highest variance)")
    print("=" * 50)
    top = df[df['Variance'] > 0].nlargest(10, 'Variance')[[
        'Transaction_ID', 'Department', 'Category',
        'Budget_Amount', 'Actual_Amount', 'Variance', 'Approved_By'
    ]]
    print(top.to_string(index=False))


def correlation_analysis(df):
    """
    Q12 — How closely does actual spending follow the budget?
    Uses Pearson correlation between Budget_Amount and Actual_Amount.
    """
    print("\n" + "=" * 50)
    print("  ANALYSIS 12 — BUDGET vs ACTUAL CORRELATION")
    print("  (1.0 = perfect match | 0.0 = no relationship)")
    print("=" * 50)
    correlation = df['Budget_Amount'].corr(df['Actual_Amount'])
    print(f"  Correlation Score : {round(correlation, 4)}")

    if correlation > 0.8:
        print("  Insight : Strong positive correlation —")
        print("            actual spending closely follows budget planning.")
    elif correlation > 0.5:
        print("  Insight : Moderate correlation —")
        print("            some departments deviate significantly from budget.")
    else:
        print("  Insight : Weak correlation —")
        print("            spending is largely unpredictable vs budget.")
    print("=" * 50)