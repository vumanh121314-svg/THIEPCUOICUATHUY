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

ROOT = Path(__file__).parent
html = (ROOT / "index.html").read_text(encoding="utf-8")

def as_data_uri(path: Path):
    """Đọc file tại thư mục gốc và nhúng trực tiếp vào HTML."""
    if not path.is_file():
        return ""
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"

# Ưu tiên tên ảnh đang có trong repository; hỗ trợ cả tên cũ hinh1/hinh2.
photo1 = ROOT / "manh-thuy-01.webp"
photo2 = ROOT / "manh-thuy-02.webp"
if not photo1.exists():
    photo1 = ROOT / "hinh1.jpg"
if not photo2.exists():
    photo2 = ROOT / "hinh2.jpg"

html = html.replace("__WEDDING_PHOTO_1__", as_data_uri(photo1))
html = html.replace("__WEDDING_PHOTO_2__", as_data_uri(photo2))

# Nhạc nền cùng cấp với app.py, không cần thư mục static hay config.toml.
music_path = ROOT / "beautiful-in-white.mp3"
html = html.replace(
    "__WEDDING_MUSIC_DATA_URI__",
    as_data_uri(music_path) if music_path.exists() else ""
)

components.html(html, height=760, scrolling=True)
