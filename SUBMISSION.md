# SerpApi PyCon Raffle — Submission Text

Title: SerpApi Quick Demo — Streamlit + Flask wrapper

Short description (one paragraph):
This project is a compact demo that uses the SerpApi Python SDK to run web search queries and display results. It includes a minimal Flask API (`/search`) and a Streamlit UI (`streamlit_app.py`) that makes it easy to run searches, capture screenshots, and host a live demo. The Streamlit app displays top organic results and the raw SerpApi JSON response so reviewers can verify usage.

What it uses (one line):
- SerpApi Python SDK (`serpapi`) for GoogleSearch; Streamlit for the demo UI; Flask for a minimal API wrapper; optional Dockerfile for deployment.

Setup & run (copy-paste into terminal):

```bash
cd /path/to/serapi-raffle
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export SERPAPI_API_KEY="your_serpapi_api_key"
# Run Streamlit demo (recommended for screenshots)
streamlit run streamlit_app.py
# Or run Flask API
python app.py
```

Suggested screenshots to attach to the raffle form (place under `screenshots/`):
- `screenshot-1.png`: Streamlit app front page with query input visible.
- `screenshot-2.png`: Results displayed (organic results and/or raw JSON expander open).

Short blurb to paste into the raffle form (2-3 sentences):
I built a small SerpApi-powered demo that runs live searches using the SerpApi Python SDK and displays results in a Streamlit UI. The repo includes setup instructions, a Flask search endpoint, and a Dockerfile for easy hosting — demo link or screenshots provided.

Repo link: (paste your public GitHub/GitLab repo URL here)

Notes:
- Do not publish your `SERPAPI_API_KEY` — use environment variables or the project `Settings` in your host.
- To earn bonus raffle entries, deploy the Streamlit app (Streamlit Cloud, Render, or any host) and paste the public demo URL into the form.

Contact: (your name / email or conference handle)

My idea / authorship
--------------------

Idea title: Conference Companion — SerpApi-powered search for conference content

Authorship: This idea and implementation were created by Goutham Kalla (GitHub: `gouthamkalla`).

Short pitch (2-3 sentences):
Conference Companion helps attendees quickly find talks, speakers, slides, demos, and related resources across the web using SerpApi. It provides a simple Streamlit UI for entering queries (topic, speaker, or talk title) and returns curated search results and raw SerpApi responses for verification.

Why this is my idea: I designed the user flow and demo specifically to help conference attendees discover relevant resources fast and to provide an easy-to-deploy demo that uses SerpApi meaningfully for the raffle.

How to demonstrate authorship for the raffle:
- Include this `SUBMISSION.md` in your repo (it includes my name and the idea title).
- Add a screenshot showing the Streamlit app sidebar with the author name displayed (use `AUTHOR_NAME` env var — see below).
- Optionally add a short note in the repo description or `README.md` that explicitly attributes the idea to you.

Set `AUTHOR_NAME` for the demo (optional):

```bash
export AUTHOR_NAME="Goutham Kalla"
```

