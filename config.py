"""
Application configuration.

All secrets and environment-specific values (like API keys) are loaded
from a `.env` file using python-dotenv. This keeps secrets out of source
control and makes it easy to change settings without touching code.
"""

import os
from dotenv import load_dotenv

# Load variables from the .env file into the process environment.
# This MUST run before Config reads os.environ, so it's placed here
# at import time.
load_dotenv()


class Config:
    """Central place for all configuration values used by the app."""

    # Secret key used by Flask for session signing, CSRF protection, etc.
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")

    # The Movie Database (TMDb) API key — REQUIRED.
    # Get a free key at: https://www.themoviedb.org/settings/api
    TMDB_API_KEY = os.environ.get("TMDB_API_KEY", "")

    # Base URLs for TMDb (kept here so they can be swapped in tests)
    TMDB_BASE_URL = "https://api.themoviedb.org/3"
    TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p"

    # Flask debug flag (True for local development only)
    DEBUG = os.environ.get("FLASK_DEBUG", "True") == "True"
