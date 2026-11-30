-- Sample schema (fictional data)
-- log_in_attempts(event_id, username, login_date, login_time, country, ip_address, success)
-- employees(employee_id, device_id, username, department, office)

-- 1. Failed logins after business hours (after 18:00)
SELECT *
FROM log_in_attempts
WHERE login_time > '18:00' AND success = FALSE;

-- 2. Logins on a specific suspicious date and the day before
SELECT *
FROM log_in_attempts
WHERE login_date = '2026-01-09' OR login_date = '2026-01-08';

-- 3. Logins from outside an expected country
SELECT *
FROM log_in_attempts
WHERE NOT country LIKE 'CAN%';

-- 4. Employees in Marketing at East offices (wildcard match)
SELECT *
FROM employees
WHERE department = 'Marketing' AND office LIKE 'East%';

-- 5. Count failed logins per user to spot brute-force targets
SELECT username, COUNT(*) AS failed_attempts
FROM log_in_attempts
WHERE success = FALSE
GROUP BY username
HAVING COUNT(*) >= 5
ORDER BY failed_attempts DESC;

-- 6. Join logins to employee info to identify affected departments
SELECT e.department, COUNT(*) AS failed_attempts
FROM log_in_attempts l
JOIN employees e ON l.username = e.username
WHERE l.success = FALSE
GROUP BY e.department;
