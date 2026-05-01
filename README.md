# 🎬 CineMatch — AI-Powered Movie Recommender

> A production-ready hybrid machine-learning movie recommendation web app built with Streamlit, scikit-learn, and the TMDB API.

---

## Features

- **Content-Based Filtering** — TF-IDF vectorisation + cosine similarity across descriptions, genres, and directors
- **Real Movie Posters** — Automatically fetches from TMDB API or display from local files
- **Genre Browser** — Sidebar filter showing top-rated films per genre
- **Surprise Me** — Random curated pick with full TMDB enrichment
- **Live TMDB Integration** — Fetches real posters, overviews, and trailer links (optional)
- **Dark cinema UI** — Custom gold-and-black Streamlit theme
- **Fully cached** — API calls cached via `@st.cache_data` for speed

---

## Project Structure

```
movie_recommender/
├── app.py              ← Streamlit frontend
├── recommender.py      ← Hybrid ML recommendation engine
├── data_loader.py      ← TMDB API integration + caching
├── movies.csv          ← 75-movie curated dataset
├── posters/            ← Local movie poster directory
├── requirements.txt    ← Pinned dependencies
├── .env.example        ← Environment variable template
└── README.md           ← This file
```

---

## Quick Start (with Real Movie Posters)

### 1. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get TMDB API Key (Optional but Recommended)

For real movie posters and trailers:

1. Go to: https://www.themoviedb.org/settings/api
2. Sign up for a free account
3. Request an API key (it's instant)
4. Copy your API key

### 4. Set up your .env file

```bash
cp .env.example .env
```

Edit `.env` and replace:
```
TMDB_API_KEY=your_tmdb_api_key_here
```

with your actual API key:
```
TMDB_API_KEY=abc123xyz789...
```

### 5. Run the app

```bash
streamlit run app.py
```

Open your browser to **http://localhost:8501**

---

## Quick Start Without API Key

The app works without TMDB API! You have two options:

**Option 1: Add Local Posters**
1. Download movie posters (75x750px recommended)
2. Save them in the `posters/` folder as:
   - By movie_id: `51.jpg`, `238.png`
   - By title: `Inception.jpg`, `Fight Club.png`
3. Run the app — it will use your local posters

**Option 2: Use Styled Placeholders**
```bash
pip install -r requirements.txt
streamlit run app.py
```

The app shows beautiful placeholders with movie titles if no posters found.

---

## Poster Priority Order

The app displays posters in this priority:

1. **Local posters** (fastest) — from `posters/` folder
2. **TMDB API** — if you have an API key
3. **Styled placeholder** — elegant fallback with movie title

---

## How the Recommendations Work

### Method 1 — Content-Based Filtering
1. Each movie's `description`, `genres`, and `director` are combined into a single "soup" string.
2. A `TfidfVectorizer` converts all soups into a sparse TF-IDF matrix.
3. `cosine_similarity` produces an N×N similarity matrix.
4. Querying a movie returns the top-N rows with the highest cosine similarity scores.

### Method 2 — Genre-Based Filtering
Filters the dataset by genre substring match, then sorts by rating descending.

### Method 3 — Surprise Me
Random row selection from the full dataset, enriched with live TMDB data.

---

## Extending the Dataset

`movies.csv` uses a simple schema — add rows to grow the catalogue:

| Column      | Type  | Example                    |
|-------------|-------|----------------------------|
| movie_id    | int   | 51                         |
| title       | str   | "Everything Everywhere..." |
| genres      | str   | "Action\|Comedy\|Sci-Fi"   |
| description | str   | 2–3 sentence plot summary  |
| year        | int   | 2022                       |
| rating      | float | 7.8                        |
| director    | str   | "Daniel Kwan"              |

The similarity matrix is rebuilt automatically on next app launch.

---

## Adding Movie Posters Manually

See `posters/README.md` for detailed instructions on adding your own movie poster images.

---

## Dependencies

| Package       | Version | Purpose                         |
|---------------|---------|----------------------------------|
| streamlit     | 1.35+   | Web application framework        |
| pandas        | 2.0+    | Data loading and manipulation    |
| numpy         | 1.24+   | Numerical operations             |
| scikit-learn  | 1.3+    | TF-IDF vectoriser + cosine sim   |
| requests      | 2.31+   | TMDB API HTTP calls              |
| python-dotenv | 1.0+    | .env file loading                |
| Pillow        | 10.0+   | Image processing                 |

---

## Troubleshooting

**Q: No posters showing up?**
- A: Make sure you have either:
  - TMDB API key set in `.env` file, OR
  - Local poster images in `posters/` folder with correct names

**Q: How do I get TMDB API key?**
- A: Go to https://www.themoviedb.org/settings/api and register for a free account

**Q: Can I use other poster sources?**
- A: Yes! Add them to the `posters/` folder with the correct filename format

---

## License

MIT — free to use, modify, and distribute.
