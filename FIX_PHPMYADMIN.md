# Khắc phục lỗi không truy cập được phpMyAdmin

## Vấn đề

Khi truy cập **http://localhost/phpmyadmin**, bạn gặp lỗi:
- "ERR_CONNECTION_REFUSED"
- "localhost đã từ chối kết nối"

## Nguyên nhân

**phpMyAdmin cần Apache web server để chạy.** Nếu Apache chưa được khởi động, bạn sẽ không thể truy cập phpMyAdmin.

## Giải pháp

### Bước 1: Khởi động Apache trong XAMPP

1. **Mở XAMPP Control Panel**
2. Tìm module **Apache**
3. Click nút **Start** (màu xanh)
4. Đợi đến khi status hiển thị **Running** (màu xanh)
5. Port mặc định: **80** (HTTP) hoặc **443** (HTTPS)

### Bước 2: Kiểm tra Apache đang chạy

Sau khi Start, bạn sẽ thấy:
- Status: **Running** (màu xanh)
- PID: Số process ID
- Port: **80** (hoặc port khác nếu 80 bị chiếm)

### Bước 3: Truy cập phpMyAdmin

1. Mở trình duyệt
2. Truy cập: **http://localhost/phpmyadmin**
3. Hoặc: **http://127.0.0.1/phpmyadmin**

---

## Nếu Apache không khởi động được

### Lỗi: Port 80 đã được sử dụng

**Nguyên nhân:** Port 80 (HTTP) đã bị ứng dụng khác sử dụng (Skype, IIS, v.v.)

**Giải pháp 1: Đổi port Apache**

1. Trong XAMPP Control Panel, click **Config** ở module Apache
2. Chọn **httpd.conf**
3. Tìm dòng:
```apache
Listen 80
```
4. Đổi thành:
```apache
Listen 8080
```
5. Tìm dòng:
```apache
ServerName localhost:80
```
6. Đổi thành:
```apache
ServerName localhost:8080
```
7. Lưu file và restart Apache

8. Truy cập: **http://localhost:8080/phpmyadmin**

**Giải pháp 2: Dừng ứng dụng đang dùng port 80**

**Windows:**
```bash
# Tìm process đang dùng port 80
netstat -ano | findstr :80

# Dừng process (thay PID bằng số thực tế)
taskkill /PID <PID> /F
```

**Các ứng dụng thường dùng port 80:**
- Skype (Settings > Advanced > Connection > Uncheck "Use port 80")
- IIS (Internet Information Services)
- World Wide Web Publishing Service

### Lỗi: Apache khởi động nhưng ngay lập tức dừng

**Nguyên nhân:** Cấu hình Apache bị lỗi hoặc thiếu file

**Giải pháp:**

1. Click **Logs** ở module Apache trong XAMPP
2. Xem file `error.log` để tìm lỗi cụ thể
3. Kiểm tra file cấu hình:
   - `C:\xampp\apache\conf\httpd.conf`
   - `C:\xampp\apache\conf\extra\httpd-xampp.conf`

### Lỗi: "Apache shutdown unexpectedly"

**Giải pháp:**

1. **Kiểm tra port:**
   - Port 80 (HTTP)
   - Port 443 (HTTPS)
   - Port 3306 (MySQL - không được trùng)

2. **Kiểm tra firewall:**
   - Cho phép Apache qua Windows Firewall
   - Hoặc tạm thời tắt firewall để test

3. **Chạy XAMPP với quyền Administrator:**
   - Right-click XAMPP Control Panel
   - Chọn "Run as administrator"

4. **Kiểm tra logs:**
   - Click **Logs** ở module Apache
   - Xem `error.log` để biết lỗi cụ thể

---

## Kiểm tra nhanh

### Test 1: Apache có đang chạy?

Mở trình duyệt, truy cập: **http://localhost**

Nếu thấy trang XAMPP (Dashboard), Apache đang chạy ✅

### Test 2: phpMyAdmin có tồn tại?

Kiểm tra file: `C:\xampp\phpMyAdmin\`

Nếu không có, cài lại XAMPP hoặc tải phpMyAdmin riêng.

### Test 3: Port có bị chiếm?

```bash
# Windows
netstat -ano | findstr :80
netstat -ano | findstr :443
```

Nếu có kết quả, port đang được sử dụng.

---

## Các URL quan trọng

Sau khi Apache chạy, bạn có thể truy cập:

- **XAMPP Dashboard:** http://localhost
- **phpMyAdmin:** http://localhost/phpmyadmin
- **phpinfo:** http://localhost/dashboard/phpinfo.php

---

## Checklist

- [ ] Apache đang **Running** trong XAMPP Control Panel
- [ ] MySQL đang **Running** trong XAMPP Control Panel
- [ ] Port 80 không bị chiếm
- [ ] Truy cập http://localhost thành công
- [ ] Truy cập http://localhost/phpmyadmin thành công

---

## Lưu ý

- **Apache và MySQL phải cùng chạy** để phpMyAdmin hoạt động
- Nếu đổi port Apache, nhớ dùng port mới khi truy cập
- Chạy XAMPP với quyền Administrator để tránh lỗi permission

---

## Vẫn không được?

1. **Restart XAMPP:**
   - Dừng tất cả modules
   - Đóng XAMPP Control Panel
   - Mở lại và Start lại

2. **Reinstall XAMPP:**
   - Backup databases trước
   - Gỡ cài đặt XAMPP
   - Cài lại XAMPP mới nhất

3. **Kiểm tra Windows Services:**
   - Mở Services (services.msc)
   - Tìm "Apache2.4" hoặc "Apache"
   - Đảm bảo không có service Apache khác đang chạy

---

**Chúc bạn thành công! 🚀**

