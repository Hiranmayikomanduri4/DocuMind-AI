from app.services.supabase_service import supabase


def store_chunks(chunks, embeddings, document_id):
    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings must have equal lengths")

    if not chunks:
        return 0

    rows = [
        {
            "document_id": document_id,
            "text": chunk["text"],
            "page_number": chunk["page_number"],
            "embedding": embedding
        }
        for chunk, embedding in zip(chunks, embeddings)
    ]

    supabase.table("document_chunks").insert(rows).execute()

    return len(rows)


def search_chunks(query_embedding, document_id, n_results=3):
    response = supabase.rpc(
        "match_document_chunks",
        {
            "query_embedding": query_embedding,
            "match_document_id": document_id,
            "match_count": n_results
        }
    ).execute()

    return response.data or []


def delete_document_chunks(document_id):
    response = (
        supabase.table("document_chunks")
        .delete()
        .eq("document_id", document_id)
        .execute()
    )

    return len(response.data or [])
