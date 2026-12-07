# job-feed-starter

A lightweight Python job feed and Flask REST API that cleans, deduplicates, and filters `data/jobs.json` (325 fictional posts) into a fresher-focused job feed.

## Features

- City normalization with alias support (e.g. `Bangalore` -> `Bengaluru`, `Gurgaon` -> `Gurugram`, `Delhi` -> `New Delhi`, `Navi Mumbai` -> `Mumbai`).
- Minimum experience extraction (`Fresher`, `Internship`, `"0-2 yrs"`, `"1-3 years"`).
- Case-insensitive deduplication by company, title, and normalized city.
- Reusable `search(jobs, city=None, role_contains=None, fresher_only=True)` sorted newest first (`posted_on` descending).
- REST API endpoints (`GET /`, `GET /jobs`).

## Tech Stack

- Python 3.12+
- Flask
- Gunicorn (production WSGI server)
- pytest

## Local Setup

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

## Running the Application

Development server:

```bash
python app.py
```

Production startup (e.g. Render):

```bash
gunicorn app:app
```

## Running Tests

```bash
pip install pytest
python -m pytest -q
```

## API Endpoints

- `GET /` — Service metadata and example usage.
- `GET /jobs` — Returns a JSON array of matching jobs sorted newest first.
  - `city` (optional): Case-insensitive city filter (supports aliases).
  - `q` (optional): Case-insensitive substring match on job title.
  - `fresher_only` (optional, default `true`): `"true"` or `"false"`. Returns `400` on invalid values.

### Example Requests

```bash
curl "http://127.0.0.1:5000/jobs"
curl "http://127.0.0.1:5000/jobs?city=Pune"
curl "http://127.0.0.1:5000/jobs?q=analyst"
curl "http://127.0.0.1:5000/jobs?city=Pune&q=analyst"
curl "http://127.0.0.1:5000/jobs?fresher_only=false"
```
