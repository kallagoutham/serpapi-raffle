#!/usr/bin/env python3
import os
import streamlit as st
from serpapi import Client
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.environ.get("SERPAPI_API_KEY")
AUTHOR_NAME = os.environ.get("AUTHOR_NAME", "Your Name")


st.set_page_config(page_title="Conference Companion — SerpApi Demo", layout="wide")
st.title("Conference Companion — SerpApi Demo")
st.caption("A small demo to help conference attendees find talks, slides, speakers, and demos using SerpApi.")
st.write(
    "Use the search box or quick templates below to look up talks, speakers, slides (PDFs), and demos. "
    "Set the `AUTHOR_NAME` env var to show authorship in the sidebar for screenshots."
)

with st.sidebar:
    st.header("Setup")
    st.write("Set `SERPAPI_API_KEY` in environment or via a `.env` file.")
    st.markdown("- Example: `export SERPAPI_API_KEY=\"your_key\"`\n- Or copy `.env.example` and edit it.`")
    st.markdown("---")
    st.header("Author")
    st.write(f"Demo author: **{AUTHOR_NAME}**")
    st.markdown("---")
    st.header("Raffle tips")
    st.write("Include a repo link, setup steps, and screenshots or a hosted demo URL to earn bonus raffle entries.")

query = st.text_input("Search query", value="Python web frameworks")
cols = st.columns([3,1])
with cols[1]:
    num = st.number_input("Num results", min_value=1, max_value=50, value=5)
    location = st.text_input("Location (optional)")
    engine = st.selectbox("Engine", ["google"], index=0)
    search_type = st.selectbox(
        "Search type",
        ["Any", "Talks", "Slides (PDF)", "Speakers", "Demos"],
        index=0,
    )

# Quick templates
t1, t2, t3, t4 = st.columns(4)
with t1:
    if st.button("Recent talks on 'python'"):
        query = "python conference talks"
with t2:
    if st.button("Slides for 'streamlit'"):
        query = "streamlit slides filetype:pdf"
with t3:
    if st.button("Speaker bio 'Guido'"):
        query = "Guido van Rossum speaker bio"
with t4:
    if st.button("Demos for 'serpapi'"):
        query = "SerpApi demo site"

only_slides = st.checkbox("Only show slides (PDF)")

if st.button("Search"):
    if not API_KEY:
        st.error("SERPAPI_API_KEY not set. See the sidebar setup instructions.")
    elif not query:
        st.error("Please enter a query.")
    else:
        # Apply search type transformations
        q = query
        if search_type == "Slides (PDF)" and "filetype:pdf" not in q:
            q = f"{q} filetype:pdf slides"
        elif search_type == "Talks":
            if "talk" not in q.lower():
                q = f"{q} conference talk"
        elif search_type == "Speakers":
            q = f"{q} speaker bio"
        elif search_type == "Demos":
            q = f"{q} demo site"

        params = {"q": q, "api_key": API_KEY, "engine": engine, "num": num}
        if location:
            params["location"] = location

        try:
            client = Client(api_key=API_KEY)
            results = client.search(params=params)

            # Normalize to dict if it's a SerpResults
            if hasattr(results, "as_dict"):
                results = results.as_dict()

            # Show summary of organic results when available
            organic = results.get("organic_results") or results.get("organic", [])
            if organic:
                st.subheader("Top organic results")

                filtered = organic
                if only_slides:
                    def is_slide(r):
                        link = (r.get("link") or "").lower()
                        snippet = (r.get("snippet") or "").lower()
                        title = (r.get("title") or "").lower()
                        return ".pdf" in link or "slides" in snippet or "slides" in title

                    filtered = [r for r in organic if is_slide(r)]

                if not filtered:
                    st.info("No results matched the filter; showing raw organic results instead.")
                    filtered = organic

                for r in filtered[:num]:
                    title = r.get("title") or r.get("position")
                    link = r.get("link") or r.get("source") or ""
                    snippet = r.get("snippet") or ""
                    if link:
                        st.markdown(f"- [{title}]({link})  \n{snippet}")
                    else:
                        st.markdown(f"- {title}  \n{snippet}")
                st.markdown("---")
            else:
                st.info("No structured organic results returned; showing raw JSON below.")

            with st.expander("Raw SerpApi response (JSON)", expanded=False):
                st.json(results)

        except Exception as e:
            st.error(f"Search error: {e}")

st.markdown("---")
st.caption("Small demo built for the SerpApi PyCon raffle — include screenshots and this repo link for submission.")
