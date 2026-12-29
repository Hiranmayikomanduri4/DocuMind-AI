import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(ENV_FILE)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.5-flash-lite"

client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None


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
{system_prompt}

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Answer using the document context and include page citations.
"""

    return await generate_response([
        {"role": "user", "content": user_prompt}
    ])


async def generate_response(messages: list[dict]) -> str:
    if client is None:
        raise RuntimeError("GEMINI_API_KEY environment variable is not configured.")

    prompt = "\n\n".join(
        f"{message['role'].upper()}:\n{message['content']}"
        for message in messages
    )

    response = await client.aio.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text.strip()

