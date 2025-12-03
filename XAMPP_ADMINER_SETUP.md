# Hướng dẫn kết nối Adminer với MySQL XAMPP

## Tình huống của bạn

MySQL đang chạy qua XAMPP trên Windows (port 3306), không phải Docker container.

## Các bước kết nối

### Bước 1: Đảm bảo MySQL XAMPP đang chạy

- Mở XAMPP Control Panel
- Kiểm tra MySQL đang **Running** (màu xanh)
- Port: **3306**

### Bước 2: Chạy Adminer với Docker

```bash
# Dừng Adminer cũ (nếu có)
docker stop adminer
docker rm adminer

# Chạy Adminer mới với quyền truy cập host
docker run -d \
  --name adminer \
  -p 8080:8080 \
  --add-host=host.docker.internal:host-gateway \
  adminer
```

### Bước 3: Mở Adminer trong trình duyệt

Truy cập: **http://localhost:8080**

### Bước 4: Đăng nhập với thông tin sau

**Thông tin đăng nhập:**
- **System:** MySQL
- **Server:** `host.docker.internal` hoặc `172.17.0.1`
- **Username:** `root` (mặc định XAMPP)
- **Password:** (để trống) hoặc password bạn đã set
- **Database:** `waha_db` (hoặc để trống để xem tất cả databases)

### Nếu vẫn không kết nối được, thử:

**Option 1: Dùng `localhost`**
- **Server:** `localhost` hoặc `127.0.0.1`

**Option 2: Tìm IP của Docker host**
```bash
# Windows PowerShell
ipconfig
# Tìm IPv4 Address (thường là 192.168.x.x hoặc 10.x.x.x)
```
- **Server:** IP vừa tìm được

**Option 3: Dùng IP 172.17.0.1**
- **Server:** `172.17.0.1` (IP mặc định của Docker host)

## Tạo Database (Nếu chưa có)

Nếu database `waha_db` chưa tồn tại:

1. Đăng nhập Adminer thành công
2. Click vào "Create database" hoặc "SQL command"
3. Chạy lệnh:
```sql
CREATE DATABASE waha_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Hoặc dùng XAMPP phpMyAdmin:
- Mở: http://localhost/phpmyadmin
- Tạo database `waha_db`

## Kiểm tra cấu hình MySQL XAMPP

Đảm bảo MySQL XAMPP cho phép kết nối từ xa:

1. Mở file: `C:\xampp\mysql\bin\my.ini`
2. Tìm dòng `bind-address` và đảm bảo là:
```ini
bind-address = 0.0.0.0
```
hoặc comment dòng đó:
```ini
# bind-address = 127.0.0.1
```

3. Restart MySQL trong XAMPP Control Panel

## Lưu ý về Password

XAMPP MySQL mặc định:
- **Username:** `root`
- **Password:** (trống/rỗng) hoặc `root`

Nếu bạn đã đổi password, dùng password đó.

## Troubleshooting

### Lỗi: "Access denied for user"

- Kiểm tra username/password đúng chưa
- Thử username: `root`, password: (để trống)

### Lỗi: "Can't connect to MySQL server"

- Kiểm tra MySQL XAMPP đang chạy
- Kiểm tra port 3306 không bị chặn bởi firewall
- Thử các giá trị Server khác: `host.docker.internal`, `172.17.0.1`, `localhost`

### Lỗi: "Unknown database 'waha_db'"

- Tạo database trước (xem phần trên)
- Hoặc để trống field Database để xem danh sách databases

