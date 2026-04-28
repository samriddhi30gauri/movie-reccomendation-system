import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv('movies.csv')

# Convert genre to vectors
cv = CountVectorizer()
vectors = cv.fit_transform(movies['genre']).toarray()

# Calculate similarity
similarity = cosine_similarity(vectors)

# Recommendation function
def recommend(movie_name):
    try:
        index = movies[movies['title'] == movie_name].index[0]
        distances = similarity[index]

        movies_list = sorted(list(enumerate(distances)),
                             reverse=True,
                             key=lambda x: x[1])[1:6]

        print("\nRecommended Movies:\n")
        for i in movies_list:
            print(movies.iloc[i[0]].title)
    except:
        print("Movie not found!")

# Example
recommend("Avatar")