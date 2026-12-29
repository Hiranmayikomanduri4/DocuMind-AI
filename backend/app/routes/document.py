import os
import tempfile

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_service import process_document
from app.services.document_registry import (
    get_documents,
    delete_document
)

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    temp_path = None

    try:
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty"
            )

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:
            temp_file.write(content)
            temp_path = temp_file.name

        result = await process_document(
            temp_path,
            file.filename
        )

        return {
            "message": "PDF processed and stored successfully",
            "filename": file.filename,
            **result
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

        await file.close()


@router.get("/")
def list_documents():
    return {
        "documents": get_documents()
    }


@router.delete("/{document_id}")
def remove_document(document_id: str):

    try:
        deleted = delete_document(document_id)

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Document not found"
            )

        return {
            "message": "Document deleted successfully",
            "document_id": document_id
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document deletion failed: {str(error)}"
        )
