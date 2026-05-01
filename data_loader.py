import os
import requests
import streamlit as st
from dotenv import load_dotenv
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import hashlib

load_dotenv()

TMDB_API_KEY = os.getenv("TMDB_API_KEY", "")
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"
POSTERS_DIR = "posters"

# Create posters directory if it doesn't exist
if not os.path.exists(POSTERS_DIR):
    os.makedirs(POSTERS_DIR)


@st.cache_data
def get_tmdb_movie_data(movie_title):
    """Fetch movie data from TMDB API."""
    if not TMDB_API_KEY or TMDB_API_KEY == "your_tmdb_api_key_here":
        return None

    try:
        url = f"{TMDB_BASE_URL}/search/movie"
        params = {
            "api_key": TMDB_API_KEY,
            "query": movie_title,
            "page": 1
        }
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()

        data = response.json()
        if data.get("results"):
            return data["results"][0]
        return None
    except Exception as e:
        return None


def get_local_poster_path(movie_title, movie_id):
    """Check if a local poster exists for the movie."""
    # Try by movie_id first
    for ext in [".jpg", ".jpeg", ".png"]:
        path = os.path.join(POSTERS_DIR, f"{movie_id}{ext}")
        if os.path.exists(path):
            return path

    # Try by movie title
    for ext in [".jpg", ".jpeg", ".png"]:
        path = os.path.join(POSTERS_DIR, f"{movie_title}{ext}")
        if os.path.exists(path):
            return path

    return None


@st.cache_data
def get_movie_poster(movie_title, movie_id=None):
    """Fetch movie poster from local, TMDB, or create placeholder."""
    # Try local poster first
    local_path = get_local_poster_path(movie_title, movie_id)
    if local_path:
        try:
            return Image.open(local_path)
        except Exception:
            pass

    # Try TMDB
    if TMDB_API_KEY and TMDB_API_KEY != "your_tmdb_api_key_here":
        try:
            tmdb_data = get_tmdb_movie_data(movie_title)
            if tmdb_data and tmdb_data.get("poster_path"):
                url = f"{TMDB_IMAGE_BASE}{tmdb_data['poster_path']}"
                response = requests.get(url, timeout=5)
                response.raise_for_status()
                return Image.open(BytesIO(response.content))
        except Exception:
            pass

    # Return styled placeholder
    return create_placeholder_poster(movie_title)


def create_placeholder_poster(movie_title=""):
    """Create a styled placeholder image with movie title."""
    img = Image.new("RGB", (500, 750), color=(15, 15, 35))
    draw = ImageDraw.Draw(img)

    # Add gradient effect with rectangles
    for i in range(750):
        color_value = int(15 + (i / 750) * 30)
        draw.line([(0, i), (500, i)], fill=(color_value, color_value, color_value + 20))

    # Add gold border
    draw.rectangle([(10, 10), (490, 740)], outline=(212, 175, 55), width=3)

    # Add centered text
    text = movie_title[:30] if movie_title else "Movie Poster"
    try:
        # Try to use a built-in font
        font_size = 40
        font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()

    # Draw text with background
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    x = (500 - text_width) // 2
    y = (750 - text_height) // 2

    draw.text((x, y), text, fill=(212, 175, 55), font=font)
    draw.text((x + 1, y + 1), "🎬", fill=(212, 175, 55), font=font)

    return img


def get_trailer_url(movie_title, year):
    """Search YouTube for a movie trailer URL."""
    if not TMDB_API_KEY or TMDB_API_KEY == "your_tmdb_api_key_here":
        return None

    try:
        tmdb_data = get_tmdb_movie_data(movie_title)
        if not tmdb_data:
            return None

        movie_id = tmdb_data["id"]
        url = f"{TMDB_BASE_URL}/movie/{movie_id}/videos"
        params = {"api_key": TMDB_API_KEY}
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()

        data = response.json()
        videos = data.get("results", [])

        for video in videos:
            if video.get("type") == "Trailer" and video.get("site") == "YouTube":
                return f"https://www.youtube.com/watch?v={video['key']}"

        return None
    except Exception as e:
        return None
