import sys

import pandas as pd


def load_ratings(path):
    """Read the ratings file.

    Argument: path of ratings.csv.
    Return value: a DataFrame with the columns of the file.
    """
    return pd.read_csv(path)


def row_count(ratings):
    """Count the rows.

    Argument: a DataFrame of ratings.
    Return value: the number of rows as a whole number.
    """
    return len(ratings)


def column_names(ratings):
    """List the column names.

    Argument: a DataFrame of ratings.
    Return value: a list of column names.
    """
    return list(ratings.columns)


def mean_rating(ratings):
    """Average the rating column.

    Argument: a DataFrame of ratings.
    Return value: the mean as a decimal number.
    Raises ValueError for a DataFrame with zero rows.
    """
    if len(ratings) == 0:
        raise ValueError("no ratings")
    return float(ratings["rating"].mean())


def ratings_per_movie(ratings):
    return ratings.groupby("movieId").size()


def main():
    ratings = load_ratings(sys.argv[1])
    print("rows:", row_count(ratings))
    print("columns:", ", ".join(column_names(ratings)))
    print(f"mean rating: {mean_rating(ratings):.2f}")


if __name__ == "__main__":
    main()
