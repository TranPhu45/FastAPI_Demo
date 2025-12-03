# Khắc phục lỗi không truy cập được từ trình duyệt

## Vấn đề

Khi truy cập `http://0.0.0.0:8000/`, bạn gặp lỗi:
- "Hmmmm... can't reach this page"
- "can't reach this page"

## Nguyên nhân

`0.0.0.0` là địa chỉ đặc biệt dùng để **bind server** (lắng nghe trên tất cả network interfaces), nhưng **không thể truy cập trực tiếp** từ trình duyệt.

## Giải pháp

### ✅ Cách đúng: Dùng `localhost` hoặc `127.0.0.1`

Thay vì truy cập `http://0.0.0.0:8000/`, hãy dùng:

- **http://localhost:8000/**
- **http://127.0.0.1:8000/**

### Tại sao?

- `0.0.0.0` = Lắng nghe trên tất cả interfaces (cho phép truy cập từ mạng)
- `localhost` / `127.0.0.1` = Chỉ truy cập từ máy local

## Các URL để test API

Sau khi server chạy, truy cập:

1. **API Root:**
   - http://localhost:8000/
   - http://localhost:8000/docs (Swagger UI - Tài liệu API)

2. **Health Check:**
   - http://localhost:8000/health

3. **API Endpoints:**
   - http://localhost:8000/register (POST)
   - http://localhost:8000/login (POST)
   - http://localhost:8000/me (GET - cần token)
   - http://localhost:8000/files (GET)

## Swagger UI (Tài liệu API tương tác)

FastAPI tự động tạo tài liệu API:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

Đây là cách tốt nhất để test API!

## Nếu muốn đổi host trong code

Nếu bạn chỉ muốn chạy local (không cho phép truy cập từ mạng):

Sửa file `main.py` dòng 606:
```python
# Chỉ cho phép localhost
uvicorn.run(app, host="127.0.0.1", port=8000)
```

Hoặc giữ nguyên `0.0.0.0` (khuyến nghị) và truy cập qua `localhost`:
```python
# Cho phép truy cập từ mạng (nếu cần)
uvicorn.run(app, host="0.0.0.0", port=8000)
```

## Kiểm tra server đang chạy

Trong terminal, bạn sẽ thấy:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

Điều này **đúng**, nhưng khi truy cập từ trình duyệt, dùng `localhost:8000`.

## Troubleshooting

### ❌ Vẫn không truy cập được `localhost:8000`

1. **Kiểm tra server đang chạy:**
   - Xem terminal có thông báo "Uvicorn running"
   - Không có lỗi khi start

2. **Kiểm tra port 8000:**
```bash
# Windows
netstat -ano | findstr :8000
```

3. **Kiểm tra firewall:**
   - Tạm thời tắt Windows Firewall để test
   - Hoặc cho phép Python qua firewall

4. **Thử port khác:**
   - Đổi port trong code: `port=8080`
   - Truy cập: `http://localhost:8080`

### ❌ Lỗi "Connection refused"

- Server chưa được khởi động
- Port bị chặn bởi firewall
- Ứng dụng khác đang dùng port 8000

---

**Tóm lại: Luôn dùng `localhost:8000` thay vì `0.0.0.0:8000` khi truy cập từ trình duyệt!** ✅

