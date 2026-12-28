import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="documind_documents",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks, embeddings, document_id):
    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings must have equal lengths")

    if not chunks:
        return 0

    ids = [
        f"{document_id}_chunk_{i}"
        for i in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=[chunk["text"] for chunk in chunks],
        embeddings=embeddings,
        metadatas=[
            {
                "document_id": document_id,
                "page_number": chunk["page_number"]
            }
            for chunk in chunks
        ]
    )

    return len(chunks)


def search_chunks(query_embedding, document_id, n_results=3):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where={"document_id": document_id}
    )

    matches = []

    if not results["ids"] or not results["ids"][0]:
        return matches

    for i in range(len(results["ids"][0])):
        matches.append({
            "text": results["documents"][0][i],
            "page_number": results["metadatas"][0][i]["page_number"],
            "distance": results["distances"][0][i]
        })

    return matches


def delete_document_chunks(document_id):
    collection.delete(
        where={"document_id": document_id}
    )
