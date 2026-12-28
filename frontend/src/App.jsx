import { useEffect, useState } from "react";
import "./App.css";
import {
  uploadDocument,
  askQuestion,
  getDocuments,
  deleteDocument
} from "./services/api";

function App() {
  const [file, setFile] = useState(null);
  const [documentId, setDocumentId] = useState("");
  const [documents, setDocuments] = useState([]);
  const [uploading, setUploading] = useState(false);
  const [asking, setAsking] = useState(false);
  const [deletingId, setDeletingId] = useState("");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState([]);
  const [message, setMessage] = useState("");

  async function loadDocuments() {
    try {
      const result = await getDocuments();
      setDocuments(result);
    } catch (error) {
      console.error("Could not load documents:", error);
    }
  }

  useEffect(() => {
    loadDocuments();
  }, []);

  async function handleUpload() {
    if (!file) {
      setMessage("Please select a PDF file first.");
      return;
    }

    setUploading(true);
    setMessage("");

    try {
      const result = await uploadDocument(file);

      setDocumentId(result.document_id);
      setAnswer("");
      setSources([]);
      setMessage("PDF uploaded successfully!");

      await loadDocuments();
      setFile(null);
    } catch (error) {
      setMessage(error.message);
    } finally {
      setUploading(false);
    }
  }

  async function handleDelete(id, filename) {
    const confirmed = window.confirm(
      `Are you sure you want to delete "${filename}"?`
    );

    if (!confirmed) return;

    setDeletingId(id);
    setMessage("");

    try {
      await deleteDocument(id);

      if (documentId === id) {
        setDocumentId("");
        setAnswer("");
        setSources([]);
      }

      setMessage(`${filename} deleted successfully!`);
      await loadDocuments();
    } catch (error) {
      setMessage(error.message);
    } finally {
      setDeletingId("");
    }
  }

  async function handleAskQuestion() {
    if (!question.trim()) {
      setMessage("Please enter a question.");
      return;
    }

    if (!documentId) {
      setMessage("Please upload or select a PDF first.");
      return;
    }

    setAsking(true);
    setMessage("");
    setAnswer("");
    setSources([]);

    try {
      const result = await askQuestion(question, documentId);
      setAnswer(result.answer);
      setSources(result.sources || []);
    } catch (error) {
      setMessage(error.message);
    } finally {
      setAsking(false);
    }
  }

  const activeDocument = documents.find(
    (doc) => doc.document_id === documentId
  );

  return (
    <div className="app">
      <header className="navbar">
        <h1>DocuMind AI</h1>
        <span>Intelligent Document Assistant</span>
      </header>

      <main className="main-container">
        <section className="welcome-section">
          <h2>Chat with your documents</h2>
          <p>
            Upload a PDF and ask questions to get document-grounded answers.
          </p>
        </section>

        <section className="upload-section">
          <h3>Upload your document</h3>

          <input
            type="file"
            accept=".pdf,application/pdf"
            onChange={(event) =>
              setFile(event.target.files[0] || null)
            }
          />

          <button onClick={handleUpload} disabled={uploading}>
            {uploading ? "Uploading..." : "Upload PDF"}
          </button>

          {message && <p className="status-message">{message}</p>}

          {documentId && (
            <div className="document-id">
              <strong>Active Document</strong>
              <p>
                {activeDocument
                  ? activeDocument.filename
                  : "Selected document"}
              </p>
              <p>Document ID: {documentId}</p>
            </div>
          )}
        </section>

        <section className="upload-section">
          <h3>My Document Library</h3>

          {documents.length === 0 ? (
            <p>No documents uploaded yet.</p>
          ) : (
            documents.map((doc) => {
              const isSelected = doc.document_id === documentId;
              const isDeleting = deletingId === doc.document_id;

              return (
                <div
                  className="source-item"
                  key={doc.document_id}
                  style={{
                    border: isSelected
                      ? "2px solid #5757d8"
                      : "1px solid #e5e7f0",
                    background: isSelected ? "#f1f2ff" : "white"
                  }}
                >
                  <strong>{doc.filename}</strong>

                  {isSelected && (
                    <span
                      style={{
                        display: "inline-block",
                        marginLeft: "10px",
                        padding: "4px 9px",
                        borderRadius: "20px",
                        background: "#5757d8",
                        color: "white",
                        fontSize: "11px"
                      }}
                    >
                      ACTIVE
                    </span>
                  )}

                  <p>Pages: {doc.total_pages}</p>
                  <p>Text chunks: {doc.total_chunks}</p>

                  <button
                    onClick={() => {
                      setDocumentId(doc.document_id);
                      setAnswer("");
                      setSources([]);
                      setMessage("Selected: " + doc.filename);
                    }}
                    disabled={isSelected || isDeleting || deletingId !== ""}
                  >
                    {isSelected ? "Currently Selected" : "Select Document"}
                  </button>

                  <button
                    onClick={() =>
                      handleDelete(doc.document_id, doc.filename)
                    }
                    disabled={isDeleting || deletingId !== ""}
                    style={{
                      marginLeft: "10px",
                      background: "#d94848"
                    }}
                  >
                    {isDeleting ? "Deleting..." : "Delete"}
                  </button>
                </div>
              );
            })
          )}
        </section>

        <section className="chat-section">
          <h3>Ask your document</h3>

          <textarea
            placeholder="Ask a question about your PDF..."
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
          />

          <button
            onClick={handleAskQuestion}
            disabled={asking || !documentId}
          >
            {asking ? "Thinking..." : "Ask Question"}
          </button>

          {answer && (
            <div className="answer-section">
              <h3>Answer</h3>
              <p>{answer}</p>

              {sources.length > 0 && (
                <div className="sources-section">
                  <h4>Sources</h4>

                  {sources.map((source) => (
                    <div
                      key={source.source_id}
                      className="source-item"
                    >
                      <strong>Page {source.page_number}</strong>
                      <p>{source.text}</p>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}
        </section>
      </main>
    </div>
  );
}

export default App;
