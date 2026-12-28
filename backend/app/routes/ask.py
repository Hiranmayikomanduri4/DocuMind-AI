from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.rag_service import answer_document_question

router = APIRouter(prefix="/ask", tags=["Document Question Answering"])


class DocumentQuestionRequest(BaseModel):
    question: str
    document_id: str


@router.post("/")
async def ask_document(request: DocumentQuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    if not request.document_id.strip():
        raise HTTPException(
            status_code=400,
            detail="Document ID cannot be empty"
        )

    try:
        result = await answer_document_question(
            question=request.question,
            document_id=request.document_id
        )

        return result

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Document question answering failed: {str(error)}"
        )
