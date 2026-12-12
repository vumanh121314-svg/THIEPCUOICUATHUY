from pathlib import Path
import base64
import mimetypes
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Thiệp cưới Mạnh & Thủy",
    page_icon="💍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove Streamlit's extra page padding so the invitation cover fills the screen.
st.markdown("""
<style>
  #MainMenu, footer, header {visibility:hidden; height:0;}
  .stApp, [data-testid="stAppViewContainer"] {background:#f4e9dc;}
  .block-container {padding:0!important; margin:0 auto!important; max-width:100%!important;}
  iframe {display:block; border:0!important; width:100%!important;}
</style>
""", unsafe_allow_html=True)

BASE = Path(__file__).parent

def embed_asset(filename):
    path = BASE / filename
    if not path.is_file():
        st.error(f"Không tìm thấy {filename}. Hãy đặt file này cùng cấp với app.py trên GitHub.")
        st.stop()
    mime = mimetypes.guess_type(filename)[0] or "application/octet-stream"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"

html = (BASE / "index.html").read_text(encoding="utf-8")
for name in ("manh-thuy-01.webp", "manh-thuy-02.webp", "beautiful-in-white.mp3"):
    html = html.replace(f'src="{name}"', f'src="{embed_asset(name)}"')

# Compact first viewport. After the guest opens the invitation, the content scrolls inside the frame.
components.html(html, height=760, scrolling=True)
