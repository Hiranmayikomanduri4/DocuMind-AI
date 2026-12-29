import uuid

from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import create_chunks
from app.services.embedding_service import generate_embedding
from app.services.vector_service import store_chunks
from app.services.document_registry import save_document


async def process_document(file_path: str, filename: str):
    # 1. Extract text from PDF
    pages = extract_text_from_pdf(file_path)

    if not pages:
        raise ValueError("No readable text found in this PDF")

    # 2. Divide extracted text into chunks
    chunks = create_chunks(pages)

    if not chunks:
        raise ValueError("No text chunks could be created")

    # 3. Generate embeddings
    embeddings = []

    for chunk in chunks:
        vector = await generate_embedding(chunk["text"])
        embeddings.append(vector)

    # 4. Create document record before storing chunks
    document_id = str(uuid.uuid4())

    save_document({
        "document_id": document_id,
        "filename": filename,
        "total_pages": len(pages),
        "total_chunks": len(chunks)
    })

    # 5. Store chunks and embeddings
    stored_count = store_chunks(
        chunks=chunks,
        embeddings=embeddings,
        document_id=document_id
    )

    return {
        "document_id": document_id,
        "total_pages": len(pages),
        "total_chunks": stored_count
    }
