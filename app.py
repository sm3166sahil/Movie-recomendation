import streamlit as st
import pandas as pd
import random
from recommender import MovieRecommender
from data_loader import get_tmdb_movie_data, get_movie_poster, get_trailer_url

# Page config
st.set_page_config(
    page_title="🎬 CineMatch",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark cinema theme
st.markdown("""
    <style>
    :root {
        --primary-gold: #d4af37;
        --dark-bg: #0a0e27;
        --card-bg: #1a1f3a;
        --text-light: #e0e0e0;
    }

    body {
        background-color: var(--dark-bg);
        color: var(--text-light);
    }

    .main {
        background-color: var(--dark-bg);
    }

    .stButton>button {
        background-color: var(--primary-gold);
        color: var(--dark-bg);
        font-weight: bold;
        border-radius: 5px;
        border: none;
    }

    .stButton>button:hover {
        background-color: #e5c158;
    }

    .movie-card {
        background-color: var(--card-bg);
        padding: 20px;
        border-radius: 8px;
        border-left: 4px solid var(--primary-gold);
        margin: 10px 0;
    }

    .rating {
        color: var(--primary-gold);
        font-weight: bold;
        font-size: 1.2em;
    }
    </style>
""", unsafe_allow_html=True)

# Load data and recommender
@st.cache_resource
def load_recommender():
    movies_df = pd.read_csv("movies.csv")
    return MovieRecommender(movies_df)

recommender = load_recommender()

# Sidebar
st.sidebar.markdown("## 🎬 CineMatch")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    ["🏠 Home", "🔍 Find Similar", "🎭 Browse by Genre", "🎲 Surprise Me"]
)

# Main content
if page == "🏠 Home":
    st.markdown("# 🎬 CineMatch — AI-Powered Movie Recommendations")
    st.markdown("""
    Discover your next favorite film with our intelligent recommendation engine.

    **How it works:**
    - **Content-Based Filtering** — Analyzes plot, genres, and directors to find similar movies
    - **Genre Browsing** — Explore top-rated films by your favorite genres
    - **Surprise Me** — Get a random curated pick from our collection

    Use the navigation menu on the left to get started!
    """)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📊 Movies", len(recommender.movies_df))
    with col2:
        st.metric("🎭 Genres", len(recommender.get_all_genres()))
    with col3:
        st.metric("⭐ Avg Rating", f"{recommender.movies_df['rating'].mean():.1f}")

elif page == "🔍 Find Similar":
    st.markdown("## Find Similar Movies")

    movie_titles = sorted(recommender.movies_df["title"].tolist())
    selected_movie = st.selectbox(
        "Pick a movie you like:",
        movie_titles
    )

    n_recommendations = st.slider("How many recommendations?", 3, 10, 5)

    if st.button("🔍 Find Similar", use_container_width=True):
        recommendations = recommender.content_based_recommend(
            selected_movie,
            n=n_recommendations
        )

        if recommendations.empty:
            st.warning("No recommendations found.")
        else:
            st.success(f"Found {len(recommendations)} similar movies!")

            for idx, movie in recommendations.iterrows():
                col1, col2 = st.columns([1, 3])

                with col1:
                    poster = get_movie_poster(movie['title'], movie['movie_id'])
                    st.image(poster, use_container_width=True)

                with col2:
                    st.markdown(f"### {movie['title']}")
                    st.markdown(f"**Rating:** <span class='rating'>⭐ {movie['rating']}/10</span>", unsafe_allow_html=True)
                    st.markdown(f"**Year:** {movie['year']}")
                    st.markdown(f"**Genres:** {movie['genres'].replace('|', ', ')}")
                    st.markdown(f"**Director:** {movie['director']}")
                    st.markdown(f"**Description:** {movie['description']}")

                    trailer_url = get_trailer_url(movie['title'], movie['year'])
                    if trailer_url:
                        st.markdown(f"[▶️ Watch Trailer]({trailer_url})")

elif page == "🎭 Browse by Genre":
    st.markdown("## Browse by Genre")

    genres = recommender.get_all_genres()
    selected_genre = st.selectbox("Select a genre:", genres)

    n_movies = st.slider("How many movies?", 3, 15, 5)

    if st.button("🎭 Browse Genre", use_container_width=True):
        genre_movies = recommender.genre_based_recommend(
            selected_genre,
            n=n_movies
        )

        if genre_movies.empty:
            st.warning("No movies found for this genre.")
        else:
            st.success(f"Found {len(genre_movies)} {selected_genre} movies!")

            for idx, movie in genre_movies.iterrows():
                st.markdown(f"**{movie['title']}** ({movie['year']}) — ⭐ {movie['rating']}/10")
                st.caption(f"{movie['genres']} | {movie['director']}")
                st.markdown(f"*{movie['description']}*")
                st.markdown("---")

elif page == "🎲 Surprise Me":
    st.markdown("## 🎲 Surprise Me!")
    st.markdown("Get a random movie recommendation from our curated collection.")

    if st.button("🎲 Give Me a Surprise!", use_container_width=True, key="surprise_btn"):
        random_movie = recommender.movies_df.sample(1).iloc[0]

        col1, col2 = st.columns([1, 3])

        with col1:
            poster = get_movie_poster(random_movie['title'], random_movie['movie_id'])
            st.image(poster, use_container_width=True)

        with col2:
            st.markdown(f"### {random_movie['title']}")
            st.markdown(f"**Rating:** <span class='rating'>⭐ {random_movie['rating']}/10</span>", unsafe_allow_html=True)
            st.markdown(f"**Year:** {random_movie['year']}")
            st.markdown(f"**Genres:** {random_movie['genres'].replace('|', ', ')}")
            st.markdown(f"**Director:** {random_movie['director']}")
            st.markdown(f"**Description:** {random_movie['description']}")

            trailer_url = get_trailer_url(random_movie['title'], random_movie['year'])
            if trailer_url:
                st.markdown(f"[▶️ Watch Trailer]({trailer_url})")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #888;'>
    <small>CineMatch v1.0 | Built with Streamlit | Powered by TF-IDF & Cosine Similarity</small>
</div>
""", unsafe_allow_html=True)
