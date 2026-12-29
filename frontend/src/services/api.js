const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

export async function uploadDocument(file) {
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${API_BASE_URL}/documents/upload`, {
    method: "POST",
    body: formData,
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Document upload failed");
  }

  return data;
}

export async function askQuestion(question, documentId) {
  const response = await fetch(`${API_BASE_URL}/ask/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      question,
      document_id: documentId,
    }),
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Question answering failed");
  }

  return data;
}

export async function getDocuments() {
  const response = await fetch(`${API_BASE_URL}/documents/`);
  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Could not load documents");
  }

  return data.documents;
}

export async function deleteDocument(documentId) {
  const response = await fetch(
    `${API_BASE_URL}/documents/${documentId}`,
    {
      method: "DELETE",
    }
  );

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Document deletion failed");
  }

  return data;
}
