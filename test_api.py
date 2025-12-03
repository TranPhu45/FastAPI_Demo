"""
Script để test API endpoints
Chạy script này để demo các tính năng của API
"""

import requests
import base64
import json

# Base URL của API
BASE_URL = "http://localhost:8000"

def test_root_endpoint():
    """Test root endpoint"""
    print("🔍 Testing root endpoint...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print("-" * 50)

def test_health_check():
    """Test health check"""
    print("🏥 Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print("-" * 50)

def create_sample_pdf_base64():
    """Tạo một PDF sample đơn giản bằng base64"""
    # Đây là một PDF đơn giản chứa text "Hello World"
    pdf_base64 = """JVBERi0xLjQKJcfsj6IKNSAwIG9iago8PAovVHlwZSAvUGFnZQovUGFyZW50IDMgMCBSCi9SZXNvdXJjZXMgPDwKL0ZvbnQgPDwKL0YxIDYgMCBSCj4+Cj4+Ci9NZWRpYUJveCBbMCAwIDU5NSA4NDJdCi9Db250ZW50cyA3IDAgUgo+PgplbmRvYmoKNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjcgMCBvYmoKPDwKL0xlbmd0aCA0NAo+PgpzdHJlYW0KQlQKL0YxIDEyIFRmCjcyIDcyMCBUZAooSGVsbG8gV29ybGQpIFRqCkVUCmVuZHN0cmVhbQplbmRvYmoKOCAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjkgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCj4+CmVuZG9iagoxMCAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjExIDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQo+PgplbmRvYmoKMTIgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCj4+CmVuZG9iagoxMyAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjE0IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQo+PgplbmRvYmoKMTUgMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCj4+CmVuZG9iagoxNiAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjE3IDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQo+PgplbmRvYmoKMTggMCBvYmoKPDwKL1R5cGUgL0ZvbnQKL1N1YnR5cGUgL1R5cGUxCi9CYXNlRm9udCAvSGVsdmV0aWNhCj4+CmVuZG9iagoxOSAwIG9iago8PAovVHlwZSAvRm9udAovU3VidHlwZSAvVHlwZTEKL0Jhc2VGb250IC9IZWx2ZXRpY2EKPj4KZW5kb2JqCjIwIDAgb2JqCjw8Ci9UeXBlIC9Gb250Ci9TdWJ0eXBlIC9UeXBlMQovQmFzZUZvbnQgL0hlbHZldGljYQo+PgplbmRvYmoKMSAwIG9iago8PAovVHlwZSAvQ2F0YWxvZwovUGFnZXMgMyAwIFIKPj4KZW5kb2JqCjIgMCBvYmoKPDwKL1R5cGUgL0NhdGFsb2cKL1BhZ2VzIDMgMCBSCj4+CmVuZG9iagozIDAgb2JqCjw8Ci9UeXBlIC9QYWdlcwovQ291bnQgMQovS2lkcyBbNCAwIFJdCj4+CmVuZG9iago0IDAgb2JqCjw8Ci9UeXBlIC9QYWdlCi9QYXJlbnQgMyAwIFIKL1Jlc291cmNlcyA8PAovRm9udCA8PAovRjEgNiAwIFIKPj4KPj4KL01lZGlhQm94IFswIDAgNTk1IDg0yXQKL0NvbnRlbnRzIDcgMCBSCj4+CmVuZG9iagp4cmVmCjAgMjEKMDAwMDAwMDAwMCA2NTUzNSBmIAowMDAwMDAwMDA5IDAwMDAwIG4gCjAwMDAwMDAwNTggMDAwMDAgbiAKMDAwMDAwMDExNSAwMDAwMCBuIAowMDAwMDAwMTc0IDAwMDAwIG4gCjAwMDAwMDAyMzMgMDAwMDAgbiAKMDAwMDAwMDI5MiAwMDAwMCBuIAowMDAwMDAwMzUxIDAwMDAwIG4gCjAwMDAwMDA0MTAgMDAwMDAgbiAKMDAwMDAwMDQ2OSAwMDAwMCBuIAowMDAwMDAwNTI4IDAwMDAwIG4gCjAwMDAwMDA1ODcgMDAwMDAgbiAKMDAwMDAwMDY0NiAwMDAwMCBuIAowMDAwMDAwNzA1IDAwMDAwIG4gCjAwMDAwMDA3NjQgMDAwMDAgbiAKMDAwMDAwMDgyMyAwMDAwMCBuIAowMDAwMDAwODgyIDAwMDAwIG4gCjAwMDAwMDA5NDEgMDAwMDAgbiAKMDAwMDAwMTAwMCAwMDAwMCBuIAowMDAwMDAwMDA5IDY1NTM1IGYgCjAwMDAwMDAwMTAgNjU1MzUgZiAKMDAwMDAwMDAxMSA2NTUzNSBmIAowMDAwMDAwMDEyIDY1NTM1IGYgCjAwMDAwMDAwMTMgNjU1MzUgZiAKdHJhaWxlcgo8PAovU2l6ZSAyMQovUm9vdCAxIDAgUgo+PgpzdGFydHhyZWYKMTE0NQolJUVPRgo="""
    return pdf_base64

def test_upload_base64():
    """Test upload PDF bằng base64"""
    print("📤 Testing upload PDF bằng base64...")
    
    pdf_base64 = create_sample_pdf_base64()
    
    payload = {
        "filename": "hello_world.pdf",
        "base64_content": pdf_base64
    }
    
    response = requests.post(
        f"{BASE_URL}/upload/base64",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    
    if response.status_code == 200:
        return response.json()["data"]["file_id"]
    return None

def test_list_files():
    """Test lấy danh sách files"""
    print("📋 Testing list files...")
    response = requests.get(f"{BASE_URL}/files")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print("-" * 50)

def test_download_file(file_id):
    """Test download file"""
    if not file_id:
        print("❌ Không có file_id để test download")
        return
        
    print(f"📥 Testing download file với ID: {file_id}")
    response = requests.get(f"{BASE_URL}/download/{file_id}")
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        # Lưu file để kiểm tra
        with open("downloaded_test.pdf", "wb") as f:
            f.write(response.content)
        print("✅ File đã được download và lưu thành downloaded_test.pdf")
    else:
        print(f"❌ Lỗi download: {response.text}")
    print("-" * 50)

def test_delete_file(file_id):
    """Test xóa file"""
    if not file_id:
        print("❌ Không có file_id để test delete")
        return
        
    print(f"🗑️ Testing delete file với ID: {file_id}")
    response = requests.delete(f"{BASE_URL}/delete/{file_id}")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print("-" * 50)

def main():
    """Chạy tất cả tests"""
    print("🚀 Bắt đầu test API...")
    print("=" * 60)
    
    try:
        # Test các endpoints cơ bản
        test_root_endpoint()
        test_health_check()
        
        # Test upload và lấy file_id
        file_id = test_upload_base64()
        
        # Test list files
        test_list_files()
        
        # Test download file
        test_download_file(file_id)
        
        # Test delete file
        test_delete_file(file_id)
        
        # Test list files sau khi xóa
        print("📋 Testing list files sau khi xóa...")
        test_list_files()
        
        print("✅ Tất cả tests đã hoàn thành!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Không thể kết nối đến API. Hãy chắc chắn server đang chạy:")
        print("   python main.py")
    except Exception as e:
        print(f"❌ Lỗi: {e}")

if __name__ == "__main__":
    main()
