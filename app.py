from invoice_extractor import extract_invoice_with_openai
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import pdfplumber
import pandas as pd
import os


app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
OUTPUT_FILE = "output/invoice_data.xlsx"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

def extract_text_from_pdf(file_path):
    with pdfplumber.open(file_path) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

@app.post("/upload")
async def upload_invoice(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    text = extract_text_from_pdf(file_path)
    try:
        extracted_data = extract_invoice_with_openai(text)
        df = pd.DataFrame([extracted_data])
        df.to_excel(OUTPUT_FILE, index=False)
        return FileResponse(OUTPUT_FILE, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", filename="invoice_data.xlsx")
    except Exception as e:
        return {"error": str(e)}

@app.get("/")
def read_root():
    return {"dev": "codewithmurugan"}
