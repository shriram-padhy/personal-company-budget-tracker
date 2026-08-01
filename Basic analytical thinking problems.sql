
-----------Basic Business analytical Thinking-----------


SELECT * FROM budget_data LIMIT 10;

-----total no. of data?------

SELECT COUNT(*) AS total_records 
FROM budget_data;

------what are the different types of departments?------

SELECT DISTINCT department 
FROM budget_data
ORDER BY department;

-----which department spend most?------

SELECT 
    department,
    ROUND(SUM(actual_amount::NUMERIC), 2) AS total_spent
FROM budget_data
GROUP BY department
ORDER BY total_spent DESC;

------Actual spending vs Budget allocated for every department?-----

select
	department,
	round(sum(actual_amount::numeric),2) as total_actual,
	round(sum(budget_amount::numeric),2) as total_budget,
	round(sum(actual_amount::numeric)-sum(budget_amount::numeric), 2) as variance
from budget_data
group by department
order by variance desc;

------What is the expenses per month?------

select
	month,
	round(sum(actual_amount::numeric),2) as spending_per_month
from budget_data
group by month
order by min(date::DATE);

-----TOP 5 expense categories-----

select
	category,
	round(sum(actual_amount::numeric),2) as total_spent
from budget_data
group by category
order by total_spent desc
limit 5;

-----which department went over budget?------

select
	department,
	round(sum(actual_amount::numeric),2) as total_actual,
	round(sum(budget_amount::numeric),2) as total_budget,
	round(sum(actual_amount::numeric)-sum(budget_amount::numeric), 2) as over_spend
from budget_data
group by department, category
having sum(actual_amount::numeric)>sum(budget_amount::numeric)
order by over_spend desc

------which manager is approving the most money?-----

select 
	approved_by as manager,
	round(sum(actual_amount::numeric),2) as total_amount_approved
from budget_data
group by manager
order by total_amount_approved desc;

-----which manager has approved which department?-----
-----brakedown of each manager's approvals by departments----

select
	approved_by as manager,
	department,
	count(*) as approvals,
	round(sum(actual_amount::numeric),2) as total_amount_approved
from budget_data
group by manager, department
order by manager, total_amount_approved desc;

-----which manager is approving over budget expenses?------

select
	approved_by as manager,
	count(*) as over_budget_count,
	round(sum(actual_amount::numeric)-sum(budget_amount::numeric), 2) as over_budget_expenses
from budget_data
where actual_amount::numeric > budget_amount::numeric
group by manager
order by over_budget_expenses desc;