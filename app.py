from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Thiệp cưới Mạnh & Thủy",
    page_icon="💍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

html_path = Path(__file__).parent / "index.html"
html = html_path.read_text(encoding="utf-8")

# Render the complete responsive invitation as an HTML app inside Streamlit.
components.html(html, height=9000, scrolling=True)
