# Thiệp cưới online Mạnh & Thủy

Website thiệp cưới phong cách Đỏ Song Hỷ – Vàng Kim, được đóng gói để chạy trên **Streamlit Community Cloud** và quản lý mã nguồn bằng **GitHub**.

## Chạy thử trên máy tính

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Sau đó mở địa chỉ local mà Streamlit hiển thị (thường là http://localhost:8501).

## Đưa mã nguồn lên GitHub

1. Đăng nhập GitHub và tạo repository mới, ví dụ `thiep-cuoi-manh-thuy`.
2. Giải nén thư mục này.
3. Mở Terminal trong thư mục dự án và chạy:

```bash
git init
git add .
git commit -m "Create wedding invitation website"
git branch -M main
git remote add origin https://github.com/<TEN_GITHUB>/thiep-cuoi-manh-thuy.git
git push -u origin main
```

Thay `<TEN_GITHUB>` bằng tên tài khoản GitHub của bạn.

## Phát hành bằng Streamlit Community Cloud

1. Mở https://share.streamlit.io/ và đăng nhập bằng GitHub.
2. Chọn **Create app**.
3. Chọn repository `thiep-cuoi-manh-thuy`, branch `main`.
4. Đặt **Main file path** là `app.py`.
5. Chọn **Deploy**. Sau khi chạy thành công, Streamlit cấp một URL công khai để gửi khách qua Zalo.

## Cập nhật nội dung thiệp

Chỉnh nội dung trong `index.html`, sau đó commit và push lên GitHub. Streamlit Community Cloud sẽ tự cập nhật khi phát hiện commit mới.

## Lưu ý hiện tại

- Livestream YouTube không được tích hợp theo lựa chọn.
- Địa chỉ/giờ các buổi tiệc gia đình đang là nội dung chờ cập nhật.
- Form RSVP hiện tạo tin nhắn để khách gửi qua Zalo; chưa lưu dữ liệu vào cơ sở dữ liệu hay gửi thông báo tự động cho gia đình.
- Chưa có ảnh cưới cá nhân; có thể bổ sung sau khi nhận ảnh.
