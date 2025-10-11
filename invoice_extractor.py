from openai import OpenAI
import os
import json
from dotenv import load_dotenv
load_dotenv()


api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(
    api_key=api_key
)
def extract_invoice_with_openai(text):
    """You can extract more data by modifying the prompt according to your needs."""
    prompt = f"""
    Extract the following fields from the invoice text:
    1. Invoice Number
    2. Date
    3. Vendor
    4. Total Amount
    Return the result as JSON.
    **Extract invoice details from this text and return ONLY valid JSON without any markdown or backticks.**
    Invoice Text:
    {text}
    """
    response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}],
    max_tokens=300,
    )

    print(response.choices[0].message.content)

    result_text = response.choices[0].message.content.strip()

    try:
        return json.loads(result_text)  # Convert JSON string to dict
    except json.JSONDecodeError:
        raise ValueError(f"Failed to parse JSON: {result_text}")
