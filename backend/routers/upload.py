import os
import uuid
from fastapi import APIRouter, UploadFile, File
from starlette.responses import JSONResponse

router = APIRouter(prefix="/api/upload", tags=["upload"])

# 上传文件保存目录
UPLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# 支持的图片格式
ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}


@router.post("/image")
async def upload_image(file: UploadFile = File(...)):
    """上传图片，返回网络访问URL"""
    
    # 检查文件格式
    filename = file.filename or "image.jpg"
    ext = os.path.splitext(filename)[1].lower()
    
    if ext not in ALLOWED_EXTENSIONS:
        return JSONResponse({"code": 400, "message": "不支持的图片格式"})
    
    # 生成唯一文件名
    unique_filename = f"{uuid.uuid4().hex}{ext}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)
    
    # 保存文件（同步方式）
    content = await file.read()
    with open(file_path, 'wb') as f:
        f.write(content)
    
    # 返回网络 URL
    image_url = f"http://localhost:8000/uploads/{unique_filename}"
    
    return JSONResponse({
        "code": 200,
        "url": image_url,
        "filename": unique_filename
    })
