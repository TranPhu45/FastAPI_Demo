# Hướng dẫn truy cập giao diện FastAPI

## Giao diện FastAPI (Swagger UI)

FastAPI tự động tạo giao diện tài liệu API tương tác. Để xem:

### Swagger UI (Khuyến nghị)
**URL:** http://localhost:8000/docs

Đây là giao diện chính với:
- ✅ Danh sách tất cả endpoints
- ✅ Mô tả chi tiết từng API
- ✅ Test API trực tiếp trên trình duyệt
- ✅ Xem request/response examples
- ✅ Schema validation

### ReDoc (Alternative)
**URL:** http://localhost:8000/redoc

Giao diện tài liệu dạng documentation, dễ đọc hơn nhưng không test được.

---

## Các URL quan trọng

| URL | Mô tả |
|-----|-------|
| http://localhost:8000/ | API Root - Trả về JSON với danh sách endpoints |
| http://localhost:8000/docs | **Swagger UI - Giao diện tài liệu API (Khuyến nghị)** |
| http://localhost:8000/redoc | ReDoc - Tài liệu API dạng documentation |
| http://localhost:8000/health | Health check endpoint |
| http://localhost:8000/openapi.json | OpenAPI schema (JSON) |

---

## Cách sử dụng Swagger UI

1. **Truy cập:** http://localhost:8000/docs

2. **Xem danh sách APIs:**
   - Tất cả endpoints được hiển thị theo nhóm
   - Mỗi endpoint có mô tả, parameters, request body

3. **Test API:**
   - Click vào endpoint bạn muốn test
   - Click nút **"Try it out"**
   - Điền thông tin (nếu cần)
   - Click **"Execute"**
   - Xem kết quả ngay bên dưới

4. **Xem Schema:**
   - Click **"Schema"** để xem cấu trúc request/response
   - Click vào model để xem chi tiết

---

## Ví dụ: Test API đăng ký

1. Truy cập: http://localhost:8000/docs
2. Tìm endpoint **POST /register**
3. Click vào endpoint
4. Click **"Try it out"**
5. Điền thông tin:
```json
{
  "username": "testuser",
  "email": "test@example.com",
  "password": "password123",
  "full_name": "Test User"
}
```
6. Click **"Execute"**
7. Xem kết quả ở phần **"Responses"**

---

## Ví dụ: Test API đăng nhập

1. Tìm endpoint **POST /login**
2. Click **"Try it out"**
3. Điền:
```json
{
  "username": "testuser",
  "password": "password123"
}
```
4. Click **"Execute"**
5. Copy `access_token` từ response
6. Click nút **"Authorize"** (🔓) ở trên cùng
7. Dán token vào: `Bearer <your_token>`
8. Click **"Authorize"**
9. Bây giờ bạn có thể test các API cần authentication

---

## Authentication trong Swagger UI

Các API cần đăng nhập (có 🔒 icon):
- `/upload/base64`
- `/upload/file`
- `/delete/{file_id}`
- `/logout`
- `/me`

**Cách authenticate:**
1. Đăng nhập qua `/login` để lấy token
2. Click nút **"Authorize"** (🔓) ở góc trên bên phải
3. Nhập: `Bearer <your_access_token>`
4. Click **"Authorize"**
5. Bây giờ tất cả requests sẽ tự động gửi kèm token

---

## Troubleshooting

### ❌ Không thấy giao diện `/docs`

**Kiểm tra:**
1. Server đang chạy: `python main.py`
2. Truy cập đúng URL: http://localhost:8000/docs (không phải `/`)
3. Không có lỗi trong terminal

### ❌ Giao diện không load được

**Giải pháp:**
1. Xóa cache trình duyệt
2. Thử trình duyệt khác
3. Kiểm tra console trình duyệt (F12) xem có lỗi JavaScript không

### ❌ API test bị lỗi

**Kiểm tra:**
1. Server đang chạy
2. Database đã được khởi tạo
3. MySQL đang chạy trong XAMPP
4. Xem lỗi chi tiết trong phần "Response" của Swagger UI

---

## Tips

1. **Bookmark:** Lưu http://localhost:8000/docs vào bookmark
2. **Explore:** Click vào từng endpoint để xem chi tiết
3. **Schema:** Xem schema để hiểu cấu trúc dữ liệu
4. **Copy cURL:** Swagger UI có thể export request thành cURL command

---

**Truy cập ngay:** http://localhost:8000/docs 🚀

