-- =========================================================
-- EV CHARGING ANALYTICS PROJECT
-- Database: ev_charging_analytics
-- Table: charging_sessions
-- =========================================================

-- 1. Create and select the database
CREATE DATABASE IF NOT EXISTS ev_charging_analytics;
USE ev_charging_analytics;

-- 2. Create the charging sessions table
-- If the table already exists and contains imported data, do not
-- run this CREATE TABLE statement again.
CREATE TABLE IF NOT EXISTS charging_sessions (
    session_id VARCHAR(20),
    session_start DATETIME,
    session_end DATETIME,
    date DATE,
    hour INT,
    day_of_week VARCHAR(15),
    month VARCHAR(15),
    city VARCHAR(30),
    station_id VARCHAR(20),
    charger_type VARCHAR(30),
    vehicle_type VARCHAR(30),
    energy_kwh DECIMAL(10,2),
    charging_duration_min DECIMAL(10,1),
    battery_start_pct DECIMAL(5,1),
    battery_end_pct DECIMAL(5,1),
    traffic_index DECIMAL(5,1),
    weather VARCHAR(20),
    utilization_rate DECIMAL(5,3),
    price_per_kwh DECIMAL(10,2),
    discount_pct DECIMAL(5,2),
    amount_paid_inr DECIMAL(12,2),
    payment_method VARCHAR(20),
    session_status VARCHAR(20),
    peak_hour_flag VARCHAR(15)
);

-- 3. Check imported data
SELECT * FROM charging_sessions LIMIT 10;

-- 4. Total charging sessions
SELECT COUNT(*) AS total_charging_sessions
FROM charging_sessions;

-- 5. Total energy consumed
SELECT ROUND(SUM(energy_kwh), 2) AS total_energy_kwh
FROM charging_sessions;

-- 6. Total revenue
SELECT ROUND(SUM(amount_paid_inr), 2) AS total_revenue_inr
FROM charging_sessions;

-- 7. Average charging duration
SELECT ROUND(AVG(charging_duration_min), 2) AS average_duration_minutes
FROM charging_sessions;

-- 8. Charging sessions by city
SELECT city, COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY city
ORDER BY total_sessions DESC;

-- 9. Energy consumed by charger type
SELECT charger_type, ROUND(SUM(energy_kwh), 2) AS total_energy_kwh
FROM charging_sessions
GROUP BY charger_type
ORDER BY total_energy_kwh DESC;

-- 10. Revenue by city
SELECT city, ROUND(SUM(amount_paid_inr), 2) AS total_revenue_inr
FROM charging_sessions
GROUP BY city
ORDER BY total_revenue_inr DESC;

-- 11. Charging sessions by hour
SELECT hour, COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY hour
ORDER BY hour;

-- 12. Charging sessions by day of week
SELECT day_of_week, COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY day_of_week
ORDER BY total_sessions DESC;

-- 13. Charging sessions by month
SELECT month, COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY month
ORDER BY total_sessions DESC;

-- 14. Most-used charger type
SELECT charger_type, COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY charger_type
ORDER BY total_sessions DESC
LIMIT 1;

-- 15. Most popular city by session count
SELECT city, COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY city
ORDER BY total_sessions DESC
LIMIT 1;

-- 16. Sessions by vehicle type
SELECT vehicle_type, COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY vehicle_type
ORDER BY total_sessions DESC;

-- 17. Sessions by payment method
SELECT payment_method, COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY payment_method
ORDER BY total_sessions DESC;

-- 18. Session status breakdown
SELECT session_status, COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY session_status
ORDER BY total_sessions DESC;

-- 19. Peak-hour vs non-peak-hour sessions
SELECT peak_hour_flag, COUNT(*) AS total_sessions
FROM charging_sessions
GROUP BY peak_hour_flag
ORDER BY total_sessions DESC;

-- 20. Average utilization rate by city
SELECT city, ROUND(AVG(utilization_rate), 3) AS average_utilization_rate
FROM charging_sessions
GROUP BY city
ORDER BY average_utilization_rate DESC;
