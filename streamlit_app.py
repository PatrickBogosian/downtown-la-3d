"""Downtown Los Angeles in 3D: the website.

Run it with:  streamlit run streamlit_app.py

city.html is the whole 3D city and runs in the visitor's browser.
share.html adds the Share button, which only the website needs.
"""

from pathlib import Path

import streamlit as st

HERE = Path(__file__).parent

st.set_page_config(
    page_title="Downtown Los Angeles in 3D",
    page_icon=":material/location_city:",
    layout="wide",
)


def build_page() -> str:
    """Put the Share button into the city page, just before the page ends."""
    city = (HERE / "city.html").read_text(encoding="utf-8")
    share = (HERE / "share.html").read_text(encoding="utf-8")
    before, end, after = city.rpartition("</body>")
    return before + share + end + after


# Let the city fill the whole browser window.
st.html("""<style>
.stApp { overflow: hidden; }
.st-key-city iframe { position: fixed; inset: 0; width: 100vw; height: 100vh; height: 100dvh; border: 0; z-index: 999991; }
</style>""")

with st.container(key="city"):
    st.iframe(
        build_page(),
        height=600,
        alt="3D model of downtown Los Angeles to orbit, zoom and fly around",
    )
