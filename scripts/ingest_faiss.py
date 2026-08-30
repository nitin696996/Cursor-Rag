from pathlib import Path
import json

import faiss
import numpy as np

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings


# ============================================================
# CONFIGURATION
# ============================================================

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
VECTOR_DIR = BASE_DIR / "vector_store"

INDEX_FILE = VECTOR_DIR / "cursor.index"
METADATA_FILE = VECTOR_DIR / "metadata.json"

EMBEDDING_MODEL = "models/gemini-embedding-001"


# ============================================================
# MARKDOWN PARSER
# ============================================================

def parse_markdown_file(file_path: Path):

    text = file_path.read_text(
        encoding="utf-8"
    )

    metadata = {}

    if text.startswith("---"):

        parts = text.split("---", 2)

        if len(parts) == 3:

            metadata_text = parts[1]
            content = parts[2].strip()

            for line in metadata_text.strip().splitlines():

                if ":" in line:

                    key, value = line.split(":", 1)

                    metadata[key.strip()] = value.strip()

        else:

            content = text

    else:

        content = text

    metadata["filename"] = file_path.name

    return Document(
        page_content=content,
        metadata=metadata,
    )


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 60)
    print("CURSOR FACTS ASSISTANT - FAISS INGESTION")
    print("=" * 60)

    # --------------------------------------------------------
    # 1. LOAD DOCUMENTS
    # --------------------------------------------------------

    print("\n[1/6] Loading Markdown documents...")

    files = sorted(
        DATA_DIR.glob("*.md")
    )

    if not files:

        print("ERROR: No Markdown files found.")

        return

    documents = []

    for file_path in files:

        document = parse_markdown_file(
            file_path
        )

        documents.append(document)

        print(
            f"  ✓ {file_path.name}"
        )

    print(
        f"\nLoaded {len(documents)} documents."
    )

    # --------------------------------------------------------
    # 2. CHUNK DOCUMENTS
    # --------------------------------------------------------

    print(
        "\n[2/6] Splitting documents into chunks..."
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=120,
    )

    chunks = splitter.split_documents(
        documents
    )

    print(
        f"Created {len(chunks)} chunks."
    )

    # --------------------------------------------------------
    # 3. CREATE EMBEDDING MODEL
    # --------------------------------------------------------

    print(
        "\n[3/6] Creating Gemini embedding model..."
    )

    embedding_model = (
        GoogleGenerativeAIEmbeddings(
            model=EMBEDDING_MODEL
        )
    )

    print(
        f"Embedding model: {EMBEDDING_MODEL}"
    )

    # --------------------------------------------------------
    # 4. GENERATE EMBEDDINGS
    # --------------------------------------------------------

    print(
        "\n[4/6] Generating embeddings..."
    )

    texts = [
        chunk.page_content
        for chunk in chunks
    ]

    try:

        vectors = (
            embedding_model.embed_documents(
                texts
            )
        )

    except Exception as e:

        print(
            "\nERROR: Gemini embedding failed."
        )

        print(
            "Type:",
            type(e).__name__
        )

        print(
            "Error:",
            str(e)
        )

        raise

    print(
        "Embeddings generated successfully."
    )

    dimension = len(vectors[0])

    print(
        f"Embedding dimensions: {dimension}"
    )

    # --------------------------------------------------------
    # 5. BUILD FAISS INDEX
    # --------------------------------------------------------

    print(
        "\n[5/6] Building FAISS index..."
    )

    # Convert Python lists → NumPy float32 matrix

    vector_matrix = np.array(
        vectors,
        dtype="float32"
    )

    # Normalize vectors so cosine similarity
    # can be implemented using inner product.

    faiss.normalize_L2(
        vector_matrix
    )

    index = faiss.IndexFlatIP(
        dimension
    )

    index.add(
        vector_matrix
    )

    print(
        "FAISS index created."
    )

    print(
        f"Vectors stored: {index.ntotal}"
    )

    # --------------------------------------------------------
    # SAVE INDEX + METADATA
    # --------------------------------------------------------

    VECTOR_DIR.mkdir(
        exist_ok=True
    )

    faiss.write_index(
        index,
        str(INDEX_FILE)
    )

    metadata_records = []

    for i, chunk in enumerate(chunks):

        record = {
            "chunk_id": i,
            "text": chunk.page_content,
            "metadata": chunk.metadata,
        }

        metadata_records.append(
            record
        )

    with open(
        METADATA_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            metadata_records,
            f,
            indent=2,
            ensure_ascii=False,
        )

    print(
        f"FAISS index saved: {INDEX_FILE}"
    )

    print(
        f"Metadata saved: {METADATA_FILE}"
    )

    # --------------------------------------------------------
    # 6. VERIFY RETRIEVAL
    # --------------------------------------------------------

    print(
        "\n[6/6] Testing retrieval..."
    )

    test_question = (
        "Can Cursor Agent run terminal commands?"
    )

    print(
        f"\nQuestion:\n{test_question}"
    )

    query_vector = (
        embedding_model.embed_query(
            test_question
        )
    )

    query_vector = np.array(
        [query_vector],
        dtype="float32"
    )

    faiss.normalize_L2(
        query_vector
    )

    k = 5

    scores, indices = index.search(
        query_vector,
        k
    )

    print(
        "\nTop retrieved chunks:"
    )

    print("=" * 60)

    for rank, (score, idx) in enumerate(
        zip(scores[0], indices[0]),
        start=1
    ):

        if idx == -1:
            continue

        record = metadata_records[idx]

        metadata = record["metadata"]

        print(
            f"\n#{rank}"
        )

        print(
            f"Similarity: {score:.4f}"
        )

        print(
            f"Document: {metadata.get('filename')}"
        )

        print(
            f"Document ID: {metadata.get('document_id')}"
        )

        print(
            f"Category: {metadata.get('category')}"
        )

        print(
            f"Source: {metadata.get('source_url')}"
        )

        print(
            "\nText:"
        )

        print(
            record["text"][:500]
        )

    # --------------------------------------------------------
    # FINAL SUMMARY
    # --------------------------------------------------------

    print("\n" + "=" * 60)
    print("FAISS INGESTION COMPLETE")
    print("=" * 60)

    print(
        f"Documents:       {len(documents)}"
    )

    print(
        f"Chunks:          {len(chunks)}"
    )

    print(
        f"Embeddings:      {len(vectors)}"
    )

    print(
        f"Dimensions:      {dimension}"
    )

    print(
        f"FAISS vectors:   {index.ntotal}"
    )

    print(
        f"Index file:      {INDEX_FILE}"
    )

    print(
        f"Metadata file:   {METADATA_FILE}"
    )

    print("=" * 60)


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()