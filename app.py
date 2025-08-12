import streamlit as st
import requests
import pandas as pd

st.title("Document Entity Extraction")
uploaded_file = st.file_uploader("Upload your file", type=["pdf", "docx", "txt"])

if uploaded_file:
    files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
    response = requests.post("http://localhost:8000/extract", files=files)
    if response.status_code == 200:
        markdown_table = response.json().get("markdown", "")
        st.markdown(markdown_table)
    else:
        st.error("Failed to process the file.")
