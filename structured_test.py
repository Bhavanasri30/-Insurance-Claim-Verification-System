import os
import json
from PIL import Image
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

img = Image.open("images/sample/case_001/img_1.jpg")

prompt = """
Analyze this insurance claim image.

Return ONLY valid JSON.

{
  "issue_type":"",
  "object_part":"",
  "severity":"",
  "valid_image": true,
  "reason":""
}

Allowed severity:
low, medium, high, unknown

Allowed issue_type:
dent, crack, scratch, broken_part, water_damage, stain, other
"""

response = model.generate_content([prompt, img])

print(response.text)