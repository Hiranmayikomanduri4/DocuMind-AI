import json
from pathlib import Path

REGISTRY_PATH = Path(__file__).resolve().parents[2] / "documents.json"


def save_document(document: dict):
    if REGISTRY_PATH.exists():
        with open(REGISTRY_PATH, "r", encoding="utf-8") as file:
            documents = json.load(file)
    else:
        documents = []

    documents.append(document)

    with open(REGISTRY_PATH, "w", encoding="utf-8") as file:
        json.dump(documents, file, indent=4)


def get_documents():
    if not REGISTRY_PATH.exists():
        return []

    with open(REGISTRY_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def delete_document(document_id: str):
    documents = get_documents()

    updated_documents = [
        document
        for document in documents
        if document["document_id"] != document_id
    ]

    if len(updated_documents) == len(documents):
        return False

    with open(REGISTRY_PATH, "w", encoding="utf-8") as file:
        json.dump(updated_documents, file, indent=4)

    return True
