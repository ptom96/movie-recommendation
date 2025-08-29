import pandas as pd
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

def load_and_preprocess(filepath):
    dfmov = pd.read_csv(filepath)
    dfmov["year"] = dfmov["title"].str.extract(r"\((\d{4})\)")
    dfmov['genres'] = dfmov['genres'].str.split("|")
    dfmov['title'] = dfmov['title'].str.replace(r'\(\d{4}\)', '', regex=True)
    dfmov = dfmov.explode('genres')
    dfmov = dfmov[~dfmov['genres'].str.startswith("(no genres listed)")]
    df_combined = (
    dfmov.groupby(['movieId', 'title', 'year'])['genres']
      .apply(lambda x: ', '.join(sorted(set(x))))  # combine and remove duplicates
      .reset_index()
)
    df_combined.dropna(inplace=True)
    df_combined=df_combined[:10000]
    df_combined["title"] = df_combined["title"].str.strip()
    # replace commas with spaces
    df_combined["genres"] = df_combined["genres"].str.replace(",", " ")

    return df_combined