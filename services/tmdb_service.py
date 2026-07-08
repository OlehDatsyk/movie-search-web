"""
TMDBService
===========
A thin, well-documented wrapper around The Movie Database (TMDb) API.

Keeping all external API logic in one "service" class (instead of
scattering `requests.get(...)` calls inside the Flask routes) is a
professional architecture pattern: it separates concerns, makes the
code testable, and means the rest of the app never needs to know the
exact shape of TMDb's raw JSON responses.
"""

import requests


class TMDBServiceError(Exception):
    """Raised whenever the TMDb API cannot be reached or returns an error."""
    pass


class TMDBService:
    BASE_URL = "https://api.themoviedb.org/3"
    IMAGE_BASE_URL = "https://image.tmdb.org/t/p"
    POSTER_SIZE = "w500"
    BACKDROP_SIZE = "w1280"
    PROFILE_SIZE = "w185"

    def __init__(self, api_key: str):
        self.api_key = api_key

    # ----------------------------------------------------------------
    # Internal helpers
    # ----------------------------------------------------------------
    def _get(self, endpoint: str, params: dict = None) -> dict:
        """Perform a GET request against TMDb and return parsed JSON."""
        if not self.api_key:
            raise TMDBServiceError(
                "TMDB_API_KEY is missing. Add it to your .env file. "
                "See the README.md for step-by-step instructions."
            )

        params = params or {}
        params["api_key"] = self.api_key

        url = f"{self.BASE_URL}{endpoint}"

        try:
            response = requests.get(url, params=params, timeout=10)
        except requests.exceptions.RequestException as exc:
            raise TMDBServiceError(f"Could not reach TMDb API: {exc}") from exc

        if response.status_code == 401:
            raise TMDBServiceError(
                "TMDb rejected the API key (401 Unauthorized). "
                "Double-check the TMDB_API_KEY value in your .env file."
            )
        if not response.ok:
            raise TMDBServiceError(
                f"TMDb API returned an error: {response.status_code} {response.text}"
            )

        return response.json()

    def _poster_url(self, path):
        return f"{self.IMAGE_BASE_URL}/{self.POSTER_SIZE}{path}" if path else None

    def _backdrop_url(self, path):
        return f"{self.IMAGE_BASE_URL}/{self.BACKDROP_SIZE}{path}" if path else None

    def _profile_url(self, path):
        return f"{self.IMAGE_BASE_URL}/{self.PROFILE_SIZE}{path}" if path else None

    def _simplify_movie(self, movie: dict) -> dict:
        """Convert a raw TMDb movie object into the shape our front-end expects."""
        return {
            "id": movie.get("id"),
            "title": movie.get("title"),
            "overview": movie.get("overview"),
            "poster_url": self._poster_url(movie.get("poster_path")),
            "backdrop_url": self._backdrop_url(movie.get("backdrop_path")),
            "release_date": movie.get("release_date"),
            "year": (movie.get("release_date") or "")[:4] or "N/A",
            "rating": round(movie.get("vote_average", 0), 1),
            "vote_count": movie.get("vote_count", 0),
            "genre_ids": movie.get("genre_ids", []),
        }

    # ----------------------------------------------------------------
    # Public API
    # ----------------------------------------------------------------
    def search_movies(self, query: str, page: int = 1) -> dict:
        """Search TMDb for movies matching `query`."""
        data = self._get(
            "/search/movie",
            params={"query": query, "page": page, "include_adult": "false"},
        )
        return {
            "page": data.get("page", 1),
            "total_pages": data.get("total_pages", 1),
            "total_results": data.get("total_results", 0),
            "results": [self._simplify_movie(m) for m in data.get("results", [])],
        }

    def get_popular_movies(self, page: int = 1) -> dict:
        """Return a page of currently popular movies."""
        data = self._get("/movie/popular", params={"page": page})
        return {
            "page": data.get("page", 1),
            "total_pages": data.get("total_pages", 1),
            "total_results": data.get("total_results", 0),
            "results": [self._simplify_movie(m) for m in data.get("results", [])],
        }

    def get_movie_details(self, movie_id: int) -> dict:
        """
        Return full details for one movie, including:
          - genres
          - top-billed cast (actors)
          - an official YouTube trailer key (if available)
        """
        data = self._get(
            f"/movie/{movie_id}",
            params={"append_to_response": "credits,videos"},
        )

        genres = [g["name"] for g in data.get("genres", [])]

        cast_raw = data.get("credits", {}).get("cast", [])[:10]
        cast = [
            {
                "name": actor.get("name"),
                "character": actor.get("character"),
                "profile_url": self._profile_url(actor.get("profile_path")),
            }
            for actor in cast_raw
        ]

        trailer_key = None
        videos = data.get("videos", {}).get("results", [])
        # Prefer an official YouTube "Trailer", fall back to any YouTube video.
        for video in videos:
            if video.get("site") == "YouTube" and video.get("type") == "Trailer":
                trailer_key = video.get("key")
                break
        if not trailer_key:
            for video in videos:
                if video.get("site") == "YouTube":
                    trailer_key = video.get("key")
                    break

        return {
            "id": data.get("id"),
            "title": data.get("title"),
            "tagline": data.get("tagline"),
            "overview": data.get("overview"),
            "poster_url": self._poster_url(data.get("poster_path")),
            "backdrop_url": self._backdrop_url(data.get("backdrop_path")),
            "release_date": data.get("release_date"),
            "year": (data.get("release_date") or "")[:4] or "N/A",
            "runtime": data.get("runtime"),
            "rating": round(data.get("vote_average", 0), 1),
            "vote_count": data.get("vote_count", 0),
            "genres": genres,
            "cast": cast,
            "trailer_url": (
                f"https://www.youtube.com/watch?v={trailer_key}" if trailer_key else None
            ),
        }
