from fastapi import FastAPI, HTTPException, UploadFile, File, Form, Depends, status
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from contextlib import asynccontextmanager
import base64
import os
import aiofiles
import json
from typing import List, Optional
from pydantic import BaseModel, EmailStr
import uuid
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, String, DateTime, select
from sqlalchemy.exc import OperationalError
import asyncio

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager để khởi tạo và cleanup database"""
    # Startup
    print("Đang khởi tạo database...")
    try:
        await init_db()
        print("✓ Database đã được khởi tạo thành công!")
    except (OperationalError, ConnectionError) as e:
        print(f"⚠ CẢNH BÁO: Không thể kết nối đến MySQL server!")
        print(f"   {str(e)}")
        print(f"   Vui lòng đảm bảo:")
        print(f"   1. MySQL server đang chạy trong XAMPP")
        print(f"   2. Database '{MYSQL_DATABASE}' đã được tạo")
        print(f"   3. Thông tin kết nối đúng trong main.py")
        print(f"   Server vẫn sẽ chạy nhưng các API authentication sẽ không hoạt động.")
    except Exception as e:
        print(f"⚠ Lỗi khi khởi tạo database: {type(e).__name__}: {str(e)}")
        print(f"   Server vẫn sẽ chạy nhưng các API authentication sẽ không hoạt động.")
    
    yield
    
    # Shutdown
    print("Đang đóng kết nối database...")
    await engine.dispose()
    print("✓ Đã đóng kết nối database.")

app = FastAPI(
    title="PDF Management API",
    description="API để quản lý PDF files - Upload, Download và List files",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware để cho phép frontend gọi API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Tạo thư mục uploads nếu chưa có
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ==================== DATABASE CONFIG ====================
# MySQL Database Configuration
# Thay đổi các thông tin này theo MySQL server của bạn
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "")  # XAMPP thường không có password mặc định
MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_PORT = os.getenv("MYSQL_PORT", "3306")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "peter")

# Database URL cho async MySQL
DATABASE_URL = f"mysql+asyncmy://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}"

# SQLAlchemy setup
Base = declarative_base()
engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

# ==================== DATABASE MODELS ====================
class User(Base):
    __tablename__ = "users"
    
    username = Column(String(50), primary_key=True, index=True)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

# ==================== DATABASE FUNCTIONS ====================
async def init_db():
    """Khởi tạo database và tạo tables"""
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    except Exception as e:
        # Re-raise exception để lifespan handler xử lý
        error_msg = (
            f"Không thể kết nối đến MySQL server tại {MYSQL_HOST}:{MYSQL_PORT}.\n"
            f"Vui lòng kiểm tra:\n"
            f"1. MySQL server đang chạy\n"
            f"2. Thông tin kết nối đúng (user, password, host, port)\n"
            f"3. Database '{MYSQL_DATABASE}' đã được tạo\n"
            f"Chi tiết lỗi: {str(e)}"
        )
        # Tạo exception mới với thông điệp rõ ràng hơn
        raise ConnectionError(error_msg) from e

async def get_db() -> AsyncSession:
    """Dependency để lấy database session"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

async def get_user_by_username(db: AsyncSession, username: str) -> Optional[User]:
    """Lấy user theo username"""
    result = await db.execute(select(User).where(User.username == username))
    return result.scalar_one_or_none()

async def get_user_by_email(db: AsyncSession, email: str) -> Optional[User]:
    """Lấy user theo email"""
    result = await db.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none()

