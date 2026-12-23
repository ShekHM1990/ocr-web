import base64
from pathlib import Path
from fastapi import FastAPI, File, Form, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from ollama import chat
from schemas import SCHEMA_MAP

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# 模型名按实际拉取的 Qwen4 标签调整，如 qwen4 或 qwen4:latest
MODEL = "qwen4"

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/ocr")
async def ocr_document(
    file: UploadFile = File(...),
    doc_type: str = Form(...),
):
    schema_cls = SCHEMA_MAP.get(doc_type)
    if not schema_cls:
        return {"error": f"Unsupported doc_type: {doc_type}"}

    # 读取图片并转 base64（Ollama REST API 要求）
    raw = await file.read()
    img_b64 = base64.b64encode(raw).decode()

    # 构造提示词：明确要求提取字段，配合 format 强制 JSON Schema
    prompt = (
        f"Extract all fields from this {doc_type.replace('_', ' ')} image. "
        f"Return valid JSON matching the schema exactly. "
        f"If a field is not visible, set it to null or empty."
    )

    response = chat(
        model=MODEL,
        messages=[{
            "role": "user",
            "content": prompt,
            "images": [img_b64],
        }],
        format=schema_cls.model_json_schema(),  # 结构化输出约束[citation:7]
        options={"temperature": 0},              # 降低随机性
    )

    return {"result": response.message.content}