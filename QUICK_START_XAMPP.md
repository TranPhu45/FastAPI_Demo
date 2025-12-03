# Hướng dẫn nhanh - Bắt đầu với XAMPP

## Bước 1: Khởi động Apache và MySQL trong XAMPP

**⚠️ QUAN TRỌNG:** phpMyAdmin cần **Apache** để chạy, không chỉ MySQL!

1. Mở **XAMPP Control Panel**
2. **Khởi động Apache:**
   - Click **Start** ở module **Apache**
   - Đợi status chuyển sang **Running** (màu xanh)
   - Port: **80** (HTTP)
3. **Khởi động MySQL:**
   - Click **Start** ở module **MySQL**
   - Đợi status chuyển sang **Running** (màu xanh)
   - Port: **3306**

✅ Cả Apache và MySQL đã sẵn sàng!

**Kiểm tra:** Mở trình duyệt, truy cập **http://localhost** - nếu thấy trang XAMPP Dashboard thì Apache đang chạy ✅

---

## Bước 2: Tạo Database

### Cách nhanh nhất - Dùng phpMyAdmin:

1. Mở trình duyệt: **http://localhost/phpmyadmin**
2. Click tab **Databases**
3. Nhập tên: `waha_db`
4. Chọn Collation: `utf8mb4_unicode_ci`
5. Click **Create**

✅ Database đã được tạo!

---

## Bước 3: Cấu hình FastAPI

### Option 1: Sửa trực tiếp trong code (Nhanh nhất)

Mở file `main.py`, tìm dòng 69-73 và sửa:

```python
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "")  # Để trống nếu XAMPP không có password
MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_PORT = os.getenv("MYSQL_PORT", "3306")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "waha_db")
```

### Option 2: Dùng Environment Variables

**Windows PowerShell:**
```powershell
$env:MYSQL_PASSWORD=""
python main.py
```

**Windows CMD:**
```cmd
set MYSQL_PASSWORD=
python main.py
```

---

## Bước 4: Chạy FastAPI

```bash
python main.py
```

Bạn sẽ thấy:
```
✓ Database đã được khởi tạo thành công!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

---

## Bước 5: Test API

### Đăng ký user mới:
```bash
curl -X POST "http://localhost:8000/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "password123",
    "full_name": "Test User"
  }'
```

### Đăng nhập:
```bash
curl -X POST "http://localhost:8000/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "password123"
  }'
```

---

## Kiểm tra trong phpMyAdmin

1. Mở: **http://localhost/phpmyadmin**
2. Click database `waha_db` ở bên trái
3. Click table `users`
4. Xem dữ liệu user vừa đăng ký

---

## Troubleshooting nhanh

### ❌ Lỗi: "ERR_CONNECTION_REFUSED" khi truy cập phpMyAdmin
✅ **Giải pháp:** 
- **Apache chưa được khởi động!** Click **Start** ở module **Apache** trong XAMPP
- phpMyAdmin cần cả Apache VÀ MySQL đều chạy
- Xem file **FIX_PHPMYADMIN.md** để biết chi tiết

### ❌ Lỗi: "Can't connect to MySQL server"
✅ **Giải pháp:** Kiểm tra MySQL đang chạy trong XAMPP Control Panel

### ❌ Lỗi: "Access denied for user"
✅ **Giải pháp:** 
- Kiểm tra password trong `main.py` (có thể để trống)
- Thử username: `root`, password: (để trống)

### ❌ Lỗi: "Unknown database 'waha_db'"
✅ **Giải pháp:** Tạo database theo Bước 2

### ❌ Apache không khởi động được (Port 80 đã được sử dụng)
✅ **Giải pháp:** 
- Đổi port Apache sang 8080 (xem **FIX_PHPMYADMIN.md**)
- Hoặc dừng ứng dụng đang dùng port 80 (Skype, IIS, v.v.)

---

## Xem hướng dẫn chi tiết

Xem file **XAMPP_COMPLETE_GUIDE.md** để biết thêm chi tiết!

---

**Chúc bạn thành công! 🚀**

