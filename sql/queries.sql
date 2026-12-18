-- 1. Total streams and average like ratio by genre
SELECT
    genre,
    COUNT(*) AS track_count,
    SUM(streams) AS total_streams,
    ROUND(AVG(like_ratio_pct), 2) AS avg_like_ratio_pct
FROM streams
GROUP BY genre
ORDER BY total_streams DESC;

-- 2. Platform performance summary
SELECT
    platform,
    COUNT(*) AS tracks,
    SUM(streams) AS total_streams,
    ROUND(AVG(streams), 0) AS avg_streams_per_track
FROM streams
GROUP BY platform
ORDER BY total_streams DESC;

-- 3. Top 5 tracks ranked by engagement (like ratio)
SELECT
    track_name,
    artist,
    genre,
    streams,
    like_ratio_pct,
    RANK() OVER (ORDER BY like_ratio_pct DESC) AS engagement_rank
FROM streams
LIMIT 5;
