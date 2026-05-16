# SerpApi Quick Flask API (Raffle Entry)

Small Flask API that forwards search queries to SerpApi using the SerpApi Python SDK.

Files added:

- `app.py` — minimal Flask app with a `/search` endpoint
- `requirements.txt` — pip dependencies (`flask`, `serpapi`)
- `.env.example` — example environment file

Quick setup (macOS / zsh):

1. Create a virtual environment and install dependencies

```bash
cd /Users/gouthamkalla/Desktop/workspace/serapi-raffle
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Set your SerpApi API key (do NOT share this key publicly). You can copy `.env.example` to `.env` or export directly:

```bash
export SERPAPI_API_KEY="your_real_serpapi_api_key"
# or: cp .env.example .env && edit .env
```

3. Run the server

```bash
python app.py
```

4. Example requests

Simple search:

```bash
curl 'http://127.0.0.1:5000/search?q=python+flask'
```

With optional params (e.g., `location` or `num` results):

```bash
curl "http://127.0.0.1:5000/search?q=best+restaurants+in+seattle&location=Seattle,WA&num=5"
```

Streamlit demo
---------------

You can run the included Streamlit demo locally (recommended for screenshots / hosted demo):

```bash
# activate your venv if you created one above
streamlit run streamlit_app.py
```

Docker (build & run)
--------------------

Build and run with Docker (useful for deploying to cloud hosts):

```bash
docker build -t serapi-raffle:latest .
docker run -p 8501:8501 -e SERPAPI_API_KEY="$SERPAPI_API_KEY" serapi-raffle:latest
```

Hosting / bonus entry guidance
------------------------------

- To earn bonus raffle entries, provide a hosted demo URL (Streamlit Cloud, Render, Heroku, etc.) or a public demo link.
- Streamlit Cloud: push this repo to GitHub and connect to Streamlit Cloud (set the `SERPAPI_API_KEY` in the app settings).
- Render / Docker host: deploy the Docker image and set `SERPAPI_API_KEY` as an environment variable.

Screenshots and submission checklist
----------------------------------

- Include the repo link in your raffle submission form.
- Add at least two screenshots in a `screenshots/` folder:
	- `screenshot-1.png`: the Streamlit UI with the query input visible.
	- `screenshot-2.png`: results visible (or raw JSON expander open).
- Short description: add `SUBMISSION.md` or include in your repo description a 1-2 paragraph explanation of what the app does and how it uses SerpApi.

Example screenshot capture commands (macOS):

```bash
# take a full-screen screenshot
screencapture -x screenshots/screenshot-1.png
# take a window selection
screencapture -i screenshots/screenshot-2.png
```

Next steps I can do for you
---------------------------

- Push the repo to GitHub and prepare a compact `SUBMISSION.md` ready to paste into the raffle form.
- Add a simple GitHub Actions workflow to auto-deploy to a host or to build the Docker image.
- Create a small `screenshots/` placeholder and example `SUBMISSION.md` file for you.


Notes and raffle guidance:

- This prototype uses the SerpApi Python SDK (`serpapi`) and the `GoogleSearch` engine.
- Keep your `SERPAPI_API_KEY` private (do not commit it to git).
- For the PyCon raffle, include this repo link, the code, setup instructions, and screenshots or a hosted demo URL if you deploy it.

Possible next steps (I can do these if you want):

- Add a tiny frontend (Streamlit or Gradio) for a hosted demo.
- Add Dockerfile for easy deployment.
- Add example unit tests or CI configuration.
