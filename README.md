# Insurance Claim Verification System

## Project Overview

This project is a multimodal insurance claim verification system built using Python and Google Gemini Vision.

The system analyzes insurance claims by combining:

* Claim descriptions
* Uploaded claim images
* User claim history

It generates structured outputs that help verify whether a claim is supported by visual evidence.

---

## Features

* Image-based damage analysis
* Damage type detection
* Object part identification
* Severity estimation
* Claim status generation
* Risk assessment using user history
* CSV output generation

---

## Technologies Used

* Python
* Pandas
* Google Gemini Vision API
* Pillow (PIL)
* Python Dotenv

---

## Workflow

Claims CSV
+
Images
+
User History

↓

Gemini Vision Analysis

↓

Damage Detection

↓

Severity Assessment

↓

Claim Verification

↓

Output CSV Generation

---

## Output Fields

* issue_type
* object_part
* severity
* valid_image
* claim_status
* claim_status_justification

---

## Project Structure

Insurance-Claim-Verification-System

* src/

  * main.py
* output/

  * output.csv
* images/
* README.md
* requirements.txt
* .gitignore

---

## Future Improvements

* Better evidence validation
* Confidence scoring
* Advanced fraud detection
* Improved claim verification rules

---

## Author

Bhavanasri Kona
