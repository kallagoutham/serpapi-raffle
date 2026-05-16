# Idea: Conference Companion

Short summary
---------------

Conference Companion is a lightweight SerpApi-powered utility that helps conference attendees and speakers quickly find talks, slides, speaker bios, demos, and related resources across the web. It offers a simple Streamlit UI for running searches and a minimal Flask API for programmatic access.

Core features
-------------

- Search by topic, speaker name, or talk title and display top organic results.
- Quick links to slides, demos, and official pages when available.
- Raw SerpApi JSON output for reproducibility and validation.
- Easy-to-deploy: Streamlit for instant demos, Dockerfile for container hosting.

Why it's useful
--------------

At conferences, attendees want to find talks, slides, and demos fast. This tool centralizes that discovery step by leveraging SerpApi to search the live web and surface high-quality links and metadata.

How this repo implements the idea
----------------------------------

- `streamlit_app.py`: interactive demo UI for searches.
- `app.py`: Flask endpoint (`/search`) for programmatic querying.
- `Dockerfile`: containerizes the Streamlit app for deployment.

Authorship
----------

Idea and demo implemented by: Goutham Kalla (GitHub: `gouthamkalla`).
