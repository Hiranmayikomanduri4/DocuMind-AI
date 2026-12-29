from app.services.embedding_service import generate_embedding
from app.services.vector_service import search_chunks


async def retrieve_relevant_chunks(
    question: str,
    document_id: str,
    top_k: int = 3
):
    if not question.strip():
        raise ValueError("Question cannot be empty")

    if top_k < 1:
        raise ValueError("top_k must be at least 1")

    # 1. Convert the question into an embedding
    query_embedding = await generate_embedding(question)

    # 2. Search Supabase for similar document chunks
    results = search_chunks(
        query_embedding=query_embedding,
        document_id=document_id,
        n_results=top_k
    )

    return results
