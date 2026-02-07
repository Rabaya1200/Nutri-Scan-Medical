import easyocr

# Load the OCR reader into memory (downloads weights on first use)
reader = easyocr.Reader(['en'])

def scan_label(image_path):
    # OCR reads the text from the image
    results = reader.readtext(image_path)
    full_text = " ".join([res[1] for res in results]).lower()

    # Database for medical safety checks
    safety_data = {
        "aspirin": "⚠️ Warning: Do not take with Ibuprofen.",
        "statin": "⚠️ Warning: Avoid Grapefruit juice while on this med.",
        "dairy": "ℹ️ Note: Dairy can reduce this antibiotic's strength."
    }

    found_risks = [v for k, v in safety_data.items() if k in full_text]
    return full_text, found_risks