from app.services.retrieval_service import retrieve_relevant_chunks
from app.services.ai_service import generate_document_answer


async def answer_document_question(question: str, document_id: str):
    chunks = await retrieve_relevant_chunks(
        question=question,
        document_id=document_id,
        top_k=3
    )

    if not chunks:
        return {
            "question": question,
            "answer": "No relevant information was found in this document.",
            "sources": []
        }

    context_parts = []

    for index, chunk in enumerate(chunks, start=1):
        context_parts.append(
            f"[Source {index} | Page {chunk['page_number']}]\n"
            f"{chunk['text']}"
        )

    context = "\n\n".join(context_parts)

    answer = await generate_document_answer(
        question=question,
        context=context
    )

    sources = [
        {
            "source_id": index,
            "page_number": chunk["page_number"],
            "text": chunk["text"]
        }
        for index, chunk in enumerate(chunks, start=1)
    ]

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }
