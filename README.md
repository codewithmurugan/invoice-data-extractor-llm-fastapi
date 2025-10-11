# invoice-data-extractor-llm-fastapi
🧾 Project #1 — Invoice/PDF Data Extractor (Python Automation)
🎯 Goal

Automatically extract structured data (like invoice number, date, amount, tax, vendor name, etc.) from PDF invoices using FastAPI, OpenAI (free LLM API key), and Python automation — then save results into an Excel/CSV file.
**###front**
<img width="963" height="683" alt="PDF Invoice Processor - Google Chrome 10_11_2025 7_04_47 PM" src="https://github.com/user-attachments/assets/8af84ac7-6941-4dd7-9664-b64c0b0af72a" />
**###Excel ouput**
<img width="1920" height="1020" alt="processed_invoice - Excel 10_11_2025 7_25_10 PM" src="https://github.com/user-attachments/assets/0eef17ff-fce8-49d7-80ed-ebe3f90aabbc" />

🚀 Features

✅ Upload PDF invoice through API
✅ Extract key fields using LLM (OpenAI API)
✅ Convert and save structured data to Excel/CSV
✅ Built with FastAPI + Pandas + pdfplumber
✅ Easily extensible for SaaS, freelance, or job demos

🗂️ Folder Structure
invoice-extractor/
│
├── main.py                  # FastAPI entry point
├── invoice_extractor.py     # Core logic for LLM-based invoice data extraction
├── requirements.txt         # Project dependencies
├── .env                     # Environment variables (e.g., OPENAI_API_KEY)
├── sample_invoices/         # Example PDFs (optional)
├── extracted_data/          # Output Excel/CSV files
└── README.md                # Project documentation

⚙️ Installation

Clone the repository

git clone https://github.com/codewithmurugan/invoice-data-extractor-llm-fastapi.git
cd invoice-extractor


Create a virtual environment

python -m venv venv
source venv/bin/activate  # For Windows: venv\Scripts\activate


Install dependencies

pip install -r requirements.txt

🔑 Environment Variables

Create a .env file in the root directory with:

OPENAI_API_KEY=your_openai_api_key


You can use OpenAI’s free-tier key (from https://platform.openai.com
).

🧠 How It Works

PDF is uploaded to FastAPI endpoint /extract-invoice

pdfplumber extracts raw text

Text is sent to OpenAI LLM via invoice_extractor.py (extract_invoice_with_openai)

LLM returns structured JSON

Data is saved to Excel or CSV via pandas

▶️ Run the App

Start FastAPI server:

uvicorn main:app --reload


Then open in browser:

👉 http://127.0.0.1:8000/docs

You’ll see the Swagger UI — upload a PDF and get extracted data instantly.

📊 Example Output
invoice_no	date	vendor	total_amount	tax_amount
INV-1023	2025-10-10	ABC Pvt. Ltd.	₹12,350.00	₹1,235.00

Output is saved to:

extracted_data/invoice_data.xlsx

📦 Dependencies
dotenv>=0.9.9
fastapi>=0.118.3
openai>=2.3.0
openpyxl>=3.1.5
pandas>=2.3.3
pdfplumber>=0.11.7
python-multipart>=0.0.20
uvicorn>=0.37.0

💡 Future Improvements

Multi-invoice batch extraction

Vendor-specific invoice templates

Integration with SaaS dashboards

Auto-email parsing for invoices

🧑‍💻 Author

Dev — Python & FastAPI Developer

Building AI + Automation projects for job portfolios, freelancing, and SaaS use cases.
