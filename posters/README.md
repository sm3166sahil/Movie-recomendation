# Movie Posters Directory

Add your own movie poster images here to display them in the app!

## How to Add Posters

1. **Create poster files** with names matching either:
   - **movie_id**: `51.jpg`, `238.png` (matches the movie_id from movies.csv)
   - **movie title**: `Inception.jpg`, `The Matrix.png` (matches the title from movies.csv)

2. **Supported formats**: `.jpg`, `.jpeg`, `.png`

3. **Recommended size**: 500x750 pixels (standard movie poster aspect ratio)

4. **Example**:
   - For "Everything Everywhere All at Once" (movie_id: 51), save as: `51.jpg`
   - Or save as: `Everything Everywhere All at Once.jpg`

## Priority Order

The app looks for posters in this order:
1. **Local posters** (this directory) - by movie_id or title
2. **TMDB API** - if you have an API key in `.env`
3. **Styled placeholder** - with movie title if no poster found

## Getting Movie Posters

- **TMDB**: https://www.themoviedb.org/ (free account)
- **IMDb**: https://www.imdb.com/ (search and screenshot)
- **Google Images**: Search "[Movie Title] poster"
- **Posteritati**: https://www.posteritati.com/ (high-quality posters)

## Example

If you have a poster for "Fight Club" (movie_id: 550):
- Save it as `550.jpg` or `Fight Club.jpg`
- Place it in this `posters/` directory
- The app will automatically display it!
