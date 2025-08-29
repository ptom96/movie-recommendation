from data_processing import load_and_preprocess
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

#define the file path
filepath = "data/movies.csv"
#load and preprocess data
df = load_and_preprocess(filepath)
# TF-IDF Vectorizer (split by '|')
tfidf = TfidfVectorizer()
tfidf_matrix = tfidf.fit_transform(df["genres"])
# Compute similarity
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
# Save model
with open("content_similarity.pkl", "wb") as f:
    pickle.dump(cosine_sim, f)

# Save movies for later lookup
df.to_pickle("movies.pkl")