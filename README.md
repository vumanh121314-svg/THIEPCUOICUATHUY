# Thiệp cưới Mạnh & Thủy – cover responsive

## Các file nằm cùng cấp ở thư mục gốc GitHub
- `app.py`
- `index.html`
- `requirements.txt`
- `manh-thuy-01.webp`
- `manh-thuy-02.webp`
- `beautiful-in-white.mp3` (giữ file nhạc đã có trên GitHub)

Không cần thư mục `static` hoặc `photos`.

## Cập nhật
1. Upload và ghi đè `app.py`, `index.html`, `requirements.txt`.
2. Upload hai ảnh `manh-thuy-01.webp`, `manh-thuy-02.webp` ở thư mục gốc.
3. Giữ nguyên `beautiful-in-white.mp3` ở thư mục gốc.
4. Streamlit Community Cloud: Main file path = `app.py`.

Màn hình bìa chỉ cao một viewport, không hiển thị phần thư mời dài trước khi khách bấm “MỞ THIỆP MỜI”.
Sau khi mở, nội dung thư mời có thể cuộn bên trong khung ứng dụng.
Ảnh và nhạc được app.py nhúng trực tiếp vào HTML nên không phụ thuộc thư mục static/photos.
Trình duyệt có thể chặn tự phát nhạc có tiếng; nhạc sẽ được thử phát khi khách bấm mở thiệp.
