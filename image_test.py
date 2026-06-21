import os
from dotenv import load_dotenv
import google.generativeai as genai
from PIL import Image

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

img = Image.open("images/sample/case_001/img_1.jpg")

response = model.generate_content([
    "Describe the visible damage in this image. Mention object, damaged part, issue type, and severity.",
    img
])

print(response.text)