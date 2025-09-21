-- 1. Top 10 most viewed videos
SELECT title, videos
FROM youtube_videos
ORDER BY views DESC
LIMIT 10;

-- 2. Category-wise average likes
SELECT category_id, AVG(likes) AS avg_likes
FROM youtube_videos
GROUP BY category_id
ORDEr BY avg_likes DESC

-- 3. Count of videos per channel
SELECT channel_title, COUNT(*) AS total_videos
FROM youtube_videos
GROUP BY channel_title
ORDER BY total_videos DESC
LIMIT 10;


-- 4. Highest like/dislike ratio
SELECT title, likes, dislikes, (likes:: float /NULLIF (dislikes,0)) AS like_dislike_ratio
FROM youtube_videos
ORDER BY like_dislike_ratio DESC
LIMIT 10;