-- 1 Number of rows in ratings
SELECT COUNT(*) FROM ratings;
-- 2 Ten newest ratings
SELECT * FROM ratings ORDER BY rating_time DESC LIMIT 10;
-- 3 Number of ratings equal to 5.0
SELECT COUNT(*) FROM ratings WHERE rating = 5.0;
-- 4 Mean rating
SELECT AVG(rating) FROM ratings;
-- 5 Rows for each rating value
SELECT rating, COUNT(*) FROM ratings GROUP BY rating ORDER BY rating;
-- 6 Ten users with the most ratings
SELECT user_id, COUNT(*) AS n FROM ratings GROUP BY user_id ORDER BY n DESC LIMIT 10;
-- 7 Comedy titles in alphabetical order
SELECT title FROM movies WHERE genres = 'Comedy' ORDER BY title LIMIT 20;
-- 8 Titles and ratings of user 1
SELECT movies.title, ratings.rating FROM ratings
INNER JOIN movies ON ratings.movie_id = movies.movie_id
WHERE ratings.user_id = 1;
-- 9 Ten titles with the most ratings
SELECT movies.title, COUNT(*) AS n FROM ratings
INNER JOIN movies ON ratings.movie_id = movies.movie_id
GROUP BY movies.movie_id ORDER BY n DESC LIMIT 10;
-- 10 Ten titles with the highest mean rating
SELECT movies.title, AVG(ratings.rating) AS mean FROM ratings
INNER JOIN movies ON ratings.movie_id = movies.movie_id
GROUP BY movies.movie_id ORDER BY mean DESC LIMIT 10;
