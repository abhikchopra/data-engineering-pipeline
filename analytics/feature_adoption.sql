WITH total_users AS (

SELECT COUNT(DISTINCT user_id) AS users
FROM analytics.fact_usage

)

SELECT
    feature_name,
    COUNT(DISTINCT user_id) AS feature_users,
    ROUND(
        COUNT(DISTINCT user_id)
        /
        (SELECT users FROM total_users)
        * 100,
        2
    ) AS adoption_pct
FROM analytics.fact_usage
GROUP BY feature_name
ORDER BY adoption_pct DESC;