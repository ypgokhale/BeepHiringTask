from flask import Flask, request, jsonify, send_from_directory
from pathlib import Path

from jobfeed.feed import search, load  # rename load_jobs if yours differs

BASE = Path(__file__).parent
JOBS = load()  # loaded once at startup

app = Flask(__name__, static_folder=None)


@app.get("/")
def index():
    return send_from_directory(BASE / "static", "index.html")


@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").lower() != "false"
    return jsonify(search(
        JOBS,
        city=request.args.get("city") or None,
        role_contains=request.args.get("q") or None,
        fresher_only=fresher_only,
    ))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)