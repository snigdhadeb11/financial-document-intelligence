from sentence_transformers import SentenceTransformer
from document_loader import load_pdf
from chunker import create_chunks

# Step 1: Load the AI model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Step 2: Load the PDF
pages = load_pdf("reports/practice.pdf")

# Step 3: Create overlapping chunks
chunks = create_chunks(pages, chunk_size=2, overlap=1)

if not chunks:
    print("No text found in the PDF.")
    raise SystemExit

# Step 4: Extract text from chunks
texts = [chunk["text"] for chunk in chunks]

# Step 5: Generate embeddings
chunk_embeddings = model.encode(texts)

print("Total chunks:", len(chunks))
print("Embedding shape:", chunk_embeddings.shape)

# Step 6: Take user input
while True:

    query = input("\nAsk a question (or type exit): ").strip()

    if query.lower() == "exit":
        break

    if not query:
        print("Please enter a question.")
        continue

    # Step 7: Generate query embedding
    query_embedding = model.encode([query])

    # Step 8: Calculate cosine similarity
    scores = model.similarity(
        query_embedding,
        chunk_embeddings
    )[0]

    # Step 9: Set similarity threshold
    threshold = 0.25

    top_k = min(3, len(chunks))

    results = scores.topk(top_k)

    found = False

    # Step 10: Filter relevant results
    for rank, index in enumerate(results.indices.tolist(), start=1):

        score = scores[index].item()

        if score >= threshold:

            if not found:
                print("\nMost relevant chunks:")

            found = True

            chunk = chunks[index]

            print(f"\nRank: {rank}")
            print(f"Page: {chunk['page']}")
            print(f"Score: {score:.4f}")
            print(f"Text: {chunk['text']}")

    if not found:
        print("\nNo sufficiently relevant information found.")