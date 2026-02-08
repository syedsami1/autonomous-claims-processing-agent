from fastapi import FastAPI, UploadFile, File
import tempfile
import os
from src.text_extractor import extract_text
from src.field_extractor import extract_fields
from src.validator import validate
from src.router import route_claim

app = FastAPI(title="Autonomous Insurance Claims Processing Agent")

@app.get("/")
def health_check():
    return {"status": "Insurance Claims Agent Running"}

@app.post("/process-claim/")
async def process_claim(file: UploadFile = File(...)):

    # Preserve original file extension
    suffix = os.path.splitext(file.filename)[1]

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
        content = await file.read()
        temp_file.write(content)
        temp_path = temp_file.name

    text = extract_text(temp_path)
    fields = extract_fields(text)
    missing = validate(fields)
    route, reasoning = route_claim(fields, missing)

    return {
        "extractedFields": fields,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reasoning
    }
