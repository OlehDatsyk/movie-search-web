/**
 * CineSearch — front-end application logic.
 *
 * Responsibilities:
 *  - Fetch popular movies on first load
 *  - Handle search form submissions (calls /api/search)
 *  - Render movie cards into the grid
 *  - Open a modal with full details (calls /api/movie/<id>)
 *  - Toggle dark / light theme (persisted in localStorage... but per the
 *    Artifacts/browser-storage rule for this environment we keep it in a
 *    plain JS variable + <body data-theme> attribute instead, which still
 *    persists for the lifetime of the page and works everywhere.)
 */

(() => {
  "use strict";

  // ---------------------------------------------------------------------
  // DOM references
  // ---------------------------------------------------------------------
  const searchForm = document.getElementById("search-form");
  const searchInput = document.getElementById("search-input");
  const resultsHeading = document.getElementById("results-heading");
  const resultsCount = document.getElementById("results-count");
  const movieGrid = document.getElementById("movie-grid");
  const loader = document.getElementById("loader");
  const errorBanner = document.getElementById("error-banner");
  const emptyState = document.getElementById("empty-state");
  const themeToggle = document.getElementById("theme-toggle");

  const modal = document.getElementById("movie-modal");
  const modalBody = document.getElementById("modal-body");

  // ---------------------------------------------------------------------
  // Helpers
  // ---------------------------------------------------------------------
  function showLoader() {
    loader.hidden = false;
    movieGrid.hidden = true;
    emptyState.hidden = true;
    errorBanner.hidden = true;
  }

  function hideLoader() {
    loader.hidden = true;
    movieGrid.hidden = false;
  }

  function showError(message) {
    errorBanner.textContent = message;
    errorBanner.hidden = false;
  }

  function clearError() {
    errorBanner.hidden = true;
    errorBanner.textContent = "";
  }

  function escapeHtml(str) {
    if (!str) return "";
    const div = document.createElement("div");
    div.textContent = str;
    return div.innerHTML;
  }

  // ---------------------------------------------------------------------
  // Rendering
  // ---------------------------------------------------------------------
  function movieCardTemplate(movie) {
    const posterMarkup = movie.poster_url
      ? `<img src="${movie.poster_url}" alt="${escapeHtml(movie.title)} poster" loading="lazy" />`
      : `<div class="no-poster"><i class="fa-solid fa-film"></i><span>No poster available</span></div>`;

    return `
      <article class="movie-card" data-id="${movie.id}" tabindex="0" role="button"
                aria-label="View details for ${escapeHtml(movie.title)}">
        <div class="poster-wrap">
          ${posterMarkup}
          <div class="card-rating"><i class="fa-solid fa-star"></i> ${movie.rating ?? "N/A"}</div>
        </div>
        <div class="card-info">
          <h3>${escapeHtml(movie.title)}</h3>
          <span class="card-year">${escapeHtml(movie.year)}</span>
        </div>
      </article>
    `;
  }

  function renderMovies(movies) {
    if (!movies.length) {
      movieGrid.innerHTML = "";
      emptyState.hidden = false;
      return;
    }
    emptyState.hidden = true;
    movieGrid.innerHTML = movies.map(movieCardTemplate).join("");
  }

  function renderCastCard(actor) {
    const photoMarkup = actor.profile_url
      ? `<img src="${actor.profile_url}" alt="${escapeHtml(actor.name)}" loading="lazy" />`
      : `<div class="cast-placeholder"><i class="fa-solid fa-user"></i></div>`;

    return `
      <div class="cast-card">
        <div class="cast-photo">${photoMarkup}</div>
        <div class="cast-name">${escapeHtml(actor.name)}</div>
        <div class="cast-character">${escapeHtml(actor.character || "")}</div>
      </div>
    `;
  }

  function renderModal(movie) {
    const backdrop = movie.backdrop_url || movie.poster_url;
    const genrePills = (movie.genres || [])
      .map((g) => `<span class="genre-pill">${escapeHtml(g)}</span>`)
      .join("");
    const castMarkup = (movie.cast || []).map(renderCastCard).join("");

    modalBody.innerHTML = `
      ${backdrop ? `<img class="modal-backdrop-image" src="${backdrop}" alt="" />` : ""}
      <div class="modal-info">
        <div class="modal-title-row">
          <div>
            <h2>${escapeHtml(movie.title)}</h2>
            ${movie.tagline ? `<p class="modal-tagline">"${escapeHtml(movie.tagline)}"</p>` : ""}
          </div>
          <div class="modal-rating"><i class="fa-solid fa-star"></i> ${movie.rating ?? "N/A"} / 10</div>
        </div>

        <div class="modal-meta">
          <span><i class="fa-regular fa-calendar"></i> ${escapeHtml(movie.year)}</span>
          ${movie.runtime ? `<span><i class="fa-regular fa-clock"></i> ${movie.runtime} min</span>` : ""}
          <span><i class="fa-regular fa-comment"></i> ${movie.vote_count ?? 0} votes</span>
        </div>

        ${genrePills ? `<div class="genre-pills">${genrePills}</div>` : ""}

        <p class="modal-overview">${escapeHtml(movie.overview) || "No overview available."}</p>

        ${
          castMarkup
            ? `<h3 class="modal-section-title">Top Cast</h3>
               <div class="cast-scroll">${castMarkup}</div>`
            : ""
        }

        <button class="trailer-btn" id="trailer-btn" ${movie.trailer_url ? "" : "disabled"}>
          <i class="fa-brands fa-youtube"></i>
          ${movie.trailer_url ? "Watch Trailer" : "Trailer unavailable"}
        </button>
      </div>
    `;

    const trailerBtn = document.getElementById("trailer-btn");
    if (trailerBtn && movie.trailer_url) {
      trailerBtn.addEventListener("click", () => {
        window.open(movie.trailer_url, "_blank", "noopener,noreferrer");
      });
    }
  }

  // ---------------------------------------------------------------------
  // Modal open / close
  // ---------------------------------------------------------------------
  function openModal() {
    modal.hidden = false;
    document.body.style.overflow = "hidden";
  }

  function closeModal() {
    modal.hidden = true;
    document.body.style.overflow = "";
    modalBody.innerHTML = "";
  }

  document.querySelectorAll("[data-close-modal]").forEach((el) => {
    el.addEventListener("click", closeModal);
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !modal.hidden) closeModal();
  });

  async function openMovieDetails(movieId) {
    openModal();
    modalBody.innerHTML = `
      <div class="loader-wrap" style="padding: 60px 0;">
        <div class="film-loader"><i class="fa-solid fa-film"></i></div>
        <p>Loading details&hellip;</p>
      </div>
    `;
    try {
      const res = await fetch(`/api/movie/${movieId}`);
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Could not load movie details.");
      renderModal(data);
    } catch (err) {
      modalBody.innerHTML = `<div class="error-banner" style="margin:24px;">${escapeHtml(err.message)}</div>`;
    }
  }

  // Event delegation: clicking a card (or pressing Enter on it) opens the modal
  movieGrid.addEventListener("click", (e) => {
    const card = e.target.closest(".movie-card");
    if (card) openMovieDetails(card.dataset.id);
  });

  movieGrid.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") {
      const card = e.target.closest(".movie-card");
      if (card) {
        e.preventDefault();
        openMovieDetails(card.dataset.id);
      }
    }
  });

  // ---------------------------------------------------------------------
  // Data fetching
  // ---------------------------------------------------------------------
  async function loadPopular() {
    showLoader();
    clearError();
    resultsHeading.textContent = "Popular Right Now";
    try {
      const res = await fetch("/api/popular");
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Could not load popular movies.");
      resultsCount.textContent = `${data.total_results} titles`;
      renderMovies(data.results);
    } catch (err) {
      showError(err.message);
      renderMovies([]);
    } finally {
      hideLoader();
    }
  }

  async function searchMovies(query) {
    showLoader();
    clearError();
    resultsHeading.textContent = `Results for "${query}"`;
    try {
      const res = await fetch(`/api/search?query=${encodeURIComponent(query)}`);
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Search failed.");
      resultsCount.textContent = `${data.total_results} result${data.total_results === 1 ? "" : "s"}`;
      renderMovies(data.results);
    } catch (err) {
      showError(err.message);
      renderMovies([]);
    } finally {
      hideLoader();
    }
  }

  searchForm.addEventListener("submit", (e) => {
    e.preventDefault();
    const query = searchInput.value.trim();
    if (!query) {
      loadPopular();
      return;
    }
    searchMovies(query);
  });

  // ---------------------------------------------------------------------
  // Theme toggle (dark default, light on request)
  // ---------------------------------------------------------------------
  function applyTheme(theme) {
    document.body.setAttribute("data-theme", theme);
    const icon = themeToggle.querySelector("i");
    icon.className = theme === "dark" ? "fa-solid fa-sun" : "fa-solid fa-moon";
  }

  let currentTheme = "dark";
  themeToggle.addEventListener("click", () => {
    currentTheme = currentTheme === "dark" ? "light" : "dark";
    applyTheme(currentTheme);
  });

  // ---------------------------------------------------------------------
  // Init
  // ---------------------------------------------------------------------
  applyTheme(currentTheme);
  loadPopular();
})();
