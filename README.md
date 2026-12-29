# DocuMind AI � Intelligent Document Assistant

An AI-powered PDF assistant that lets users upload documents and ask questions in natural language. Built using Retrieval-Augmented Generation (RAG), Gemini AI, and Supabase vector search.

## Live Demo

- **Frontend:** [Open DocuMind AI](https://docu-mind-ai-green.vercel.app)
- **Backend API:** [Backend](https://documind-ai-63p7.onrender.com)
- **API Documentation:** [View API Docs](https://documind-ai-63p7.onrender.com/docs)
## Screenshots

### Home
![DocuMind AI Home](assets/home.png)

### Document Library
![Document Library](assets/library.png)

### AI Answers with Sources
![AI Answers](assets/answers.png)

## Features

- Upload and process PDF documents
- Extract text and page numbers using PyMuPDF
- Intelligent text chunking
- Generate embeddings using Gemini
- Store document vectors in Supabase with pgvector
- Semantic similarity search
- Document-grounded AI question answering
- Page-level source references
- Document library and deletion
- Cloud deployment

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite |
| Backend | Python, FastAPI |
| LLM | Google Gemini 3.5 Flash Lite |
| Embeddings | Gemini Embedding 001 |
| Database | Supabase PostgreSQL |
| Vector Search | pgvector |
| PDF Processing | PyMuPDF |
| Frontend Hosting | Vercel |
| Backend Hosting | Render |

## Architecture

```text
             USER
               |
               v
        REACT FRONTEND
            VERCEL
               |
               v
         FASTAPI BACKEND
            RENDER
               |
         PDF UPLOAD
               |
               v
        PDF TEXT EXTRACTION
               |
               v
          TEXT CHUNKING
               |
               v
       GEMINI EMBEDDINGS
               |
               v
       SUPABASE + PGVECTOR
               |
        USER QUESTION
               |
               v
       QUERY EMBEDDING
               |
               v
        VECTOR SEARCH
               |
               v
       RELEVANT CHUNKS
               |
               v
       GEMINI GENERATION
               |
               v
       ANSWER + PAGE SOURCES
               |
               v
         REACT FRONTEND
```

## How RAG Works

1. The user uploads a PDF.
2. PyMuPDF extracts text and page information.
3. The backend divides the text into chunks.
4. Gemini generates embeddings for each chunk.
5. Supabase stores the chunks and their vectors.
6. The user's question is converted into an embedding.
7. pgvector retrieves the most relevant chunks.
8. Gemini generates an answer using the retrieved document context.
9. The frontend displays the answer and source page references.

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
|   |-- package.json
|
|-- assets/
|   |-- home.png
|   |-- library.png
|   |-- answers.png
|
|-- .gitignore
|-- README.md
```

## Run Locally

### Prerequisites

- Python 3.13+
- Node.js and npm
- Supabase account
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/Hiranmayikomanduri4/DocuMind-AI.git
cd DocuMind-AI
```

### 2. Configure backend

Create a virtual environment:

```powershell
python -m venv .venv
& ".venv\Scripts\Activate.ps1"
```

Install dependencies:

```powershell
cd backend
pip install -r requirements.txt
```

Create `backend/.env`:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_SECRET_KEY=your_supabase_secret_key
GEMINI_API_KEY=your_gemini_api_key
FRONTEND_URL=http://localhost:5173
```

Never commit your `.env` file or expose secret keys.

### 3. Start backend

From the backend directory:

```powershell
uvicorn app.main:app --reload
```

Backend: http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs

### 4. Configure frontend

Create `frontend/.env`:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Install dependencies and start:

```powershell
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome |
| GET | `/health` | Health check |
| POST | `/documents/upload` | Upload PDF |
| GET | `/documents/` | List documents |
| DELETE | `/documents/{document_id}` | Delete document |
| POST | `/ask/` | Ask questions about a document |

## Current Limitations

- Supports text-based PDFs; scanned PDFs requiring OCR are not supported.
- Answer quality depends on document quality and retrieval relevance.
- Gemini API usage is subject to applicable quotas and limits.
- Free hosting services may experience cold starts.
- Avoid uploading confidential documents to services whose data-handling terms you have not reviewed.

## Future Improvements

- OCR support for scanned PDFs
- Improved citation validation
- Chat history
- Streaming responses
- Multi-document question answering
- User authentication
- Document preview

## Author

Developed as a portfolio project demonstrating skills in Python, FastAPI, React, Generative AI, vector databases, cloud deployment, and Retrieval-Augmented Generation.

---

**DocuMind AI � Making document understanding faster with AI.**
