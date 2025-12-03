# PDF Management API

Một API đơn giản được xây dựng bằng FastAPI để quản lý PDF files với các chức năng upload, download và list files.

## Tính năng

- ✅ Upload PDF bằng base64 string
- ✅ Upload PDF bằng multipart form
- ✅ Lấy danh sách tất cả PDF files
- ✅ Download PDF file
- ✅ Xóa PDF file
- ✅ Health check endpoint
- ✅ CORS support
- ✅ Auto-generated API documentation

## Cài đặt

1. **Clone hoặc tải project về máy**

2. **Cài đặt dependencies:**
```bash
pip install -r requirements.txt
```

3. **Chạy server:**
```bash
python main.py
```

Hoặc sử dụng uvicorn:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

4. **Truy cập API documentation:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

### 1. Root Endpoint
```
GET /
```
Trả về thông tin về API và danh sách endpoints.

### 2. Upload PDF bằng Base64
```
POST /upload/base64
```
**Request Body:**
```json
{
  "filename": "document.pdf",
  "base64_content": "JVBERi0xLjQKJcfsj6IKNSAwIG9iago8PAovVHlwZSAvUGFnZQovUGFyZW50IDMgMCBSCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDYgMCBSCj4+Cj4+Ci9NZWRpYUJveCBbMCAwIDU5NSA4NDJdCi9Db250ZW50cyA3IDAgUgo+PgplbmRvYmoKNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjcgMCBvYmoKPDwKL0xlbmd0aCA0NAo+PgpzdHJlYW0KQlQKL0YxIDEyIFRmCjcyIDcyMCBUZAooSGVsbG8gV29ybGQpIFRqCkVUCmVuZHN0cmVhbQplbmRvYmoKOCAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjkgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCj4+CmVuZG9iagoxMCAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjExIDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQo+PgplbmRvYmoKMTIgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCj4+CmVuZG9iagoxMyAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjE0IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQo+PgplbmRvYmoKMTUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCj4+CmVuZG9iagoxNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjE3IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQo+PgplbmRvYmoKMTggMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCj4+CmVuZG9iagoxOSAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjIwIDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQo+PgplbmRvYmoKMSAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFnZXMgMyAwIFIKPj4KZW5kb2JqCjIgMCBvYmoKPDwKL1R5cGUgL0NhdGFsb2cKL1BhZ2VzIDMgMCBSCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9QYWdlcwovQ291bnQgMQovS2lkcyBbNCAwIFJdCj4+CmVuZG9iago0IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9QYXJlbnQgMyAwIFIKL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNiAwIFIKPj4KPj4KL01lZGlhQm94IFswIDAgNTk1IDg0Ml0KL0NvbnRlbnRzIDcgMCBSCj4+CmVuZG9iagp4cmVmCjAgMjEKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDA5IDAwMDAwIG4gCjAwMDAwMDAwNTggMDAwMDAgbiAKMDAwMDAwMDExNSAwMDAwMCBuIAowMDAwMDAwMTc0IDAwMDAwIG4gCjAwMDAwMDAyMzMgMDAwMDAgbiAKMDAwMDAwMDI5MiAwMDAwMCBuIAowMDAwMDAwMzUxIDAwMDAwIG4gCjAwMDAwMDA0MTAgMDAwMDAgbiAKMDAwMDAwMDQ2OSAwMDAwMCBuIAowMDAwMDAwNTI4IDAwMDAwIG4gCjAwMDAwMDA1ODcgMDAwMDAgbiAKMDAwMDAwMDY0NiAwMDAwMCBuIAowMDAwMDAwNzA1IDAwMDAwIG4gCjAwMDAwMDA3NjQgMDAwMDAgbiAKMDAwMDAwMDgyMyAwMDAwMCBuIAowMDAwMDAwODgyIDAwMDAwIG4gCjAwMDAwMDA5NDEgMDAwMDAgbiAKMDAwMDAwMTAwMCAwMDAwMCBuIAowMDAwMDAwMDA5IDY1NTM1IGYgCjAwMDAwMDAwMTAgNjU1MzUgZiAKMDAwMDAwMDAxMSA2NTUzNSBmIAowMDAwMDAwMDEyIDY1NTM1IGYgCjAwMDAwMDAwMTMgNjU1MzUgZiAKdHJhaWxlcgo8PAovU2l6ZSAyMQovUm9vdCAxIDAgUgo+PgpzdGFydHhyZWYKMTE0NQolJUVPRgo="
}
```

### 3. Upload PDF bằng File
```
POST /upload/file
```
**Request:** Multipart form với file field

### 4. Lấy danh sách PDF files
```
GET /files
```
**Response:**
```json
{
  "success": true,
  "message": "Tìm thấy 2 PDF files",
  "data": {
    "files": [
      {
        "file_id": "uuid-here",
        "filename": "document.pdf",
        "size": 1024,
        "upload_date": "2024-01-01T10:00:00"
      }
    ]
  }
}
```

### 5. Download PDF file
```
GET /download/{file_id}
```
Trả về file PDF để download.

### 6. Xóa PDF file
```
DELETE /delete/{file_id}
```

### 7. Health Check
```
GET /health
```

## Cách sử dụng với cURL

### Upload file bằng base64:
```bash
curl -X POST "http://localhost:8000/upload/base64" \
  -H "Content-Type: application/json" \
  -d '{
    "filename": "test.pdf",
    "base64_content": "JVBERi0xLjQK..."
  }'
```

### Upload file bằng multipart:
```bash
curl -X POST "http://localhost:8000/upload/file" \
  -F "file=@/path/to/your/file.pdf"
```

### Lấy danh sách files:
```bash
curl -X GET "http://localhost:8000/files"
```

### Download file:
```bash
curl -X GET "http://localhost:8000/download/{file_id}" \
  -o downloaded_file.pdf
```

## Cấu trúc thư mục

```
FastAPI/
├── main.py              # Main FastAPI application
├── requirements.txt     # Python dependencies
├── README.md           # Documentation
└── uploads/            # Thư mục chứa PDF files
    ├── uuid1_doc1.pdf
    ├── uuid2_doc2.pdf
    └── ...
```

## Lưu ý

- Tất cả files được lưu trong thư mục `uploads/`
- Mỗi file được đặt tên theo format: `{uuid}_{original_filename}`
- API hỗ trợ CORS để có thể gọi từ frontend
- Có validation cho file type (chỉ chấp nhận .pdf)
- Auto-generated documentation tại `/docs` và `/redoc`

## Demo cho phỏng vấn

1. **Chạy server:** `python main.py`
2. **Mở browser:** http://localhost:8000/docs
3. **Demo các tính năng:**
   - Upload PDF bằng base64
   - Upload PDF bằng file
   - List files
   - Download file
   - Delete file

API này thể hiện kiến thức về:
- FastAPI framework
- File handling
- Base64 encoding/decoding
- RESTful API design
- Error handling
- Pydantic models
- Async/await
- CORS middleware
