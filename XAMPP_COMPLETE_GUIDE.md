# Hướng dẫn đầy đủ sử dụng MySQL với XAMPP

## Mục lục
1. [Khởi động MySQL trong XAMPP](#1-khởi-động-mysql-trong-xampp)
2. [Sử dụng phpMyAdmin](#2-sử-dụng-phpmyadmin)
3. [Tạo Database](#3-tạo-database)
4. [Tạo User và phân quyền](#4-tạo-user-và-phân-quyền)
5. [Cấu hình MySQL](#5-cấu-hình-mysql)
6. [Kết nối từ FastAPI](#6-kết-nối-từ-fastapi)
7. [Troubleshooting](#7-troubleshooting)

---

## 1. Khởi động MySQL trong XAMPP

### Bước 1: Mở XAMPP Control Panel
- Tìm và mở **XAMPP Control Panel** từ Start Menu
- Hoặc chạy file: `C:\xampp\xampp-control.exe`

### Bước 2: Khởi động MySQL
1. Trong XAMPP Control Panel, tìm module **MySQL**
2. Click nút **Start** (màu xanh)
3. Đợi đến khi status hiển thị **Running** (màu xanh)
4. Port mặc định: **3306**

### Bước 3: Kiểm tra MySQL đang chạy
- Status: **Running** (màu xanh)
- PID: Số process ID
- Port: **3306**

---

## 2. Sử dụng phpMyAdmin

### Truy cập phpMyAdmin
1. Đảm bảo **Apache** đang chạy trong XAMPP (nếu chưa, click Start)
2. Mở trình duyệt
3. Truy cập: **http://localhost/phpmyadmin**

### Đăng nhập
- **Username:** `root`
- **Password:** (để trống) hoặc `root` (tùy cấu hình của bạn)
- Click **Go** hoặc nhấn Enter

### Giao diện phpMyAdmin
- **Bên trái:** Danh sách databases
- **Bên phải:** Nội dung và công cụ
- **Menu trên:** Các chức năng (SQL, Import, Export, v.v.)

---

## 3. Tạo Database

### Cách 1: Tạo qua phpMyAdmin (Dễ nhất)

1. **Mở phpMyAdmin:** http://localhost/phpmyadmin
2. Click tab **Databases** ở menu trên
3. Trong phần **Create database:**
   - **Database name:** `waha_db`
   - **Collation:** `utf8mb4_unicode_ci` (khuyến nghị)
4. Click **Create**

### Cách 2: Tạo bằng SQL Command

1. Trong phpMyAdmin, click tab **SQL**
2. Nhập lệnh:
```sql
CREATE DATABASE waha_db 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;
```
3. Click **Go**

### Cách 3: Tạo từ Command Line

1. Mở Command Prompt hoặc PowerShell
2. Di chuyển đến thư mục MySQL:
```bash
cd C:\xampp\mysql\bin
```
3. Đăng nhập MySQL:
```bash
mysql -u root -p
```
(Nhấn Enter nếu không có password)

4. Tạo database:
```sql
CREATE DATABASE waha_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

5. Kiểm tra:
```sql
SHOW DATABASES;
```

6. Thoát:
```sql
EXIT;
```

---

## 4. Tạo User và phân quyền

### Tạo User mới (Khuyến nghị cho production)

1. Trong phpMyAdmin, click tab **SQL**
2. Chạy lệnh tạo user:
```sql
CREATE USER 'waha_user'@'localhost' IDENTIFIED BY 'your_password';
```

3. Cấp quyền cho user:
```sql
GRANT ALL PRIVILEGES ON waha_db.* TO 'waha_user'@'localhost';
FLUSH PRIVILEGES;
```

4. Kiểm tra user đã tạo:
```sql
SELECT user, host FROM mysql.user;
```

### Cấp quyền chi tiết (Tùy chọn)

```sql
-- Chỉ cho phép SELECT, INSERT, UPDATE, DELETE
GRANT SELECT, INSERT, UPDATE, DELETE ON waha_db.* TO 'waha_user'@'localhost';

-- Cho phép tất cả quyền
GRANT ALL PRIVILEGES ON waha_db.* TO 'waha_user'@'localhost';

-- Áp dụng thay đổi
FLUSH PRIVILEGES;
```

### Đổi password cho root (Khuyến nghị)

```sql
ALTER USER 'root'@'localhost' IDENTIFIED BY 'new_password';
FLUSH PRIVILEGES;
```

---

## 5. Cấu hình MySQL

### File cấu hình MySQL

**Vị trí file:** `C:\xampp\mysql\bin\my.ini`

### Các cấu hình quan trọng

1. **Cho phép kết nối từ xa:**
```ini
# Tìm dòng này và comment hoặc đổi thành:
bind-address = 0.0.0.0

# Hoặc comment dòng:
# bind-address = 127.0.0.1
```

2. **Port MySQL:**
```ini
port = 3306
```

3. **Character Set:**
```ini
[mysql]
default-character-set = utf8mb4

[mysqld]
character-set-server = utf8mb4
collation-server = utf8mb4_unicode_ci
```

### Áp dụng thay đổi

Sau khi sửa file `my.ini`:
1. Dừng MySQL trong XAMPP Control Panel
2. Khởi động lại MySQL

---

## 6. Kết nối từ FastAPI

### Cấu hình trong main.py

File `main.py` đã được cấu hình sẵn. Kiểm tra các giá trị:

```python
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "password")
MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_PORT = os.getenv("MYSQL_PORT", "3306")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "waha_db")
```

### Cách 1: Sửa trực tiếp trong code

Sửa file `main.py` (dòng 69-73):
```python
MYSQL_USER = "root"              # Username MySQL
MYSQL_PASSWORD = ""              # Password (để trống nếu không có)
MYSQL_HOST = "localhost"         # Host
MYSQL_PORT = "3306"              # Port
MYSQL_DATABASE = "waha_db"       # Tên database
```

### Cách 2: Dùng Environment Variables (Khuyến nghị)

**Windows PowerShell:**
```powershell
$env:MYSQL_USER="root"
$env:MYSQL_PASSWORD=""
$env:MYSQL_HOST="localhost"
$env:MYSQL_PORT="3306"
$env:MYSQL_DATABASE="waha_db"
python main.py
```

**Windows Command Prompt:**
```cmd
set MYSQL_USER=root
set MYSQL_PASSWORD=
set MYSQL_HOST=localhost
set MYSQL_PORT=3306
set MYSQL_DATABASE=waha_db
python main.py
```

**Tạo file .env (Cần cài python-dotenv):**
```bash
pip install python-dotenv
```

Tạo file `.env`:
```
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DATABASE=waha_db
```

Thêm vào `main.py`:
```python
from dotenv import load_dotenv
load_dotenv()
```

---

## 7. Troubleshooting

### Lỗi: "Can't connect to MySQL server"

**Nguyên nhân:**
- MySQL chưa được khởi động
- Port 3306 bị chặn
- Cấu hình sai

**Giải pháp:**
1. Kiểm tra MySQL đang chạy trong XAMPP Control Panel
2. Kiểm tra port 3306:
```bash
netstat -an | findstr 3306
```
3. Thử kết nối từ command line:
```bash
cd C:\xampp\mysql\bin
mysql -u root -p
```

### Lỗi: "Access denied for user"

**Nguyên nhân:**
- Username/password sai
- User chưa có quyền truy cập database

**Giải pháp:**
1. Kiểm tra username/password trong `main.py`
2. Đảm bảo user có quyền truy cập database:
```sql
GRANT ALL PRIVILEGES ON waha_db.* TO 'root'@'localhost';
FLUSH PRIVILEGES;
```

### Lỗi: "Unknown database 'waha_db'"

**Nguyên nhân:**
- Database chưa được tạo

**Giải pháp:**
- Tạo database theo hướng dẫn ở [mục 3](#3-tạo-database)

### MySQL không khởi động được

**Nguyên nhân:**
- Port 3306 đã được sử dụng
- Service MySQL khác đang chạy
- File cấu hình bị lỗi

**Giải pháp:**
1. Kiểm tra port đang được sử dụng:
```bash
netstat -ano | findstr 3306
```

2. Dừng service MySQL khác:
```bash
# Tìm process
tasklist | findstr mysql

# Dừng process (thay PID bằng số thực tế)
taskkill /PID <PID> /F
```

3. Đổi port trong XAMPP:
   - Sửa file `C:\xampp\mysql\bin\my.ini`
   - Đổi `port = 3306` thành `port = 3307`
   - Cập nhật `main.py` với port mới

### Reset password root

Nếu quên password root:

1. Dừng MySQL trong XAMPP
2. Tạo file `C:\xampp\mysql\bin\reset-password.txt`:
```
ALTER USER 'root'@'localhost' IDENTIFIED BY '';
FLUSH PRIVILEGES;
```

3. Khởi động MySQL với skip-grant-tables:
   - Sửa file `C:\xampp\mysql\bin\my.ini`
   - Thêm vào `[mysqld]`:
   ```ini
   skip-grant-tables
   ```
   - Khởi động MySQL
   - Chạy lệnh reset password
   - Xóa dòng `skip-grant-tables`
   - Restart MySQL

---

## 8. Các lệnh SQL hữu ích

### Xem danh sách databases
```sql
SHOW DATABASES;
```

### Chọn database
```sql
USE waha_db;
```

### Xem danh sách tables
```sql
SHOW TABLES;
```

### Xem cấu trúc table
```sql
DESCRIBE users;
-- hoặc
SHOW COLUMNS FROM users;
```

### Xem dữ liệu trong table
```sql
SELECT * FROM users;
```

### Xóa database (Cẩn thận!)
```sql
DROP DATABASE waha_db;
```

### Backup database
```bash
cd C:\xampp\mysql\bin
mysqldump -u root -p waha_db > backup.sql
```

### Restore database
```bash
cd C:\xampp\mysql\bin
mysql -u root -p waha_db < backup.sql
```

---

## 9. Best Practices

### Bảo mật
1. ✅ Đổi password root mặc định
2. ✅ Tạo user riêng cho ứng dụng (không dùng root)
3. ✅ Chỉ cấp quyền cần thiết
4. ✅ Không expose MySQL ra internet (chỉ localhost)

### Performance
1. ✅ Sử dụng utf8mb4 cho tiếng Việt
2. ✅ Tạo index cho các cột thường query
3. ✅ Backup database thường xuyên

### Development
1. ✅ Dùng environment variables cho cấu hình
2. ✅ Không commit password vào Git
3. ✅ Sử dụng migration tools (Alembic) cho production

---

## 10. Tài liệu tham khảo

- **XAMPP Official:** https://www.apachefriends.org/
- **phpMyAdmin:** https://www.phpmyadmin.net/
- **MySQL Documentation:** https://dev.mysql.com/doc/
- **SQLAlchemy:** https://docs.sqlalchemy.org/

---

## Checklist hoàn chỉnh

- [ ] XAMPP đã được cài đặt
- [ ] MySQL đang chạy trong XAMPP Control Panel
- [ ] phpMyAdmin truy cập được (http://localhost/phpmyadmin)
- [ ] Database `waha_db` đã được tạo
- [ ] Cấu hình trong `main.py` đúng
- [ ] FastAPI kết nối được MySQL
- [ ] Test đăng ký/đăng nhập user thành công

---

**Chúc bạn thành công! 🎉**

