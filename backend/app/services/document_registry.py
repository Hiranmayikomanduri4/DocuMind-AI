from app.services.supabase_service import supabase


def save_document(document: dict):
    response = (
        supabase.table("documents")
        .upsert(document)
        .execute()
    )
    return response.data


def get_documents():
    response = (
        supabase.table("documents")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )
    return response.data or []


def delete_document(document_id: str):
    response = (
        supabase.table("documents")
        .delete()
        .eq("document_id", document_id)
        .execute()
    )
    return bool(response.data)
