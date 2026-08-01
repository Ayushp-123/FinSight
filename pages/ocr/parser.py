import json
import re
import google.generativeai as genai

# Configure Gemini
genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")


def parse_receipt(text):

    prompt = f"""
You are an expert financial receipt parser.

Your job is to extract structured information from receipt text.

Extract the following fields:

- merchant
- amount (numeric only)
- date (YYYY-MM-DD if possible)
- category
- description

Rules:

1. Return ONLY valid JSON.
2. Do NOT wrap the response inside ```json.
3. If any field is missing return null.
4. amount must be a number.
5. category should be one of:

Food
Shopping
Transport
Bills
Entertainment
Healthcare
Education
Travel
Other

Receipt Text:

{text}
"""

    response = model.generate_content(prompt)

    response_text = response.text.strip()

    # Remove markdown if Gemini returns it
    response_text = re.sub(r"^```json", "", response_text)
    response_text = re.sub(r"```$", "", response_text)
    response_text = response_text.strip()

    return json.loads(response_text)