"""Working FAISS + Gemini RAG. FastAPI and the CLI both call this.

Index, metadata, embedding model, top-k, and generation prompt stay as ingested.
"""

from pathlib import Path
import json

import faiss
import numpy as np
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from google import genai

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
VECTOR_DIR = BASE_DIR / "vector_store"
INDEX_FILE = VECTOR_DIR / "cursor.index"
METADATA_FILE = VECTOR_DIR / "metadata.json"

EMBEDDING_MODEL = "models/gemini-embedding-001"
GENERATION_MODEL = "gemini-2.5-flash"
TOP_K = 5
MAX_HISTORY_MESSAGES = 10

INSUFFICIENT = (
    "I don't have enough information in the provided "
    "documentation to answer that."
)

PROMPT_TEMPLATE = """
You are Cursor Facts Assistant.

You answer questions about Cursor using the retrieved
documentation provided below.

You also have access to the conversation history.

============================================================
CONVERSATION HISTORY
============================================================

{history}

============================================================
RETRIEVED DOCUMENTATION
============================================================

{context}

============================================================
CURRENT USER QUESTION
============================================================

{question}

============================================================
INSTRUCTIONS
============================================================

1. Answer the current question directly.

2. Use conversation history to understand references
   such as:
   - "it"
   - "that"
   - "this"
   - "the feature"
   - "the agent"
   - "that tool"

3. Use the retrieved documentation as the factual source.

4. Do not invent facts.

5. Do not use outside knowledge.

6. If the documentation does not contain enough information,
   say:

   "I don't have enough information in the provided
   documentation to answer that."

7. Do not mention:
   - FAISS
   - embeddings
   - chunks
   - retrieval
   - RAG
   - conversation memory

8. Do not create URLs.

9. Only use URLs provided in the retrieved documentation.

10. Keep the answer concise and useful.

Write only the answer itself.
"""


class CursorFacts:
    def __init__(self):
        if not INDEX_FILE.exists():
            raise FileNotFoundError(f"FAISS index not found: {INDEX_FILE}")
        if not METADATA_FILE.exists():
            raise FileNotFoundError(f"Metadata file not found: {METADATA_FILE}")

        self.index = faiss.read_index(str(INDEX_FILE))
        with open(METADATA_FILE, "r", encoding="utf-8") as f:
            self.metadata_records = json.load(f)
        self.embedding_model = GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL)
        self.client = genai.Client()

    def documents(self):
        seen = {}
        for record in self.metadata_records:
            meta = record.get("metadata") or {}
            key = meta.get("source_url") or meta.get("filename") or meta.get("title")
            if key in seen:
                seen[key]["passages"] += 1
                continue
            seen[key] = {
                "title": meta.get("title") or meta.get("filename") or "Untitled",
                "category": meta.get("category") or "Unsorted",
                "source_url": meta.get("source_url") or "",
                "filename": meta.get("filename") or "",
                "passages": 1,
            }
        return list(seen.values())

    def status(self):
        docs = self.documents()
        return {
            "vectors": int(self.index.ntotal),
            "passages": len(self.metadata_records),
            "briefs": len(docs),
            "documents": docs,
        }

    def retrieve(self, question, top_k=TOP_K):
        query_vector = np.array(
            [self.embedding_model.embed_query(question)],
            dtype="float32",
        )
        faiss.normalize_L2(query_vector)
        scores, indices = self.index.search(query_vector, top_k)
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx == -1:
                continue
            record = self.metadata_records[idx]
            results.append(
                {
                    "score": float(score),
                    "text": record["text"],
                    "metadata": record["metadata"],
                }
            )
        return results

    def build_context(self, results):
        parts = []
        for i, result in enumerate(results, start=1):
            metadata = result["metadata"]
            title = metadata.get("title", metadata.get("filename", "Unknown document"))
            source_url = metadata.get("source_url", "Unknown")
            document_id = metadata.get("document_id", "Unknown")
            parts.append(
                f"""
RETRIEVED SOURCE {i}

Document ID:
{document_id}

Title:
{title}

Source URL:
{source_url}

Content:
{result["text"]}
"""
            )
        return "\n".join(parts)

    def history_text(self, history):
        if not history:
            return "No previous conversation."
        return "\n".join(
            f"{item['role'].upper()}: {item['message']}" for item in history
        )

    def generate_answer(self, question, results, history):
        prompt = PROMPT_TEMPLATE.format(
            history=self.history_text(history),
            context=self.build_context(results),
            question=question,
        )
        response = self.client.models.generate_content(
            model=GENERATION_MODEL,
            contents=prompt,
        )
        return response.text.strip()

    def unique_sources(self, results):
        seen = set()
        sources = []
        for result in results:
            metadata = result["metadata"]
            url = metadata.get("source_url")
            if not url or url in seen:
                continue
            seen.add(url)
            sources.append(
                {
                    "title": metadata.get(
                        "title", metadata.get("filename", "Unknown document")
                    ),
                    "url": url,
                    "category": metadata.get("category", ""),
                    "score": result["score"],
                }
            )
        return sources

    def ask(self, question, history):
        results = self.retrieve(question, TOP_K)
        if not results:
            answer = INSUFFICIENT
        else:
            answer = self.generate_answer(question, results, history)
        return {
            "answer": answer,
            "sources": self.unique_sources(results),
            "retrieved": len(results),
        }


_engine = None


def get_engine():
    global _engine
    if _engine is None:
        _engine = CursorFacts()
    return _engine
