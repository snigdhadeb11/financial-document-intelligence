# Financial Document Intelligence System

An AI-powered financial document analysis system under
development using Python and Retrieval-Augmented Generation (RAG).

## Project Objective

Enable users to search, extract and query information from
financial reports using natural language.

## Implemented Features

- PDF document ingestion using PyMuPDF
- Multi-page text extraction
- Case-insensitive keyword search
- Page-level source references
- Configurable line-based text chunking
- Page metadata preservation during chunking
- Configurable overlapping text chunking
- Multi-keyword chunk-based retrieval
- Comparison of overlapping and non-overlapping retrieval

## Upcoming Features

- Token-aware text chunking
- Semantic embeddings
- FAISS vector search
- Retrieval-Augmented Generation
- Financial document classification
- FastAPI backend
- RAGAS evaluation

## Current Technologies

- Python
- PyMuPDF

## Installation (Windows)

Create a virtual environment.

```powershell
py -m venv .venv
```

Install dependencies.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Generate the fictional practice PDF.

```powershell
.\.venv\Scripts\python.exe pdf_demo.py
```

Search the document.

```powershell
.\.venv\Scripts\python.exe search_pdf.py
```

## Project Status

Under active development.