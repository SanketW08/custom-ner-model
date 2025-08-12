import openai
import json
import os
import requests
from dotenv import load_dotenv
from pathlib import Path
import pandas as pd
from utils import ReadFileContent,entities_to_extract
load_dotenv() 


ollama_url = os.getenv('OLLAMA_URL')
model_name = os.getenv('MODEL_NAME')

def extract_entities(path):
    reader = ReadFileContent()

    file_content = reader.read_content(path)

    if file_content:
        prompt = f"""
        You are an expert AI assistant tasked with extracting structured information from a Financial document.
        Your goal is to identify and extract entities based on the schema provided below.

        **Entity Schema:**
        {json.dumps(entities_to_extract, indent=2)}

        **Instructions:**
        1. Analyze the user-provided text.
        2. Extract all entities that match the schema.
        3. For each extracted entity, provide the text, its corresponding entity type, and a confidence score.
        4. If an entity appears multiple times, extract all instances.
        5. If an entity is not present, leave it blank.
        6. Format your output as a valid JSON object containing a single key "entities", which is a list of objects. 
        Each object in the list should have keys: "text", "label", "confidence".

        **Document to Analyze:**
        ---
        {file_content}
        ---

        **JSON Output:**
        """

        payload = {
            "model": model_name,
            "messages": [
                {"role": "system", "content": "You are a helpful assistant designed to output JSON."},
                {"role": "user", "content": prompt}
            ],
            "stream": False  # set True if you want streaming
        }

        response = requests.post(ollama_url, json=payload)
        result_json = response.json()["message"]["content"]
        breakpoint()
        extracted_data = json.loads(result_json)
        print(json.dumps(extracted_data, indent=2))

def process_chunk(chunk_text):
    prompt = f"""
        You are an expert AI assistant tasked with extracting structured information from a Financial document.
        Your goal is to identify and extract entities based on the schema provided below.

        **Entity Schema:**
        {json.dumps(entities_to_extract, indent=2)}

        **Instructions:**
        1. Analyze the chunk of document provided.
        2. Extract all entities that match the schema.
        3. For each extracted entity, provide the exact entity, its corresponding entity type, and a confidence score.
        4. If an entity is not present, leave it blank. Since we are processing chunks of document we may see the entity in next chunk.
        6. Format your output as a valid JSON object containing a single key "entities", which is a list of objects. 
           Each object in the list should have keys: "entity", "label", "confidence".

        **Document CHUNK to Analyze:**
        ---
        {chunk_text}
        ---

        **JSON Output:**
        """
    payload = {
        "model": model_name,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant designed to output JSON."},
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }
    try:
        resp = requests.post(ollama_url, json=payload, timeout=120)
        resp.raise_for_status()
        content = resp.json().get("message", {}).get("content", "{}")
        return json.loads(content)
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Ollama API request failed: {e}")
    except json.JSONDecodeError:
        print("[ERROR] Failed to parse model response as JSON.")
    return {"entities": []}


def extract_entities_from_chunks(path,chunk_size=10000,):

    reader = ReadFileContent()

    file_content = reader.read_content(path)

    chunks = [file_content[i:i+chunk_size] for i in range(0, len(file_content), chunk_size)]

    all_entities = []
    for idx, chunk in enumerate(chunks, start=1):
        print(f"[INFO] Processing chunk {idx}/{len(chunks)}...")
        result = process_chunk(chunk)
        all_entities.extend(result.get("entities", []))

    final_result = {"entities": all_entities}
    return final_result




if __name__ == "__main__":
    path = 'ADOR - Data/BankABC_TermSheet_Template.pdf'
    # path = 'ADOR - Data/ZF4894_ALV_07Aug2026_physical.docx'
    # path = 'ADOR - Data/FR001400QV82_AVMAFC_30Jun2028.txt'
    # extract_entities(path)
    result = extract_entities_from_chunks(path)
    

    filtered_entities = [
        e for e in result["entities"]
        if e.get("confidence", 0) > 0.5
    ]

    df = pd.DataFrame(filtered_entities)

    print(df)