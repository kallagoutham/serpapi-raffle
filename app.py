#!/usr/bin/env python3
import os
from flask import Flask, request, jsonify
from serpapi import Client

app = Flask(__name__)
API_KEY = os.environ.get("SERPAPI_API_KEY")


@app.route("/search", methods=["GET"])  # GET /search?q=python
def search():
    q = request.args.get("q")
    if not q:
        return jsonify({"error": "missing 'q' parameter"}), 400
    if not API_KEY:
        return jsonify({"error": "SERPAPI_API_KEY not set in environment"}), 500

    params = {
        "q": q,
        "engine": request.args.get("engine", "google"),
        "api_key": API_KEY,
    }

    # Optional passthrough params (e.g., location, num)
    extra = {}
    for key in ("location", "num", "hl", "gl"):
        v = request.args.get(key)
        if v:
            extra[key] = v
    params.update(extra)

    try:
        client = Client(api_key=API_KEY)
        results = client.search(params=params)
        # SerpResults provides `as_dict()`; if raw text, return it as-is
        if hasattr(results, "as_dict"):
            return jsonify(results.as_dict())
        else:
            return jsonify({"result": results})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "1") == "1"
    app.run(host=host, port=port, debug=debug)
