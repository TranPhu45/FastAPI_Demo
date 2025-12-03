# Hướng dẫn cấu hình MySQL Database

## 1. Cài đặt MySQL

Nếu chưa có MySQL, bạn có thể:
- Cài đặt MySQL Server từ [mysql.com](https://dev.mysql.com/downloads/mysql/)
- Hoặc sử dụng Docker:
  ```bash
  docker run --name mysql-waha -e MYSQL_ROOT_PASSWORD=password -e MYSQL_DATABASE=waha_db -p 3306:3306 -d mysql:8.0
  ```

## 2. Tạo Database

Đăng nhập vào MySQL và tạo database:
```sql
CREATE DATABASE waha_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## 3. Cấu hình kết nối

Có 2 cách để cấu hình:

### Cách 1: Sử dụng biến môi trường (Khuyến nghị)
Tạo file `.env` hoặc set environment variables:
```bash
MYSQL_USER=root
MYSQL_PASSWORD=password
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DATABASE=waha_db
```

### Cách 2: Sửa trực tiếp trong code
Sửa các giá trị trong `main.py`:
```python
MYSQL_USER = "root"
MYSQL_PASSWORD = "password"
MYSQL_HOST = "localhost"
MYSQL_PORT = "3306"
MYSQL_DATABASE = "waha_db"
```

## 4. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

## 5. Chạy ứng dụng

Khi server khởi động, bảng `users` sẽ được tạo tự động:
```bash
python main.py
```

## 6. Kiểm tra

Sau khi chạy server, kiểm tra database:
```sql
USE waha_db;
SHOW TABLES;
SELECT * FROM users;
```

## Lưu ý

- Database và tables sẽ được tạo tự động khi server khởi động
- Password được hash bằng bcrypt, không lưu plain text
- Đảm bảo MySQL server đang chạy trước khi start ứng dụng

