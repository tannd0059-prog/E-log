# Hướng Dẫn Triển Khai GS1 AI Logistics Navigator Lên Render

## 1. Cấu Trúc Dự Án Python

- `main.py` / `app.py`: Máy chủ FastAPI phục vụ giao diện web (`index.html`, `poster.html`, `slides.html`), bộ dataset mẫu và toàn bộ REST API (`/api/...`).
- `gs1_engine.py`: Rule Engine chuẩn GS1 (thuật toán **Modulo 10 Checksum** cho GTIN-8/12/13/14, GLN-13, SSCC-18, giải mã **GS1-128 AI**, chuẩn hóa tiếng Việt, trích xuất 4 thuộc tính NER, tạo payload **GS1 GDSN 3.5 XML** và **EPCIS 2.0 JSON-LD**).
- `ai_classifier.py`: Mô hình AI lai **TF-IDF (Word + Char n-gram) + Random Forest** xử lý vector hóa hàng loạt cực nhanh (tối ưu RAM < 200MB cho Render Free Tier) kết hợp cơ chế **Active Learning**.
- `database.py`: Lưu trữ SQLite (`gs1_logiai.db`) gồm bảng `gpc_categories`, `reconciliation_sessions`, `skus`, `human_feedback_logs`, `learned_overrides`.
- `spreadsheet_io.py`: Đọc/ghi tệp `.csv`, `.xlsx` (styled với `xlsxwriter`), `.json` và GS1 `.xml`.
- `requirements.txt`, `render.yaml`, `Procfile`, `.python-version`: Cấu hình triển khai trực tiếp lên Render.

---

## 2. Chạy Thử Trên Máy Cá Nhân (Local)

Mở PowerShell tại thư mục dự án và chạy:

```powershell
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Sau đó mở trình duyệt tại:
- Giao diện chính: `http://127.0.0.1:8000`
- Tài liệu Swagger API: `http://127.0.0.1:8000/docs`
- Poster A0: `http://127.0.0.1:8000/poster.html`
- Slides 22 trang: `http://127.0.0.1:8000/slides.html`

---

## 3. Đưa Lên GitHub & Triển Khai Lên Render

### Bước 1: Đẩy mã nguồn lên GitHub
```powershell
git init
git add .
git commit -m "Deploy GS1 AI Logistics Navigator FastAPI to Render"
git branch -M main
git remote add origin https://github.com/<tai-khoan-cua-ban>/<ten-repo>.git
git push -u origin main
```

### Bước 2: Tạo dịch vụ trên Render
**Cách 1 (Khuyên dùng - Tự động qua Blueprint `render.yaml`):**
1. Đăng nhập [Render Dashboard](https://dashboard.render.com/).
2. Chọn **New +** &rarr; **Blueprint**.
3. Kết nối repository GitHub vừa đẩy lên. Render sẽ tự đọc `render.yaml` và tự cấu hình mọi thông số.

**Cách 2 (Tạo Web Service thủ công):**
1. Chọn **New +** &rarr; **Web Service** &rarr; chọn repository GitHub.
2. Điền cấu hình:
   - **Language / Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Health Check Path:** `/health`
   - **Instance Type:** `Free`
3. Trong mục **Environment Variables**, thêm:
   - `PYTHON_VERSION` = `3.12.8`
4. Bấm **Create Web Service** và chờ 2–3 phút để Render build và khởi chạy.

> **Lưu ý về Render Free Tier:** File SQLite (`gs1_logiai.db`) trên gói Free sẽ được khởi tạo lại từ đầu mỗi khi service ngủ đông lâu hoặc redeploy. Nếu nâng cấp gói có Disk, có thể đặt biến môi trường `DATABASE_PATH=/var/data/gs1_logiai.db` để lưu vĩnh viễn nhật ký Active Learning.
