-- 1. Districts with the highest Demographic-Labour Screening Scores.
SELECT
    region_id,
    region_name,
    ROUND(share_67_plus, 2) AS share_67_plus_pct,
    ROUND(unemployment_rate, 2) AS unemployment_rate_pct,
    ROUND(pressure_score, 3) AS screening_score
FROM regional_indicators
ORDER BY pressure_score DESC
LIMIT 10;

-- 2. Observations flagged by at least one transparent anomaly rule.
SELECT
    region_id,
    region_name,
    ROUND(share_67_plus, 2) AS share_67_plus_pct,
    share_67_plus_z_anomaly,
    share_67_plus_iqr_anomaly,
    ROUND(unemployment_rate, 2) AS unemployment_rate_pct,
    unemployment_rate_z_anomaly,
    unemployment_rate_iqr_anomaly
FROM regional_indicators
WHERE any_anomaly = 1
ORDER BY pressure_score DESC;

-- 3. Federal-state comparison derived from district-level observations.
-- These are unweighted district averages, not population-weighted state rates.
SELECT
    federal_state_name,
    COUNT(*) AS district_count,
    ROUND(AVG(share_67_plus), 2) AS mean_district_share_67_plus_pct,
    ROUND(AVG(unemployment_rate), 2) AS mean_district_unemployment_rate_pct,
    ROUND(AVG(pressure_score), 3) AS mean_district_screening_score
FROM regional_indicators
GROUP BY federal_state_code, federal_state_name
ORDER BY mean_district_screening_score DESC;
