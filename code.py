import pandas as pd

df = pd.read_csv("movies.csv")

new_movies = pd.DataFrame({
    "title": ["Bahubali", "KGF", "Dangal", "3 Idiots"],
    "genre": ["Action Drama", "Action Crime", "Sports Drama", "Comedy Drama"]
})

df = pd.concat([df, new_movies], ignore_index=True)
df.to_csv("movies.csv", index=False)

print("Movies added!")