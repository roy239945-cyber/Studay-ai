from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from pathlib import Path
from pypdf import PdfReader
import os
import shutil

app = FastAPI(title="JARVIS AI Study Assistant")

BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

@app.get("/")
def home():
    return FileResponse(BASE_DIR / "index.html")

@app.get("/health")
def health():
    return {"status": "JARVIS is running"}

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        return {"error": "Only PDF files are allowed"}

    safe_name = os.path.basename(file.filename)
    file_path = UPLOAD_DIR / safe_name

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        reader = PdfReader(str(file_path))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        return {
            "message": "PDF uploaded successfully!",
            "filename": safe_name,
            "pages": len(reader.pages),
            "text_preview": text[:1500]
        }
    except Exception as e:
        file_path.unlink(missing_ok=True)
        return {"error": f"Could not read PDF: {str(e)}"}
        
