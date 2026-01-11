import pandas as pd
import numpy as np

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import pairwise_distances

import pickle


def run_full_song_recommender(
    csv_path="newersongs.csv",
    top_artists_pkl="top_artists.pkl",
    recommendations_out="recommendations.pkl",
    k_clusters=5,
    n_recommendations=5
):
    
    df = pd.read_csv(csv_path, encoding="latin1")

    numeric_features = (
        [f"mfcc{i}" for i in range(13)] +
        [f"chroma{i}" for i in range(12)] +
        [f"sc{i}" for i in range(7)] +
        ["tempo"]
    )

    numeric_features = [col for col in numeric_features if col in df.columns]
    if len(numeric_features) == 0:
        raise ValueError("No numeric features found in dataset. Check column names.")

    # convert to numeric
    df[numeric_features] = df[numeric_features].apply(pd.to_numeric, errors="coerce")
    X = df[numeric_features]

    # standardization (mean = 0, std = 1)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)


    kmeans = KMeans(n_clusters=k_clusters, random_state=42)
    df["cluster"] = kmeans.fit_predict(X_scaled)

    # -------------------------
    # LOAD USER TOP ARTISTS
    # -------------------------
    with open(top_artists_pkl, "rb") as f:
        top_artists = pickle.load(f)

    print("Top artists:", top_artists)

    # find first matching artist
    artist_name = None
    for artist in top_artists:
        if artist in df['artist'].values:
            artist_name = artist
            break

    if not artist_name:
        print("None of your top artists are in the dataset.")
        return []

    # -------------------------
    # PICK A RANDOM SONG BY ARTIST
    # -------------------------
    random_song = df.loc[df['artist'] == artist_name].sample(1)
    random_song_name = random_song["track"].values[0]

    cluster_for_artist = random_song["cluster"].values[0]

    song_vector_artist = np.array(
        random_song[numeric_features].values[0]
    ).reshape(1, -1)

    # -------------------------
    # FIND SONGS IN SAME CLUSTER
    # -------------------------
    recommendations = df[df["cluster"] == cluster_for_artist].copy()
    recommendations = recommendations[recommendations["track"] != random_song_name]

    rec_vector = np.array(recommendations[numeric_features].values)

    # compute distances
    dists = pairwise_distances(song_vector_artist, rec_vector, metric="euclidean")[0]
    recommendations["distance"] = dists

    # sort by nearest
    recommendations = recommendations.sort_values(by="distance")

    print("\nTop recommended songs:")
    print(recommendations[["track", "distance"]].head())

    final_list = recommendations["track"].head(n_recommendations).tolist()

    # -------------------------
    # SAVE OUTPUT
    # -------------------------
    with open(recommendations_out, "wb") as f:
        pickle.dump(final_list, f)

    return final_list
