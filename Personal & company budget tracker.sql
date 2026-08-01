DROP TABLE IF EXISTS budget_data;

CREATE TABLE budget_data (
    Transaction_ID  TEXT,
    Date            TEXT,
    Month           TEXT,
    Department      TEXT,
    Category        TEXT,
    Budget_Amount   TEXT,
    Actual_Amount   TEXT,
    Currency        TEXT,
    Approved_By     TEXT,
    Notes           TEXT
);

COPY budget_data 
FROM 'C:\budget_clean.csv' 
DELIMITER ',' 
CSV HEADER;

SELECT * FROM budget_data LIMIT 10;

SELECT COUNT(*) AS total_records 
FROM budget_data;

SELECT DISTINCT department 
FROM budget_data
ORDER BY department;

SELECT 
    department,
    ROUND(SUM(actual_amount::NUMERIC), 2) AS total_spent
FROM budget_data
GROUP BY department
ORDER BY total_spent DESC;

