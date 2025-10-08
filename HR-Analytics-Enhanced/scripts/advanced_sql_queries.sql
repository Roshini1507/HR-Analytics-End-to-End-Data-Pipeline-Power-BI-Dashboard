-- advanced_sql_queries.sql
-- Examples of analytical queries against the star schema / SQLite DB

-- 1) Rank employees by salary within department
SELECT
  d.department_name,
  e.EmployeeName AS employee_name,
  f.salary,
  RANK() OVER (PARTITION BY d.department_name ORDER BY f.salary DESC) AS salary_rank
FROM fact_employee_performance f
LEFT JOIN dim_employee_raw e ON f.employee_id = e.EmployeeID
LEFT JOIN dim_department d ON f.department_id = d.department_id;

-- 2) Calculate previous salary using LAG (requires time dimension populated)
SELECT
  f.employee_id,
  f.salary,
  LAG(f.salary) OVER (PARTITION BY f.employee_id ORDER BY t.year, t.month) AS prev_salary,
  (f.salary - LAG(f.salary) OVER (PARTITION BY f.employee_id ORDER BY t.year, t.month)) AS change
FROM fact_employee_performance f
LEFT JOIN dim_time t ON f.time_id = t.time_id;

-- 3) Attrition rate by department
WITH dept AS (
  SELECT d.department_name,
         SUM(f.attrition_flag) AS left_count,
         COUNT(*) AS total
  FROM fact_employee_performance f
  LEFT JOIN dim_department d ON f.department_id = d.department_id
  GROUP BY d.department_name
)
SELECT department_name, left_count, total, (CAST(left_count AS FLOAT)/total) AS attrition_rate
FROM dept
ORDER BY attrition_rate DESC;
