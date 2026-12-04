import pandas as pd
import pytest

from stats import column_names, mean_rating, ratings_per_movie, row_count

RATINGS = pd.DataFrame(
    {"userId": [1, 1, 2], "movieId": [10, 20, 10], "rating": [4.0, 5.0, 3.0], "timestamp": [1, 2, 3]}
)


def test_row_count():
    assert row_count(RATINGS) == 3


def test_row_count_empty():
    assert row_count(RATINGS.head(0)) == 0


def test_column_names():
    assert column_names(RATINGS) == ["userId", "movieId", "rating", "timestamp"]


def test_mean_rating():
    assert mean_rating(RATINGS) == 4.0


def test_mean_rating_one_row():
    assert mean_rating(RATINGS.head(1)) == 4.0


def test_mean_rating_empty():
    with pytest.raises(ValueError):
        mean_rating(RATINGS.head(0))


def test_ratings_per_movie():
    assert ratings_per_movie(RATINGS)[10] == 2


def test_ratings_per_movie_total():
    assert ratings_per_movie(RATINGS).sum() == 3
