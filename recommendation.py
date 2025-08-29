import pickle
import pandas as pd

# Load movies and similarity matrix
movies = pd.read_pickle("models/movies.pkl")
with open("models/content_similarity.pkl", "rb") as f:
    cosine_sim = pickle.load(f)

indices = pd.Series(movies.index, index=movies["title"]).drop_duplicates()

# Store user preferences
user_preferences = {}

def recommend_content(title, n=5):
    if title not in indices:
        return []
    idx = indices[title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:n+1]
    movie_indices = [i[0] for i in sim_scores]
    return movies["title"].iloc[movie_indices].tolist()
