import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Mahendra Patel | Data Analyst Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

page = Path(__file__).with_name("portfolio.html").read_text(encoding="utf-8")
components.html(page, height=3900, scrolling=True)
