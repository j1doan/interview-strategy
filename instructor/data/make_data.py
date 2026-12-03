"""Write synthetic practice data (invented users, movies and ratings) into ./synthetic."""
import csv, random
from pathlib import Path

random.seed(198)
out = Path(__file__).parent / "synthetic"
out.mkdir(exist_ok=True)
genres = ["Action", "Comedy", "Drama", "Horror", "Sci-Fi"]

with open(out / "movies.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["movieId", "title", "genres"])
    for m in range(1, 41):
        picked = random.sample(genres, random.choice([1, 1, 2]))
        w.writerow([m, f"Movie {m:02d} ({random.randint(1980, 2018)})", "|".join(picked)])

with open(out / "ratings.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["userId", "movieId", "rating", "timestamp"])
    for u in range(1, 26):
        # movies 36-40 stay unrated so LEFT JOIN has something to show
        for m in sorted(random.sample(range(1, 36), 20)):
            w.writerow([u, m, random.randint(1, 10) / 2, random.randint(1_500_000_000, 1_530_000_000)])

assert len((out / "ratings.csv").read_text().splitlines()) == 501
assert len((out / "movies.csv").read_text().splitlines()) == 41
print("ok")
