import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import streamlit as st


class MovieRecommender:
    def __init__(self, movies_df):
        """Initialize the recommender with a movies DataFrame."""
        self.movies_df = movies_df.copy()
        self.tfidf_matrix = None
        self.cosine_sim_matrix = None
        self._build_similarity_matrix()

    def _build_similarity_matrix(self):
        """Build the TF-IDF similarity matrix."""
        # Create soup: description + genres + director
        self.movies_df["soup"] = (
            self.movies_df["description"].fillna("") + " " +
            self.movies_df["genres"].fillna("").str.replace("|", " ") + " " +
            self.movies_df["director"].fillna("")
        )

        # Vectorize
        tfidf = TfidfVectorizer(
            stop_words="english",
            max_features=5000,
            ngram_range=(1, 2)
        )
        self.tfidf_matrix = tfidf.fit_transform(self.movies_df["soup"])

        # Compute cosine similarity
        self.cosine_sim_matrix = cosine_similarity(self.tfidf_matrix)

    def content_based_recommend(self, movie_title, n=5):
        """Get top N recommendations based on content similarity."""
        try:
            # Find the movie index
            idx = self.movies_df[
                self.movies_df["title"].str.lower() == movie_title.lower()
            ].index[0]

            # Get similarity scores
            sim_scores = list(enumerate(self.cosine_sim_matrix[idx]))
            sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

            # Get top N (excluding the movie itself)
            sim_scores = sim_scores[1:n+1]
            movie_indices = [i[0] for i in sim_scores]

            return self.movies_df.iloc[movie_indices]
        except IndexError:
            return pd.DataFrame()

    def genre_based_recommend(self, genre, n=5):
        """Get top N movies filtered by genre."""
        genre_movies = self.movies_df[
            self.movies_df["genres"].str.contains(genre, case=False, na=False)
        ]
        return genre_movies.nlargest(n, "rating")

    def get_all_genres(self):
        """Extract all unique genres from the dataset."""
        all_genres = set()
        for genres_str in self.movies_df["genres"].dropna():
            all_genres.update(genres_str.split("|"))
        return sorted(list(all_genres))

    def get_movie_by_title(self, title):
        """Get a single movie by title."""
        result = self.movies_df[
            self.movies_df["title"].str.lower() == title.lower()
        ]
        return result.iloc[0] if not result.empty else None
