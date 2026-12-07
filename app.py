"""Minimal Flask REST API for the fresher job feed."""
from pathlib import Path
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"

app = Flask(__name__)


def _parse_bool(value, default=True):
    if value is None or not value.strip():
        return default
    normalized = value.strip().lower()
    if normalized == "true":
        return True
    if normalized == "false":
        return False
    raise ValueError("Invalid 'fresher_only' value; expected 'true' or 'false'.")


@app.get("/")
def index():
    return jsonify({
        "service": "job-feed-api",
        "endpoints": {
            "GET /jobs": "List jobs with optional query params: city, q, fresher_only"
        },
        "example": "/jobs?city=Pune&q=analyst",
    })


@app.get("/jobs")
def get_jobs():
    try:
        fresher_only = _parse_bool(request.args.get("fresher_only"), default=True)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    city = request.args.get("city")
    role_contains = request.args.get("q")
    jobs = load(DATA_PATH)
    results = search(jobs, city=city, role_contains=role_contains, fresher_only=fresher_only)
    return jsonify(results)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
