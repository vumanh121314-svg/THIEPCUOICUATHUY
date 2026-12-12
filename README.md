# Thiệp cưới Mạnh & Thủy – sửa lỗi ảnh/nhạc

Tất cả tài nguyên phải nằm cùng cấp với `app.py` trong thư mục gốc GitHub:

- `app.py`
- `index.html`
- `requirements.txt`
- `manh-thuy-01.webp`
- `manh-thuy-02.webp`
- `beautiful-in-white.mp3`

Không tạo `static/` hoặc `photos/`.

## Cập nhật
1. Upload và ghi đè `app.py`, `index.html`, `requirements.txt`.
2. Upload hai ảnh đúng tên `manh-thuy-01.webp`, `manh-thuy-02.webp` ở thư mục gốc.
3. Giữ `beautiful-in-white.mp3` ở thư mục gốc.
4. Streamlit Community Cloud phải chạy `app.py`.
5. Commit changes, sau đó vào Streamlit chọn Reboot app nếu chưa tự cập nhật.

`app.py` nhúng ảnh và MP3 trực tiếp thành data URI trong HTML, không phụ thuộc URL tương đối hoặc thư mục static. Ảnh dùng eager loading để tránh trì hoãn trong iframe.

Lưu ý: trình duyệt có thể chặn tự phát nhạc có tiếng; khách cần chạm Mở thiệp hoặc Bật nhạc.
