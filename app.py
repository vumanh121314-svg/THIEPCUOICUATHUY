from pathlib import Path
import base64
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Thiệp cưới Mạnh & Thủy",
    page_icon="💍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
html_path = ROOT / "index.html"
music_path = ROOT / "beautiful-in-white.mp3"

html = html_path.read_text(encoding="utf-8")

# Đọc file MP3 cùng cấp với app.py và nhúng trực tiếp vào audio của thiệp.
if music_path.exists():
    audio_b64 = base64.b64encode(music_path.read_bytes()).decode("ascii")
    html = html.replace(
        "__WEDDING_MUSIC_DATA_URI__",
        f"data:audio/mpeg;base64,{audio_b64}",
    )
else:
    html = html.replace("__WEDDING_MUSIC_DATA_URI__", "")

components.html(html, height=760, scrolling=True)