async def create_user(db: AsyncSession, username: str, email: str, hashed_password: str, full_name: Optional[str] = None) -> User:
    """Tạo user mới"""
    user = User(
        username=username,
        email=email,
        hashed_password=hashed_password,
        full_name=full_name,
        created_at=datetime.utcnow()
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

# ==================== AUTHENTICATION CONFIG ====================
SECRET_KEY = "your-secret-key-change-this-in-production"  # Thay đổi trong production
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Security scheme
security = HTTPBearer()

# ==================== AUTHENTICATION MODELS ====================
class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    full_name: Optional[str] = None

class UserLogin(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    expires_in: int

class UserInfo(BaseModel):
    username: str
    email: str
    full_name: Optional[str] = None

# ==================== AUTHENTICATION HELPERS ====================
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Xác thực mật khẩu"""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Hash mật khẩu"""
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Tạo JWT token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str) -> Optional[dict]:
    """Xác thực JWT token"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
) -> User:
    """Dependency để lấy user hiện tại từ token"""
    token = credentials.credentials
    payload = verify_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token không hợp lệ hoặc đã hết hạn",
            headers={"WWW-Authenticate": "Bearer"},
        )
    username: str = payload.get("sub")
    if username is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token không hợp lệ",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user = await get_user_by_username(db, username)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User không tồn tại",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user

# Pydantic models
class PDFUploadRequest(BaseModel):
    filename: str
    base64_content: str

class PDFInfo(BaseModel):
    filename: str
    size: int
    upload_date: str
    file_id: str

class APIResponse(BaseModel):
    success: bool
    message: str
    data: dict = None

# ==================== AUTHENTICATION ENDPOINTS ====================
@app.post("/register", response_model=APIResponse)
async def register(user_data: UserRegister, db: AsyncSession = Depends(get_db)):
    """
    Đăng ký user mới
    """
    try:
        # Kiểm tra username đã tồn tại chưa
        existing_user = await get_user_by_username(db, user_data.username)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username đã tồn tại"
            )
        
        # Kiểm tra email đã tồn tại chưa
        existing_email = await get_user_by_email(db, user_data.email)
        if existing_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email đã được sử dụng"
            )
        
        # Hash password và tạo user mới
        hashed_password = get_password_hash(user_data.password)
        user = await create_user(
            db=db,
            username=user_data.username,
            email=user_data.email,
            hashed_password=hashed_password,
            full_name=user_data.full_name
        )
        
        return APIResponse(
            success=True,
            message="Đăng ký thành công",
            data={
                "username": user.username,
                "email": user.email
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi khi đăng ký: {str(e)}"
        )

@app.post("/login", response_model=APIResponse)
async def login(login_data: UserLogin, db: AsyncSession = Depends(get_db)):
    """
    Đăng nhập và nhận JWT token
    """
    try:
        # Kiểm tra user tồn tại
        user = await get_user_by_username(db, login_data.username)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Username hoặc password không đúng"
            )
        
        # Xác thực password
        if not verify_password(login_data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Username hoặc password không đúng"
            )
        
        # Tạo access token
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.username},
            expires_delta=access_token_expires
        )
        
        return APIResponse(
            success=True,
            message="Đăng nhập thành công",
            data={
                "access_token": access_token,
                "token_type": "bearer",
                "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60,
                "user": {
                    "username": user.username,
                    "email": user.email,
                    "full_name": user.full_name
                }
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi khi đăng nhập: {str(e)}"
        )

@app.post("/logout", response_model=APIResponse)
async def logout(current_user: User = Depends(get_current_user)):
    """
    Đăng xuất (với JWT, logout thường được xử lý ở client bằng cách xóa token)
    Endpoint này để thông báo logout thành công
    """
    return APIResponse(
        success=True,
        message="Đăng xuất thành công",
        data={"username": current_user.username}
    )

@app.get("/me", response_model=APIResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """
    Lấy thông tin user hiện tại
    """
    return APIResponse(
        success=True,
        message="Lấy thông tin user thành công",
        data={
            "username": current_user.username,
            "email": current_user.email,
            "full_name": current_user.full_name,
            "created_at": current_user.created_at.isoformat() if current_user.created_at else None
        }
    )

@app.get("/", response_model=APIResponse)
async def root():
    """API root endpoint"""
    return APIResponse(
        success=True,
        message="Welcome to PDF Management API",
        data={
            "endpoints": {
                "auth": {
                    "register": "/register",
                    "login": "/login",
                    "logout": "/logout",
                    "me": "/me"
                },
                "upload_base64": "/upload/base64",
                "upload_file": "/upload/file", 
                "list_files": "/files",
                "download": "/download/{file_id}",
                "delete": "/delete/{file_id}"
            }
        }
    )

@app.post("/upload/base64", response_model=APIResponse)
async def upload_pdf_base64(
    request: PDFUploadRequest,
    current_user: User = Depends(get_current_user)  # Yêu cầu đăng nhập
):
    """
    Upload PDF file bằng base64 string (Yêu cầu đăng nhập)
    """
    try:
        # Validate filename
        if not request.filename.endswith('.pdf'):
            raise HTTPException(status_code=400, detail="File phải có extension .pdf")
        
        # Decode base64 content
        try:
            pdf_content = base64.b64decode(request.base64_content)
        except Exception:
            raise HTTPException(status_code=400, detail="Base64 content không hợp lệ")
        
        # Generate unique file ID
        file_id = str(uuid.uuid4())
        safe_filename = f"{file_id}_{request.filename}"
        file_path = os.path.join(UPLOAD_DIR, safe_filename)
        
        # Save file
        async with aiofiles.open(file_path, 'wb') as f:
            await f.write(pdf_content)
        
        # Get file size
        file_size = len(pdf_content)
        
        return APIResponse(
            success=True,
            message=f"File {request.filename} đã được upload thành công",
            data={
                "file_id": file_id,
                "filename": request.filename,
                "size": file_size,
                "upload_date": datetime.now().isoformat()
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi upload file: {str(e)}")

@app.post("/upload/file", response_model=APIResponse)
async def upload_pdf_file(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user)  # Yêu cầu đăng nhập
):
    """
    Upload PDF file bằng multipart form (Yêu cầu đăng nhập)
    """
    try:
        # Validate file type
        if not file.filename.endswith('.pdf'):
            raise HTTPException(status_code=400, detail="File phải có extension .pdf")
        
        # Generate unique file ID
        file_id = str(uuid.uuid4())
        safe_filename = f"{file_id}_{file.filename}"
        file_path = os.path.join(UPLOAD_DIR, safe_filename)
        
        # Save file
        content = await file.read()
        async with aiofiles.open(file_path, 'wb') as f:
            await f.write(content)
        
        # Get file size
        file_size = len(content)
        
        return APIResponse(
            success=True,
            message=f"File {file.filename} đã được upload thành công",
            data={
                "file_id": file_id,
                "filename": file.filename,
                "size": file_size,
                "upload_date": datetime.now().isoformat()
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi upload file: {str(e)}")

@app.get("/files", response_model=APIResponse)
async def list_pdf_files():
    """
    Lấy danh sách tất cả PDF files trong thư mục
    """
    try:
        files = []
        
        for filename in os.listdir(UPLOAD_DIR):
            if filename.endswith('.pdf'):
                file_path = os.path.join(UPLOAD_DIR, filename)
                file_stat = os.stat(file_path)
                
                # Extract original filename and file_id
                parts = filename.split('_', 1)
                if len(parts) == 2:
                    file_id = parts[0]
                    original_filename = parts[1]
                else:
                    file_id = "unknown"
                    original_filename = filename
                
                files.append({
                    "file_id": file_id,
                    "filename": original_filename,
                    "size": file_stat.st_size,
                    "upload_date": datetime.fromtimestamp(file_stat.st_ctime).isoformat()
                })
        
        # Sort by upload date (newest first)
        files.sort(key=lambda x: x['upload_date'], reverse=True)
        
        return APIResponse(
            success=True,
            message=f"Tìm thấy {len(files)} PDF files",
            data={"files": files}
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi lấy danh sách files: {str(e)}")

@app.get("/download/{file_id}")
async def download_pdf(file_id: str):
    """
    Download PDF file bằng file_id
    """
    try:
        # Find file by file_id
        target_file = None
        for filename in os.listdir(UPLOAD_DIR):
            if filename.startswith(f"{file_id}_") and filename.endswith('.pdf'):
                target_file = filename
                break
        
        if not target_file:
            raise HTTPException(status_code=404, detail="File không tồn tại")
        
        file_path = os.path.join(UPLOAD_DIR, target_file)
        
        # Extract original filename
        original_filename = target_file.split('_', 1)[1]
        
        return FileResponse(
            path=file_path,
            filename=original_filename,
            media_type='application/pdf'
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi download file: {str(e)}")

@app.delete("/delete/{file_id}", response_model=APIResponse)
async def delete_pdf(
    file_id: str,
    current_user: User = Depends(get_current_user)  # Yêu cầu đăng nhập
):
    """
    Xóa PDF file bằng file_id (Yêu cầu đăng nhập)
    """
    try:
        # Find file by file_id
        target_file = None
        for filename in os.listdir(UPLOAD_DIR):
            if filename.startswith(f"{file_id}_") and filename.endswith('.pdf'):
                target_file = filename
                break
        
        if not target_file:
            raise HTTPException(status_code=404, detail="File không tồn tại")
        
        file_path = os.path.join(UPLOAD_DIR, target_file)
        os.remove(file_path)
        
        return APIResponse(
            success=True,
            message=f"File đã được xóa thành công",
            data={"file_id": file_id}
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi xóa file: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
