-- Top 10 happiest countries
SELECT country_name, ladder_score
FROM happiness
ORDER BY ladder_score DESC
LIMIT 10;

-- Average happiness score by region
SELECT regional_indicator, ROUND(AVG(ladder_score), 2) AS avg_score
FROM happiness
GROUP BY regional_indicator
ORDER BY avg_score DESC;

-- Count of countries in each happiness tier
SELECT happiness_tier, COUNT(*) AS total_countries
FROM happiness
GROUP BY happiness_tier;