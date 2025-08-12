1. **File Upload via API**
   - The API (`api.py`) has an `/extract` endpoint.
   - A file (PDF, DOCX, TXT) is sent using a POST request with .
   - The server saves the uploaded file temporarily.

2. **Reading the Document**
   - The file path is passed to a processing function.
   - The function reads the content based on file type

3. **Preparing the Prompt**
   - The extracted text is added into a predefined prompt.
   - The prompt includes the entity schema from `utils.py` file

4. **Calling the Local llm Model**
   - The prompt is sent to a locally running llm model through the Ollama API.
   - The model runs a zero-shot entity extraction and returns a JSON response.

5. **Filtering Entities**
   - Only entities with `confidence > 0.5` are kept.

6. **Return Results**
   - Results are sent as mardown string to display on the UI.