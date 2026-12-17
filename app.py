"""
Competitor Researcher
Streamlit interface for comparing your page with a competitor's ranking page.
"""

from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse
import html

import requests
import streamlit as st

from competitor_researcher_core import fetch_profile, compare, report_text


st.set_page_config(
    page_title="Competitor Researcher",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .block-container {
            max-width: 1200px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
        .hero {
            padding: 1.2rem 1.4rem;
            border-radius: 12px;
            background: #101827;
            color: white;
            margin-bottom: 1.2rem;
            border: 1px solid #263449;
        }
        .hero h1 {
            margin: 0 0 .35rem 0;
            color: white;
        }
        .hero p {
            margin: 0;
            color: #cbd5e1;
        }
        .section-title {
            padding: .65rem .9rem;
