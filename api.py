from fastapi import FastAPI, File, UploadFile
import pandas as pd
import shutil
from pathlib import Path
from zero_shot_ner import extract_entities_from_chunks

app = FastAPI()

@app.post("/extract")
async def extract_entities(file: UploadFile = File(...)):
    temp_path = Path(f"uploaded-data/temp_{file.filename}")
    with temp_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = extract_entities_from_chunks(str(temp_path))
    filtered_entities = [
        e for e in result["entities"]
        if e.get("confidence", 0) > 0.5
    ]
    df = pd.DataFrame(filtered_entities)
    return {"markdown": df.to_markdown(index=False)}
