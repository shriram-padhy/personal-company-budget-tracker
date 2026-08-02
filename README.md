# 💰 Personal & Company Budget Tracker | End-to-End Analytics Project

> Transforming 216 raw financial transactions into actionable business intelligence
> using Excel, PostgreSQL, Python, and Power BI — uncovering $68K in overspend
> and delivering a live interactive dashboard for management decision-making.

---

## 🏆 Project Highlights

| Metric | Value |
|--------|-------|
| 📦 Dataset Size | 216 transactions × 10 columns (Jan–Dec 2024) |
| 🏢 Departments Analyzed | 6 (Engineering, Sales, Marketing, Operations, Finance, HR) |
| 🗄️ SQL Queries Written | 16 (including Window Functions & Subqueries) |
| 🐍 Python Analyses | 12 business questions answered |
| 📊 Charts Generated | 6 Matplotlib visualizations |
| 💡 Key Finding | 52% of transactions exceeded budget ($68K total overspend) |
| 🔗 Data Pipeline | PostgreSQL → Python → Power BI (live connection) |

---

## 🛠️ Tech Stack

![Excel](https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python_3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

---

## 📋 Problem Statement

A mid-sized company needed clarity on its 2024 budget performance across departments
and expense categories. The raw data was messy — inconsistent formatting, missing
values, and no structure for analysis. The goal was to:

- ✅ Clean and standardize the raw expense data
- ✅ Build a queryable database to answer business questions
- ✅ Perform deep EDA to surface spending patterns and anomalies
- ✅ Deliver an interactive dashboard management could actually use

---

## 🗂️ Project Structure
```
budget-tracker-analysis/
│
├── 📄 README.md
│
├── 📁 data/
│ └── budget_clean.csv ← Cleaned dataset (216 rows × 10 columns)
│
├── 📁 sql/
│ └── budget_analysis.sql ← 16 business queries
│
├── 📁 python/
│ ├── analysis.py ← 12 business analyses (Pandas + NumPy)
│ ├── visualizations.py ← 6 Matplotlib charts
│ ├── main.py ← Entry point — runs full pipeline
│ └── requirements.txt ← Dependencies
│
├── 📁 charts/
│ ├── dept_spend.png ← Bar chart: spend by department
│ ├── monthly_trend.png ← Line chart: monthly trend
│ ├── category_pie.png ← Pie chart: category breakdown
│ ├── budget_vs_actual.png ← Grouped bar: budget vs actual
│ ├── quarterly_summary.png ← Grouped bar: Q1–Q4 summary
│ └── category_horizontal.png ← Horizontal bar: all categories
│
└── 📁 powerbi/
└── dashboard_screenshot.png ← Final interactive dashboard
```
---

## 📊 Key Business Insights

💡 INSIGHT 1 — Engineering is the #1 spending department at $255,557 (25.9% of total)
💡 INSIGHT 2 — Salaries alone consume 75% of the $988K total company spend
💡 INSIGHT 3 — 113 of 216 transactions (52%) exceeded their individual budgets
💡 INSIGHT 4 — Total overspend across the company = $68,712
💡 INSIGHT 5 — Company still finished UNDER overall budget by $7,654
💡 INSIGHT 6 — December was the highest spend month ($92,940) — classic year-end spike
💡 INSIGHT 7 — August was the most efficient month ($73,221)
💡 INSIGHT 8 — Carol White approved the most spend — $264,541 across 57 transactions
💡 INSIGHT 9 — 0.85 Pearson correlation — actual spend closely tracks budget planning
💡 INSIGHT 10 — Marketing saved the most — $9,929 under budget for the year

---

## 📁 Phase 1 — Data Cleaning (Excel)

**Raw data issues identified and fixed:**

| Issue Found | Fix Applied | Excel Tool Used |
|-------------|------------|-----------------|
| Inconsistent department casing (`MARKETING`, `engineering`) | Standardized to Title Case | `PROPER()` |
| Month stored as numbers (`1`, `2`, `3`) | Converted to month names | `IF()` + `TEXT()` |
| Amount fields with `$` sign (stored as text) | Stripped and converted to numeric | `SUBSTITUTE()` + `VALUE()` |
| 9 missing values in `Actual_Amount` | Filled with column average | `AVERAGE()` + Go To Special |
| Trailing spaces in Category column | Removed whitespace | `TRIM()` |
| No Variance or Budget Status | Added calculated columns | `IF()` formula |
| No summary view | Built Pivot Table (Dept × Month) | PivotTable |

---

## 🗄️ Phase 2 — SQL Analysis (PostgreSQL)

**16 queries covering 4 levels of SQL complexity:**

```sql
-- Sample: Rank managers by category spend (Window Function + Subquery)
SELECT approved_by, category, approval_count, total_approved
FROM (
    SELECT
        approved_by,
        category,
        COUNT(*)                                              AS approval_count,
        ROUND(SUM(actual_amount::NUMERIC), 2)                AS total_approved,
        RANK() OVER (PARTITION BY approved_by
                     ORDER BY SUM(actual_amount::NUMERIC) DESC) AS category_rank
    FROM budget_data
    GROUP BY approved_by, category
) ranked
WHERE category_rank = 1
ORDER BY total_approved DESC;
```

| Concept | Queries Written |
|---------|----------------|
| Basic Aggregations (GROUP BY, SUM, COUNT) | 5 queries |
| Filtering & Conditional Logic (WHERE, HAVING, CASE WHEN) | 4 queries |
| Window Functions (RANK, LAG, Running Total) | 4 queries |
| Subqueries & Multi-level Analysis | 3 queries |

---

## 🐍 Phase 3 — Python EDA (Pandas + NumPy + Matplotlib)

**Code structured into 3 modular files following Separation of Concerns:**

```python
# Sample: Quarterly performance analysis
quarter_map = {
    'January':'Q1', 'February':'Q1', 'March':'Q1',
    'April':'Q2',   'May':'Q2',      'June':'Q2',
    'July':'Q3',    'August':'Q3',   'September':'Q3',
    'October':'Q4', 'November':'Q4', 'December':'Q4'
}
df['Quarter'] = df['Month'].map(quarter_map)

quarterly = df.groupby('Quarter').agg(
    Total_Budget = ('Budget_Amount', 'sum'),
    Total_Actual = ('Actual_Amount', 'sum')
).round(2)
quarterly['Variance'] = quarterly['Total_Actual'] - quarterly['Total_Budget']
quarterly['Status']   = quarterly['Variance'].apply(
    lambda x: 'Over Budget' if x > 0 else 'Under Budget'
)
```

**NumPy Statistical Summary:**

| Statistic | Value | Interpretation |
|-----------|-------|---------------|
| Mean Spend | $4,575 | Average per transaction |
| Median Spend | $2,576 | Salaries skew the mean upward |
| Std Deviation | $4,698 | High variance — spend ranges from $305 to $19,915 |
| Total Spend | $988,346 | Full year company expenditure |
| Total Budget | $996,000 | Planned annual spend |

---

## 📈 Charts Preview

### 📊 Total Spend by Department
![Dept Spend](charts/dept_spend.png)

### 📈 Monthly Spending Trend (Jan → Dec)
![Monthly Trend](charts/monthly_trend.png)

### 📊 Budget vs Actual by Department
![Budget vs Actual](charts/budget_vs_actual.png)

### 🍩 Top 5 Expense Categories
![Category Pie](charts/category_pie.png)

---

## 📊 Phase 4 — Power BI Dashboard

**Live connection to PostgreSQL — no manual CSV imports needed.**

**DAX Calculated Columns:**
```dax
Variance = budget_data[actual_amount] - budget_data[budget_amount]
Status   = IF(budget_data[Variance] > 0, "Over Budget", "Under Budget")
Quarter  = SWITCH(budget_data[month],
               "January","Q1",  "February","Q1",  "March","Q1",
               "April","Q2",    "May","Q2",        "June","Q2",
               "July","Q3",     "August","Q3",     "September","Q3",
               "October","Q4",  "November","Q4",   "December","Q4")
```

**DAX Measures:**
```dax
Total Spend    = SUM(budget_data[actual_amount])
Total Budget   = SUM(budget_data[budget_amount])
Total Variance = [Total Spend] - [Total Budget]
```

**Dashboard Components:**

| Visual | Purpose |
|--------|---------|
| 3 KPI Cards | Total Spend ($988K), Budget ($996K), Variance (-$8K) |
| Clustered Bar Chart | Spend by department — ranked highest to lowest |
| Line Chart | Monthly spending trend Jan → Dec |
| Donut Chart | Expense category breakdown by % |
| Table with Conditional Formatting | Budget vs Actual — 🔴 Over / 🟢 Under |
| Department Slicer | Filter all visuals by department |
| Month Slicer | Filter all visuals by month |

![Dashboard](powerbi/dashboard_screenshot.png)

---

## ⚙️ How to Run

**1. Clone the repository**
```bash
git clone https://github.com/shrirampadhy/budget-tracker-analysis.git
cd budget-tracker-analysis
```

**2. Install Python dependencies**
```bash
pip install -r python/requirements.txt
```

**3. Run the full Python analysis**
```bash
cd python
python main.py
```

**4. For SQL** — import `data/budget_clean.csv` into PostgreSQL and run
queries from `sql/budget_analysis.sql` in pgAdmin.

**5. For Power BI** — open `.pbix` file and update PostgreSQL credentials.

---

## 📚 Project Phases

| Phase | Tool | What Was Done | Status |
|-------|------|--------------|--------|
| 1 — Data Cleaning | Microsoft Excel | Fixed 5 data quality issues, built Pivot Table | ✅ Done |
| 2 — SQL Analysis | PostgreSQL + pgAdmin | 16 queries across 4 complexity levels | ✅ Done |
| 3 — Python EDA | Pandas, NumPy, Matplotlib | 12 analyses + 6 charts in modular codebase | ✅ Done |
| 4 — Dashboard | Power BI Desktop | Live PostgreSQL dashboard with DAX + slicers | ✅ Done |
| 5 — Portfolio | GitHub | Documented + published | ✅ Done |

---

## 👤 Author

**Shriram Padhy**
M.Sc Chemistry — IIT (BHU) Varanasi | Aspiring Data Analyst

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/sriram-padhy-7299421b5)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/shriram-padhy)

---

<p align="center">
  <i>Built to demonstrate end-to-end data analytics skills across the full
  analyst stack — from messy raw data to executive-ready dashboard.</i>
</p>
