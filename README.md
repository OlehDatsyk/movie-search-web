# 🎬 CineSearch - Movie Search Web Application

> **Live demo:** [movie-search-web-3k0i.onrender.com](https://movie-search-web-3k0i.onrender.com) · **Repository:** [OlehDatsyk/movie-search-web](https://github.com/OlehDatsyk/movie-search-web)
>
> Hosted on Render's free plan, so the first visit after a quiet spell can take up to a minute while the service wakes up.

CineSearch is a full-stack movie search web app built with **Python (Flask)** on
the backend and **HTML / CSS / vanilla JavaScript** on the frontend. It lets you
search thousands of movies and view posters, ratings, genres, cast, and trailer
links, with a responsive layout and a dark/light theme toggle.

This README assumes **you have never set up a Python project before** and have
only just installed **Visual Studio Code**. Follow every step in order and you
will have the app running locally. Nothing is assumed beyond a working computer
and an internet connection.

---

## Table of Contents

1. [What this project does](#1-what-this-project-does)
2. [Project folder structure](#2-project-folder-structure)
3. [Step 1 - Install Python](#step-1--install-python)
4. [Step 2 - Install Git (optional but recommended)](#step-2--install-git-optional-but-recommended)
5. [Step 3 - Get the project into VS Code](#step-3--get-the-project-into-vs-code)
6. [Step 4 - Open the project folder in VS Code](#step-4--open-the-project-folder-in-vs-code)
7. [Step 5 - Create a virtual environment](#step-5--create-a-virtual-environment)
8. [Step 6 - Activate the virtual environment](#step-6--activate-the-virtual-environment)
9. [Step 7 - Install project dependencies](#step-7--install-project-dependencies)
10. [Step 8 - Get a free TMDb API key](#step-8--get-a-free-tmdb-api-key)
11. [Step 9 - Create your `.env` configuration file](#step-9--create-your-env-configuration-file)
12. [Step 10 - Run the application](#step-10--run-the-application)
13. [Step 11 - Use the app](#step-11--use-the-app)
14. [Common errors and how to fix them](#common-errors-and-how-to-fix-them)
15. [Useful VS Code terminal commands (cheat sheet)](#useful-vs-code-terminal-commands-cheat-sheet)
16. [How the app works (architecture overview)](#how-the-app-works-architecture-overview)
17. [Next steps / ideas to extend the app](#next-steps--ideas-to-extend-the-app)

---

## 1. What this project does

- Search for any movie by title.
- See a grid of movie cards with poster art, release year, and rating.
- Click any card to open a details panel with the overview, genres, top-billed
  actors, and a **Watch Trailer** button that opens the trailer on YouTube.
- Toggle between **dark mode** (default) and **light mode**.
- Fully responsive - works on desktop, tablet, and mobile screen sizes.
- Shows a loading animation while data is being fetched.

Movie data (posters, ratings, cast, trailers) comes from **The Movie Database
(TMDb)**, a free, community-built movie database with a public API. You will
need a free TMDb account and API key - instructions are below in
[Step 8](#step-8--get-a-free-tmdb-api-key).

---

## 2. Project folder structure

Once everything is installed, your folder will look like this:

```
movie-search-app/
├── app.py # Main Flask application (routes / API endpoints)
├── config.py # Loads settings & the API key from .env
├── requirements.txt # List of Python packages this project needs
├── .env # YOUR secret API key goes here (you will create this)
├── .env.example # Template showing what .env should contain
├── .gitignore # Tells Git which files NOT to track (e.g. .env)
├── README.md # This file
├── services/
│   ├── __init__.py
│   └── tmdb_service.py # All communication with the TMDb API happens here
├── templates/
│   └── index.html # The single HTML page of the app
└── static/
    ├── css/
    │   └── style.css # All styling (dark mode, layout, animations)
    ├── js/
    │   └── script.js # Search logic, rendering, modal, theme toggle
    └── images/ # (empty folder, reserved for any local assets)
```

> 💡 **Why is the code split into files like this?** Separating configuration
> (`config.py`), external API logic (`services/tmdb_service.py`), and routes
> (`app.py`) is a standard professional Flask pattern. It keeps each file
> focused on one job and makes the project easier to maintain and test.

---

## Step 1 - Install Python

Flask is a Python framework, so you need Python installed on your computer
first.

1. Go to **https://www.python.org/downloads/** in your web browser.
2. Click the big **"Download Python 3.x.x"** button (any version 3.10 or
   newer works fine).
3. Run the installer you downloaded.
   - **Windows:** On the very first installer screen, **check the box that
     says "Add Python to PATH"** at the bottom before clicking "Install Now".
     This step is critical - if you skip it, your terminal won't recognize
     the `python` command later.
   - **macOS:** Run the downloaded `.pkg` file and click through the
     installer (Continue -> Continue -> Install).
4. Verify the installation. Open a terminal:
   - In VS Code, open the terminal with **View -> Terminal** (or the shortcut
     `` Ctrl+` `` on Windows/Linux, `` Cmd+` `` on macOS).
   - Type the following and press Enter:
     ```
     python --version
     ```
     On macOS/Linux you may need `python3 --version` instead.
   - You should see output like:
     ```
     Python 3.12.3
     ```
   If you see a version number, Python is installed correctly. If you see
   `'python' is not recognized...`, see the
   [Common errors](#common-errors-and-how-to-fix-them) section below.

---

## Step 2 - Install Git (optional but recommended)

Git is only needed if you plan to download this project from a Git repository
(e.g. GitHub) or want to track your own changes with version control. If you
already have the project folder on your computer (for example, someone sent
you a ZIP file), you can **skip this step**.

1. Go to **https://git-scm.com/downloads**.
2. Download and run the installer for your operating system.
3. Accept all the default options during installation.
4. Verify it worked by typing this in the VS Code terminal:
   ```
   git --version
   ```
   Expected output looks like:
   ```
   git version 2.45.1
   ```

---

## Step 3 - Get the project into VS Code

You have two options:

**Option A - You already have the project folder** (e.g. extracted from a ZIP
file). Just remember where you saved it (e.g. `Desktop/movie-search-app`).

**Option B - Cloning from a Git repository**, if this project is hosted on
GitHub or similar:
```
git clone <the-repository-url>
cd movie-search-app
```

---

## Step 4 - Open the project folder in VS Code

1. Open **Visual Studio Code**.
2. Click **File -> Open Folder...** (macOS: **File -> Open...**).
3. Browse to and select the `movie-search-app` folder (the one containing
   `app.py`).
4. Click **Select Folder** (or **Open** on macOS).
5. You should now see the file tree from
   [section 2](#2-project-folder-structure) in the Explorer panel on the
   left.
6. Open the integrated terminal: menu **Terminal -> New Terminal**, or the
   shortcut `` Ctrl+` `` (Windows/Linux) / `` Cmd+` `` (macOS). All the
   remaining commands in this guide are typed into that terminal panel,
   which opens already pointed at your project folder.

> 💡 **Tip:** VS Code will likely prompt you to install the official
> **Python extension** (by Microsoft) the first time it detects a `.py`
> file. Click **Install** - it adds syntax highlighting, IntelliSense, and
> lets VS Code auto-detect your virtual environment.

---

## Step 5 - Create a virtual environment

A **virtual environment** ("venv") is an isolated, self-contained copy of
Python just for this project, so the packages you install don't clash with
other Python projects on your computer. This is standard practice for every
Python project.

In the VS Code terminal, make sure you're inside the `movie-search-app`
folder, then run:

**Windows:**
```
python -m venv venv
```

**macOS / Linux:**
```
python3 -m venv venv
```

This creates a new folder called `venv/` inside your project (it's already
excluded from Git via `.gitignore`). Nothing will print if it succeeds - you
will just see a new `venv` folder appear in the VS Code Explorer panel.

---

## Step 6 - Activate the virtual environment

You must **activate** the virtual environment every time you open a new
terminal to work on this project. When it's active, your terminal prompt
will show `(venv)` at the start of the line.

**Windows (Command Prompt):**
```
venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```
venv\Scripts\Activate.ps1
```
> If PowerShell blocks the script with an error about "execution policies",
> see [Common errors](#common-errors-and-how-to-fix-them) below.

**macOS / Linux:**
```
source venv/bin/activate
```

After activating, your terminal prompt should look similar to this:

```
(venv) C:\Users\YourName\Desktop\movie-search-app>
```
or on macOS/Linux:
```
(venv) yourname@yourmac movie-search-app %
```

> ✅ If you see `(venv)` at the start of the prompt, it worked. Keep this
> terminal open and use it for all remaining steps.

---

## Step 7 - Install project dependencies

With your virtual environment **active**, install all the required Python
packages listed in `requirements.txt` (Flask, requests, python-dotenv) with
one command:

```
pip install -r requirements.txt
```

Expected terminal output looks similar to this:

```
Collecting Flask==3.0.3
  Downloading flask-3.0.3-py3-none-any.whl (101 kB)
Collecting requests==2.32.3
  Downloading requests-2.32.3-py3-none-any.whl (64 kB)
Collecting python-dotenv==1.0.1
  Downloading python_dotenv-1.0.1-py3-none-any.whl (19 kB)
...
Successfully installed Flask-3.0.3 Jinja2-3.1.4 MarkupSafe-2.1.5 blinker-1.8.2
click-8.1.7 itsdangerous-2.2.0 python-dotenv-1.0.1 requests-2.32.3 ...
```

If the last line says `Successfully installed ...`, you're done with this
step.

---

## Step 8 - Get a free TMDb API key

This app fetches all movie data (posters, ratings, cast, trailers) from
**The Movie Database (TMDb)**, a free service. You need your own personal API
key - it takes about 5 minutes to get one.

1. Go to **https://www.themoviedb.org/** and click **Join TMDb** (top right)
   to create a free account. Verify your email if asked.
2. Once logged in, click your profile icon (top right) -> **Settings**.
3. In the left sidebar of Settings, click **API**.
4. Click **Create** (or **Request an API Key**) under "Request an API Key".
5. Choose **Developer** (the free option for individual/non-commercial use).
6. Fill out the short form:
   - **Application Name:** e.g. "CineSearch Learning Project"
   - **Application URL:** you can enter `http://localhost:8000`
   - **Application Summary:** e.g. "A personal project to search for movies
     while learning Flask."
   - Accept the terms of use.
7. Submit the form. TMDb will generate your keys instantly on the same page.
8. Copy the value labeled **"API Key (v3 auth)"** - it's a string of letters
   and numbers, e.g. `a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6`. This is what you'll
   put in your `.env` file in the next step.

> 🔒 Treat this key like a password. Never commit it to a public GitHub
> repository - the `.gitignore` file in this project already prevents your
> `.env` file from being tracked by Git.

---

## Step 9 - Create your `.env` configuration file

The project reads secret configuration (like your API key) from a file
named `.env` in the project's root folder. This file is **not** included by
default (it's excluded from version control for security), but a template
called `.env.example` is provided.

1. In the VS Code Explorer, right-click on `.env.example` -> **Copy**, then
   right-click the folder -> **Paste**, and rename the copy to `.env`.

   Or, do it from the terminal instead:

   **Windows (Command Prompt):**
   ```
   copy .env.example .env
   ```
   **macOS / Linux:**
   ```
   cp .env.example .env
   ```

2. Open the new `.env` file in VS Code (click it in the Explorer panel).
3. Replace the placeholder with your real TMDb API key from Step 8:

   ```
   TMDB_API_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6
   SECRET_KEY=change-this-to-a-random-string
   FLASK_DEBUG=True
   ```

4. Save the file (`Ctrl+S` / `Cmd+S`).

> ⚠️ Make sure there are **no quotes and no spaces** around the value, e.g.
> `TMDB_API_KEY=abc123` ✅ - **not** `TMDB_API_KEY = "abc123"` ❌.

---

## Step 10 - Run the application

With your virtual environment still active (prompt shows `(venv)`) and your
`.env` file saved, start the Flask development server:

```
python app.py
```

(On macOS/Linux, use `python3 app.py` if `python` isn't recognized.)

Expected terminal output:

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:8000
 * Running on http://192.168.x.x:8000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: 123-456-789
```

The important line is:
```
 * Running on http://127.0.0.1:8000
```

This tells you the app is live locally on port `8000`.

---

## Step 11 - Use the app

1. Hold **Ctrl** (or **Cmd** on macOS) and click the
   `http://127.0.0.1:8000` link in the VS Code terminal - or open your
   browser manually and go to:
   ```
   http://127.0.0.1:8000
   ```
2. You should see the CineSearch homepage with a grid of currently popular
   movies.
3. Type a movie title into the search bar (e.g. "Inception") and press
   **Enter** or click **Search**.
4. Click any movie card to see full details, cast, and a trailer button.
5. Click the sun/moon icon in the header to toggle dark/light mode.

To stop the server at any time, click into the terminal and press
**Ctrl + C**.

Every time you come back to work on this project later, you only need to
repeat **Step 6 (activate the virtual environment)** and **Step 10 (run
`python app.py`)** - Steps 1, 2, 5, 7, 8, and 9 are one-time setup.

---

## Common errors and how to fix them

### ❌ `'python' is not recognized as an internal or external command`
Python isn't installed, or wasn't added to your system PATH.
- Reinstall Python from https://www.python.org/downloads/ and make sure to
  check **"Add Python to PATH"** during installation.
- Restart VS Code completely after installing (close and reopen it) so it
  picks up the updated PATH.
- Try `py --version` on Windows as an alternative command.

### ❌ `venv\Scripts\Activate.ps1 cannot be loaded because running scripts is disabled on this system`
This happens in Windows PowerShell due to its default security policy.
- Run this command once in PowerShell (as your normal user, not admin):
  ```
  Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
  ```
  Type `Y` and press Enter when prompted, then try activating again.
- Alternatively, switch your VS Code terminal to Command Prompt: click the
  dropdown arrow next to the `+` icon in the terminal panel -> **Command
  Prompt** - then use `venv\Scripts\activate.bat` instead.

### ❌ `ModuleNotFoundError: No module named 'flask'`
This means either:
- Your virtual environment isn't activated (you won't see `(venv)` in the
  prompt) - go back to [Step 6](#step-6--activate-the-virtual-environment).
- Or you haven't installed dependencies yet - run
  `pip install -r requirements.txt` again ([Step 7](#step-7--install-project-dependencies)).

### ❌ `{"error": "TMDB_API_KEY is missing. Add it to your .env file..."}` in the browser
- You haven't created a `.env` file yet, or it's missing the key. Revisit
  [Step 9](#step-9--create-your-env-configuration-file).
- Make sure the file is literally named `.env` (not `.env.txt` - Windows
  sometimes hides file extensions; in File Explorer enable **View -> File
  name extensions** to check).
- Restart the server (`Ctrl+C`, then `python app.py` again) after editing
  `.env` - Flask does not reload environment variables automatically.

### ❌ `TMDb rejected the API key (401 Unauthorized)`
- Double-check you copied the **API Key (v3 auth)**, not the "API Read
  Access Token" (a much longer string starting with `eyJ...`) from the TMDb
  settings page.
- Make sure there are no extra spaces or quote marks around the key in
  `.env`.

### ❌ `Address already in use` / `port 8000 is in use`
Another program (or a previous run of this app) is already using port 8000.
- Close any other terminal windows running `python app.py`.
- Or run the app on a different port by editing the last line of `app.py`,
  changing `port=8000` to e.g. `port=5001`, then visit
  `http://127.0.0.1:5001` instead.
- On macOS, port 8000 is sometimes used by AirPlay Receiver - you can
  disable it in **System Settings -> General -> AirDrop & Handoff**, or just
  use a different port as above.

### ❌ Page loads but no posters / images appear
- Check your internet connection - poster images are loaded directly from
  TMDb's image servers (`image.tmdb.org`), not stored locally.
- Some very new or obscure titles genuinely have no poster in TMDb's
  database - the app will show a placeholder icon in that case, which is
  expected behavior.

### ❌ Changes to code don't appear in the browser
- Make sure the terminal still shows the server running. If you edited
  `.env`, you must stop (`Ctrl+C`) and restart (`python app.py`) - only
  code in `.py`, `.html`, `.css`, `.js` files auto-reloads because
  `debug=True` is enabled.
- Try a hard refresh in the browser: `Ctrl+Shift+R` (Windows/Linux) or
  `Cmd+Shift+R` (macOS), to bypass the browser's cache.

---

## Useful VS Code terminal commands (cheat sheet)

| Task | Windows | macOS / Linux |
|---|---|---|
| Check Python version | `python --version` | `python3 --version` |
| Create virtual environment | `python -m venv venv` | `python3 -m venv venv` |
| Activate virtual environment | `venv\Scripts\activate.bat` | `source venv/bin/activate` |
| Deactivate virtual environment | `deactivate` | `deactivate` |
| Install dependencies | `pip install -r requirements.txt` | `pip install -r requirements.txt` |
| Run the app | `python app.py` | `python3 app.py` |
| Stop the app | `Ctrl + C` | `Ctrl + C` |
| See installed packages | `pip list` | `pip list` |

---

## How the app works (architecture overview)

```
Browser (templates/index.html, static/js/script.js, static/css/style.css)
        │
        │  fetch("/api/search?query=...")
        ▼
Flask routes (app.py)
        │
        │  calls
        ▼
TMDBService (services/tmdb_service.py)
        │
        │  HTTPS request with your API key
        ▼
The Movie Database API (external, themoviedb.org)
```

- **`app.py`** defines the web routes: the homepage (`/`) and three JSON API
  endpoints (`/api/search`, `/api/movie/<id>`, `/api/popular`) that the
  JavaScript in the browser calls.
- **`config.py`** loads your `.env` file so secrets never live in the source
  code itself.
- **`services/tmdb_service.py`** is the only file that talks to TMDb. It
  converts TMDb's raw JSON into a clean, simplified shape for the frontend,
  and turns network/API errors into friendly messages.
- **`templates/index.html`** is the single page shell (search bar, movie
  grid, modal).
- **`static/js/script.js`** handles all the interactivity: submitting
  searches, rendering movie cards, opening the details modal, and toggling
  the theme - using the browser's built-in `fetch()` to talk to the Flask
  API endpoints.
- **`static/css/style.css`** contains all visual styling, the dark/light
  theme variables, the responsive grid layout, and the loading animation.

---

## Next steps / ideas to extend the app

- Add pagination controls so you can browse beyond the first page of search
  results (the API already returns `total_pages`).
- Add a "favorites" list using browser `localStorage` (in a real browser
  environment - not inside Claude.ai Artifacts, where storage APIs differ).
- Filter search results by genre or release year.
- Deploy the app publicly using a service like Render, Railway, or PythonAnywhere.

---

**Enjoy exploring movies with CineSearch! 🍿**
