"""
Movie Search Web Application
==============================
Main Flask application entry point.

This file wires together the Flask app, its configuration, and the routes
that serve both the front-end page and the JSON API endpoints consumed by
the JavaScript running in the browser.

Author: Generated for the user
"""

from flask import Flask, render_template, request, jsonify
from config import Config
from services.tmdb_service import TMDBService, TMDBServiceError


def create_app():
    """
    Application factory.

    Using a factory function (instead of creating the Flask app in the
    global scope) is considered a professional / best-practice pattern
    because it makes the app easier to test and configure.
    """
    app = Flask(__name__)
    app.config.from_object(Config)

    # Fail fast (but gracefully) if the API key is missing, so the
    # developer immediately understands what to fix.
    tmdb_service = TMDBService(api_key=app.config.get("TMDB_API_KEY"))

    # ------------------------------------------------------------------
    # Page routes
    # ------------------------------------------------------------------
    @app.route("/")
    def index():
        """Render the single-page application shell."""
        return render_template("index.html")

    # ------------------------------------------------------------------
    # API routes
    # ------------------------------------------------------------------
    @app.route("/api/search")
    def api_search():
        """
        Search for movies.

        Query params:
            query (str): the search term typed by the user
            page  (int): optional pagination (defaults to 1)
        """
        query = request.args.get("query", "").strip()
        page = request.args.get("page", 1, type=int)

        if not query:
            return jsonify({"error": "Please provide a 'query' parameter."}), 400

        try:
            results = tmdb_service.search_movies(query=query, page=page)
            return jsonify(results)
        except TMDBServiceError as exc:
            return jsonify({"error": str(exc)}), 502

    @app.route("/api/movie/<int:movie_id>")
    def api_movie_details(movie_id):
        """Return full details for a single movie: cast, genres, trailer, etc."""
        try:
            details = tmdb_service.get_movie_details(movie_id)
            return jsonify(details)
        except TMDBServiceError as exc:
            return jsonify({"error": str(exc)}), 502

    @app.route("/api/popular")
    def api_popular():
        """Return a list of currently popular movies (used for the homepage)."""
        page = request.args.get("page", 1, type=int)
        try:
            results = tmdb_service.get_popular_movies(page=page)
            return jsonify(results)
        except TMDBServiceError as exc:
            return jsonify({"error": str(exc)}), 502

    # ------------------------------------------------------------------
    # Error handlers
    # ------------------------------------------------------------------
    @app.errorhandler(404)
    def not_found(_error):
        return jsonify({"error": "Resource not found."}), 404

    @app.errorhandler(500)
    def server_error(_error):
        return jsonify({"error": "Internal server error."}), 500

    return app


app = create_app()

if __name__ == "__main__":
    # debug=True gives auto-reload + detailed error pages during development.
    # Turn this off (debug=False) before deploying to production.
    app.run(debug=True, host="0.0.0.0", port=8000)
