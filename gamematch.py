"""GameMatch: simple content-based game recommender using TF-IDF + cosine similarity."""
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA = Path(__file__).parent / "data" / "games.csv"

def build_model():
    df = pd.read_csv(DATA)
    text = (df["genres"] + " " + df["genres"] + " " + df["moods"] + " " + df["mode"] + " " + df["pace"] + " " + df["tags"])
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(text)
    similarity = cosine_similarity(matrix)
    return df, similarity

def recommend(title, n=5):
    df, similarity = build_model()
    matches = df.index[df["title"].str.lower() == title.lower()].tolist()
    if not matches:
        raise ValueError(f"Unknown game: {title}")
    i = matches[0]
    ranking = np.argsort(similarity[i])[::-1]
    ranking = [j for j in ranking if j != i][:n]
    return pd.DataFrame({
        "game": [df.loc[j, "title"] for j in ranking],
        "similarity": [similarity[i, j] for j in ranking]
    })

if __name__ == "__main__":
    print(recommend("Minecraft").to_string(index=False))
