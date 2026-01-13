
CREATE DATABASE climate_dashboard;
USE climate_dashboard;

CREATE TABLE country (
    country_id INT AUTO_INCREMENT PRIMARY KEY,
    country_name VARCHAR(255) UNIQUE NOT NULL,
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL
);

CREATE TABLE year_data (
    year_id INT AUTO_INCREMENT PRIMARY KEY,
    year INT UNIQUE NOT NULL
);

CREATE TABLE climatemetric (
    metric_id INT AUTO_INCREMENT PRIMARY KEY,
    country_id INT NOT NULL,
    year_id INT NOT NULL,
    average_temperature FLOAT NOT NULL,
    co2_emissions FLOAT,
    sea_level FLOAT,
    forest_area FLOAT,
    population BIGINT,
    FOREIGN KEY (country_id) REFERENCES country(country_id) ON DELETE CASCADE,
    FOREIGN KEY (year_id) REFERENCES year_data(year_id) ON DELETE CASCADE
);

select * from climate_raw_data limit 10;

INSERT IGNORE INTO country (country_name, latitude, longitude)
SELECT DISTINCT Country, Latitude, Longitude FROM climate_raw_data;

select * from country;

INSERT IGNORE INTO year_data (year)
SELECT DISTINCT Year FROM climate_raw_data;

select * from year_data limit 100

INSERT INTO climatemetric (
  country_id, year_id, average_temperature, co2_emissions, sea_level, forest_area, population
)
SELECT
  c.country_id,
  y.year_id,
  r.Avg_Temperature_degC,
  r.CO2_Emissions_tons_per_capita,
  r.Sea_Level_Rise_mm,
  r.Forest_Area_pct,
  r.Population
FROM climate_raw_data r
JOIN country c ON r.Country = c.country_name
JOIN year_data y ON r.Year = y.year;

select * from year_data;
select * from climatemetric limit 10;
JOIN year_data y ON r.Year = y.year;

SELECT c.name AS country, cm.temperature
FROM climatemetric cm
JOIN country c ON cm.country_id = c.id
JOIN year_data y ON cm.year_id = y.id
WHERE y.year = (
    SELECT MAX(year) FROM year_data
)
ORDER BY cm.temperature DESC
LIMIT 5;

UPDATE climatemetric cm
JOIN country c ON cm.country_id = c.id
JOIN year_data y ON cm.year_id = y.id
SET 
  cm.temperature = 28.4,
  cm.co2 = 414.1,
  cm.sea_level = 1.4,
  cm.forest_area = 22.0
WHERE c.name = 'India' AND y.year = 2023;

INSERT INTO climatemetric (country_id, year_id, temperature, co2, sea_level, forest_area)
VALUES (1, 5, 27.8, 412.3, 1.2, 21.5);

SELECT y.year, AVG(cm.sea_level) AS avg_sea_level
FROM climatemetric cm
JOIN year_data y ON cm.year_id = y.id
GROUP BY y.year
ORDER BY avg_sea_level DESC
LIMIT 1;












