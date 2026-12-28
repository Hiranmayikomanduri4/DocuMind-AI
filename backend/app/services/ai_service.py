import httpx

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:1.5b"


async def generate_answer(question: str) -> str:
    return await generate_response([
        {
            "role": "system",
            "content": "You are DocuMind AI, a helpful AI assistant."
        },
        {
            "role": "user",
            "content": question
        }
    ])


async def generate_document_answer(question: str, context: str) -> str:
    system_prompt = """
You are DocuMind AI, a document-grounded assistant.

Rules:
1. Answer ONLY using the supplied document context.
2. Do not use outside knowledge.
3. Do not add facts that are not explicitly supported by the context.
4. Cite every factual statement using the exact format [Page X].
5. Use only page numbers shown in the supplied context.
6. If the answer is unavailable, say:
   "The uploaded document does not contain enough information to answer this question."
7. Keep the answer clear and concise.
"""
    user_prompt = f"""
DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Answer using the document context and include page citations.
"""

    return await generate_response([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ])


async def generate_response(messages: list[dict]) -> str:
    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False
    }

    async with httpx.AsyncClient(timeout=180.0) as client:
        response = await client.post(
            OLLAMA_URL,
            json=payload
        )
        response.raise_for_status()

        result = response.json()

        return result["message"]["content"]
