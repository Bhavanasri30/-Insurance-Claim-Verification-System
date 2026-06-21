import os
import json
import pandas as pd
from PIL import Image
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

claims = pd.read_csv("claims.csv")

results = []

for index, row in claims.iloc[21:].iterrows():

    try:
        image_path = row["image_paths"].split(";")[0]
        claim_text = row["user_claim"]

        img = Image.open(image_path)

        prompt = f"""
You are an insurance claim assistant.

User Claim:
{claim_text}

Analyze the image.

Return ONLY JSON.

{{
  "issue_type":"",
  "object_part":"",
  "severity":"",
  "valid_image": true,
  "claim_status":"",
  "reason":""
}}

Rules:
- severity = low, medium, high, unknown
- claim_status = supported, contradicted, not_enough_information
- issue_type = dent, crack, scratch, broken_part, water_damage, stain, other

Return JSON only.
"""

        response = model.generate_content([prompt, img])

        text = response.text.strip()

        # Remove markdown code blocks if Gemini adds them
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        # Find JSON block
        start = text.find("{")
        end = text.rfind("}") + 1

        if start != -1 and end != -1:
            text = text[start:end]

        data = json.loads(text)

        results.append({
            "user_id": row["user_id"],
            "issue_type": data.get("issue_type", ""),
            "object_part": data.get("object_part", ""),
            "severity": data.get("severity", "unknown"),
            "valid_image": data.get("valid_image", True),
            "claim_status": data.get(
                "claim_status",
                "not_enough_information"
            ),
            "claim_status_justification": data.get("reason", "")
        })

        print(f"Done {index + 1}")

    except Exception as e:

        print(f"Error in row {index + 1}: {e}")

        results.append({
            "user_id": row["user_id"],
            "issue_type": "",
            "object_part": "",
            "severity": "unknown",
            "valid_image": False,
            "claim_status": "not_enough_information",
            "claim_status_justification": str(e)
        })

output = pd.DataFrame(results)

output.to_csv("output_generated.csv", index=False)

print("\nFinished!")
print("Saved: output_generated.csv")