# DocuMind AI – Intelligent Document Assistant

An AI-powered document assistant that allows users to upload PDF documents and ask questions using natural language. It uses Retrieval-Augmented Generation (RAG) to generate answers grounded in document content.

## Problem Statement

Reading and searching through large PDF documents is time-consuming. Traditional keyword search often fails to understand the context of a question, while general-purpose AI models may generate answers that are not supported by the source document.

## Solution

DocuMind AI solves this problem using a RAG pipeline:

1. Upload a PDF document.
2. Extract text and page information.
3. Split the extracted text into smaller chunks.
4. Generate vector embeddings for each chunk.
5. Store embeddings in ChromaDB.
6. Retrieve relevant chunks when a user asks a question.
7. Pass the retrieved context to a local LLM.
8. Generate an answer with document source information.

## Features

- PDF document upload
- Automatic PDF text extraction
- Text chunking with overlap
- Semantic search using embeddings
- Retrieval-Augmented Generation (RAG)
- Document-grounded question answering
- Source page references
- Document library
- Document selection
- Document deletion
- Local AI model integration

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite |
| Backend | Python, FastAPI |
| LLM | Ollama – Qwen 2.5 1.5B |
| Embeddings | Ollama – nomic-embed-text |
| Vector Database | ChromaDB |
| PDF Processing | PyMuPDF |
| API Communication | REST API |
| Version Control | Git |

## Architecture

```text
             USER
               |
               v
        REACT FRONTEND
               |
               v
         FASTAPI BACKEND
               |
        PDF UPLOAD / QUERY
               |
               v
         PDF EXTRACTION
               |
               v
          TEXT CHUNKING
               |
               v
        EMBEDDING GENERATION
               |
               v
            CHROMADB
               |
        USER QUESTION
               |
               v
        QUERY EMBEDDING
               |
               v
       SEMANTIC RETRIEVAL
               |
               v
       RETRIEVED CONTEXT
               |
               v
         OLLAMA LLM
               |
               v
       GROUNDED ANSWER
               |
               v
         REACT FRONTEND
```

## Project Structure

```text
DocuMind-AI/
|
|-- backend/
|   |-- app/
|   |   |-- routes/
|   |   |-- services/
|   |   |-- main.py
|   |-- requirements.txt
|
|-- frontend/
|   |-- src/
|   |   |-- services/
|   |   |-- App.jsx
|   |   |-- App.css
|   |   |-- index.css
|   |-- package.json
|
|-- .gitignore
|-- README.md
```

## Prerequisites

Install the following before running the project:

- Python 3.13+
- Node.js and npm
- Ollama
- Git

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd DocuMind-AI
```

### 2. Set up the Python environment

```powershell
python -m venv .venv
& ".venv\Scripts\Activate.ps1"
```

### 3. Install backend dependencies

```powershell
cd backend
pip install -r requirements.txt
```

### 4. Download the Ollama models

Install Ollama and run:

```bash
ollama pull qwen2.5:1.5b
ollama pull nomic-embed-text
```

Make sure the Ollama service is running.

### 5. Start the backend

From the backend directory:

```bash
uvicorn app.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### 6. Start the frontend

Open another terminal:

```powershell
cd frontend
npm install
npm run dev
```

Frontend URL:

http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome |
| GET | `/health` | Health check |
| POST | `/chat/` | General AI chat |
| POST | `/documents/upload` | Upload PDF |
| GET | `/documents/` | List documents |
| DELETE | `/documents/{document_id}` | Delete document |
| POST | `/ask/` | Ask questions about a document |

## How RAG Works

RAG combines information retrieval with language generation.

Instead of asking the language model to answer using only its internal knowledge, DocuMind AI retrieves relevant information from the uploaded PDF and supplies it as context.

This helps produce answers that are grounded in the document.

## Current Limitations

- Only text-based PDFs are supported.
- Scanned PDFs requiring OCR are not currently supported.
- The AI model runs locally through Ollama.
- Answer accuracy depends on document quality and retrieval relevance.
- Source snippets are provided, but generated citations should be independently verified.

## Future Improvements

- OCR support for scanned PDFs
- Improved source citation validation
- Chat history
- Streaming AI responses
- Support for multiple document querying
- Document preview
- Authentication and user management
- Docker-based deployment

## Author

Developed as a portfolio project to demonstrate practical skills in Python backend development, React, LLM integration, vector databases, and Retrieval-Augmented Generation.

---

**DocuMind AI – Making document understanding faster with AI.**
