--------advanced problems---------

------Ranks departments by Spending------

SELECT 
    department,
    ROUND(SUM(actual_amount::NUMERIC), 2) AS total_spent,
    RANK() OVER(ORDER BY SUM(actual_amount::NUMERIC) DESC) AS spending_rank
FROM budget_data
GROUP BY department;

-------each department's % of total_spending-------

select
	department,
	round(sum(actual_amount::numeric),2)as dept_spent,
	round(sum(actual_amount::numeric)*100/ sum(sum(actual_amount::numeric)) over(),2) as percentage_of_total
from budget_data
group by department
order by dept_spent desc;

-------Running total of spend month by month--------

SELECT 
    month,
    ROUND(SUM(actual_amount::NUMERIC), 2) AS monthly_spend,
    ROUND(SUM(SUM(actual_amount::NUMERIC)) 
        OVER (ORDER BY MIN(date::DATE)), 2) AS running_total
FROM budget_data
GROUP BY month
ORDER BY MIN(date::DATE);

-------month over month spend change------

SELECT 
    month,
    ROUND(SUM(actual_amount::NUMERIC), 2) AS monthly_spend,
    ROUND(SUM(actual_amount::NUMERIC) - LAG(SUM(actual_amount::NUMERIC)) 
        OVER (ORDER BY MIN(date::DATE)), 2) AS change_from_prev_month
FROM budget_data
GROUP BY month
ORDER BY MIN(date::DATE);

------best and worst spending month per department-------

SELECT 
    department,
    month,
    ROUND(SUM(actual_amount::NUMERIC), 2) AS monthly_spend,
    RANK() OVER (PARTITION BY department 
                 ORDER BY SUM(actual_amount::NUMERIC) DESC) AS rank_within_dept
FROM budget_data
GROUP BY department, month
ORDER BY department, rank_within_dept;

------which manager is obsessed with which category?-----

SELECT 
    approved_by,
    category,
    COUNT(*) AS approval_count,
    ROUND(SUM(actual_amount::NUMERIC), 2) AS total_approved,
    RANK() OVER (PARTITION BY approved_by 
                 ORDER BY SUM(actual_amount::NUMERIC) DESC) AS category_rank
FROM budget_data
GROUP BY approved_by, category
ORDER BY approved_by, category_rank;

------filter only rank 1 per manager------

SELECT 
    approved_by,
    category,
	approval_count,
    total_approved
FROM (
    SELECT 
        approved_by,
        category,
		COUNT(*) AS approval_count,
        ROUND(SUM(actual_amount::NUMERIC), 2) AS total_approved,
        RANK() OVER (PARTITION BY approved_by 
                     ORDER BY SUM(actual_amount::NUMERIC) DESC) AS category_rank
    FROM budget_data
    GROUP BY approved_by, category
) ranked
WHERE category_rank = 1
ORDER BY total_approved DESC;

-----which department gets max benefit from a specific category?-----

SELECT 
    category,
    department,
    ROUND(SUM(actual_amount::NUMERIC), 2) AS total_received,
    RANK() OVER (PARTITION BY category 
                 ORDER BY SUM(actual_amount::NUMERIC) DESC) AS rank_in_category
FROM budget_data
GROUP BY department, category
ORDER BY category, rank_in_category;

------combine all the last 3 insights in one view------

SELECT 
    department,
    category,
    approved_by,
	count(*) as approval_count,
    ROUND(SUM(actual_amount::NUMERIC), 2) AS total_spent,
    ROUND(SUM(actual_amount::NUMERIC) - SUM(budget_amount::NUMERIC), 2) AS variance,
    CASE 
        WHEN SUM(actual_amount::NUMERIC) > SUM(budget_amount::NUMERIC) 
        THEN 'Over Budget'
        ELSE 'Under Budget'
    END AS budget_status
FROM budget_data
GROUP BY department, category, approved_by
ORDER BY approval_count DESC, total_spent DESC;
