# Hello, World — Flask App

A modern Flask web application with three pages: a Home page with a live quotes API, an interactive Text Playground, and an About page with animated skill bars and a personal timeline.

---

## Project Structure

```
flask_app/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
└── templates/
    ├── base.html           # Shared layout and navigation
    ├── home.html           # Home page
    ├── playground.html     # Text Playground page
    └── about.html          # About page
```

---

## Setup & Installation

### 1. Navigate to the project folder, firstlines

```bash
cd flask_app
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

**Mac / Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

You'll see `(venv)` appear in your terminal prompt — this confirms the environment is active.

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the app

```bash
python app.py
```

Then open your browser and go to:

```
http://127.0.0.1:5000
```

---

## Pages

| Route | Page | Description |
|-------|------|-------------|
| `/` | Home | Time-aware greeting, live developer quotes fetched from a JSON API |
| `/playground` | Text Playground | 7 interactive text modes: Reverse, Shout, Whisper, Count, Leet, Compliment, Random Fact |
| `/about` | About | Bio, animated skill bars, personal timeline, and fun stats |
| `/api/quote` | Quote API | JSON endpoint returning a random developer quote |

---

## Deactivating the Virtual Environment

When you're done working, deactivate the venv:

```bash
deactivate
```

---

## Git Setup (Optional)

If you're using Git, make sure to ignore the virtual environment folder:

```bash
echo "venv/" >> .gitignore
```

---

## Requirements

- Python 3.8+
- Flask 3.0+

---

> Built with Flask and a lot of ☕
