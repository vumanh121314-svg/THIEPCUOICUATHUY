from pathlib import Path
import base64
import mimetypes
import re

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Thiệp cưới Mạnh & Thủy",
    page_icon="💍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE = Path(__file__).resolve().parent

# Ẩn phần đệm mặc định của Streamlit để bìa thiệp vừa màn hình.
st.markdown("""
<style>
#MainMenu, footer, header {visibility:hidden; height:0;}
.stApp, [data-testid="stAppViewContainer"] {background:#f4e9dc;}
.block-container {padding:0!important; margin:0 auto!important; max-width:100%!important;}
iframe {display:block; width:100%!important; border:0!important;}
</style>
""", unsafe_allow_html=True)

def asset_data_uri(filename: str) -> str:
    path = BASE / filename
    if not path.is_file():
        st.error(
            f"Không tìm thấy file: {filename}. "
            "Hãy upload file này cùng cấp với app.py ở thư mục gốc GitHub."
        )
        st.stop()
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"

html_file = BASE / "index.html"
if not html_file.is_file():
    st.error("Không tìm thấy index.html trong thư mục gốc GitHub.")
    st.stop()

html = html_file.read_text(encoding="utf-8")

# Thay mọi đường dẫn ảnh trỏ đến hai tên file bằng data URI.
# Dùng regex thay vì chuỗi cố định để tránh lỗi khi HTML có thêm query/path.
for filename in ("manh-thuy-01.webp", "manh-thuy-02.webp"):
    uri = asset_data_uri(filename)
    pattern = r'(\bsrc\s*=\s*["\'])(?:\.?/|/)?(?:[^"\']*/)?' + re.escape(filename) + r'(["\'])'
    html, count = re.subn(pattern, lambda m: m.group(1) + uri + m.group(2), html, flags=re.I)
    if count == 0:
        st.warning(f"Không tìm thấy thẻ ảnh tham chiếu {filename} trong index.html.")

# Nhúng MP3 trực tiếp vào audio; không dùng /static hoặc URL tương đối.
music_uri = asset_data_uri("beautiful-in-white.mp3")
audio_pattern = r'(<audio\b[^>]*\bid=["\']weddingMusic["\'][^>]*\bsrc=["\'])[^"\']*(["\'][^>]*>)'
html, audio_count = re.subn(
    audio_pattern,
    lambda m: m.group(1) + music_uri + m.group(2),
    html,
    count=1,
    flags=re.I,
)

# Fallback nếu thẻ audio trong HTML có thứ tự thuộc tính khác.
if audio_count == 0:
    html = re.sub(
        r'(<audio\b[^>]*\bid=["\']weddingMusic["\'][^>]*>)',
        lambda m: re.sub(
            r'\bsrc=["\'][^"\']*["\']',
            f'src="{music_uri}"',
            m.group(1),
            count=1,
            flags=re.I
        ),
        html,
        count=1,
        flags=re.I
    )

# Không dùng lazy loading trong iframe để tránh ảnh bị trì hoãn không cần thiết.
html = html.replace('loading="lazy"', 'loading="eager"')

components.html(html, height=760, scrolling=True)
