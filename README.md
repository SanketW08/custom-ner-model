## Setup

## Environment Variables Setup

1. Copy the `.env.template` file to create your own `.env` file:
   ```bash
   cp .env.template .env
   ```
2.Open the .env file and fill in the required values:

OLLAMA_URL=<your_local_or_remote_ollama_url>
MODEL_NAME=<your_model_name>

```bash
python3 -m venv venv
```
```bash
source venv/bin/activate 
```
```bash
pip install -r requirements.txt
```
```bash
uvicorn api:app --reload --port 8000
```
```bash
streamlit run app.py
```
### Usage
- Start the API server.

- Open the Streamlit app in your browser.

- Upload a document (PDF, DOCX, TXT).

- View extracted entities as a markdown table.

### For finetuning a spaCy base model for NER

- Download the base model

```bash
python -m spacy download en_core_web_sm
```

- Add training example in train_ner_model.py 

- start training the model and test it.