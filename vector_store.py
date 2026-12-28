from pathlib import Path
import json
import sys

import faiss
from sentence_transformers import SentenceTransformer

from document_loader import load_pdf
from chunker import create_chunks

# 1. Set up the model and folders
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

project = Path(__file__).resolve().parent
reports = project / "reports"
storage = project / "vector_store"
storage.mkdir(exist_ok=True)

index_path = storage / "index.faiss"
chunks_path = storage / "chunks.json"

# 2. Check whether the saved index can be reused
rebuild = (
    "--rebuild" in sys.argv
    or not index_path.is_file()
    or not chunks_path.is_file()
)

if not rebuild:
    with chunks_path.open("r", encoding="utf-8") as file:
        chunks = json.load(file)

    # Older versions saved chunks without filenames.
    if not chunks or any("source" not in chunk for chunk in chunks):
        rebuild = True
    else:
        index = faiss.read_index(str(index_path))
        rebuild = index.ntotal != len(chunks)

# 3. Build one index for all PDFs
if rebuild:
    print("Creating new FAISS index...")
    chunks = []

    for path in sorted(reports.glob("*.pdf")):
        pages = load_pdf(str(path))
        parts = create_chunks(pages, chunk_size=2, overlap=1)

        for chunk in parts:
            chunk["source"] = path.name
            chunks.append(chunk)

        print(path.name, len(parts), "chunks")

    if not chunks:
        raise SystemExit("No text found. Check the PDFs in reports/.")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts, normalize_embeddings=True
    ).astype("float32")

    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)

    # Save the vectors and their matching text in the same order.
    faiss.write_index(index, str(index_path))

    with chunks_path.open("w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=4, ensure_ascii=False)

    print("FAISS index saved successfully.")

else:
    print("FAISS index loaded successfully.")

print("Total chunks:", len(chunks))
print("Total vectors stored:", index.ntotal)

# 4. Search the index
threshold = 0.25
top_k = min(3, index.ntotal)

while True:
    query = input("\nAsk a question (or type exit): ").strip()

    if query.lower() == "exit":
        break

    if not query:
        continue

    query_embedding = model.encode(
        [query], normalize_embeddings=True
    ).astype("float32")

    scores, indices = index.search(query_embedding, top_k)

    found = False

    for score, idx in zip(scores[0], indices[0]):

        if idx < 0 or score < threshold:
            continue

        found = True
        chunk = chunks[idx]

        print(f"\nSource: {chunk['source']}")
        print(f"Page: {chunk['page']}")
        print(f"Score: {score:.4f}")
        print(f"Text: {chunk['text']}")

    if not found:
        print("No sufficiently relevant information found.")