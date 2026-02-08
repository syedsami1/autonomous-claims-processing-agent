import os
import json
from src.text_extractor import extract_text
from src.field_extractor import extract_fields
from src.validator import validate
from src.router import route_claim

DATA_FOLDER = "data/fnol_documents"

def process_documents():
    for filename in os.listdir(DATA_FOLDER):
        file_path = os.path.join(DATA_FOLDER, filename)
        text = extract_text(file_path)

        fields = extract_fields(text)
        missing = validate(fields)
        route, reasoning = route_claim(fields, missing)

        output = {
            "extractedFields": fields,
            "missingFields": missing,
            "recommendedRoute": route,
            "reasoning": reasoning
        }

        print(f"\n--- Result for {filename} ---")
        print(json.dumps(output, indent=2))


if __name__ == "__main__":
    process_documents()
