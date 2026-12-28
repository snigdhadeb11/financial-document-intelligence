from sentence_transformers import SentenceTransformer

# Load the pretrained AI model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Sample financial sentences
sentences = [
    "Revenue increased by 12%.",
    "Sales grew by 12%.",
    "The company hired 500 employees."
]

# Convert sentences into embeddings
embeddings = model.encode(sentences)

# Display the results
print("Total embeddings:", len(embeddings))

print("Embedding shape:", embeddings.shape)

print("First 10 values of the first embedding:")

print(embeddings[0][:10])

# Calculate cosine similarity
similarities = model.similarity(embeddings, embeddings)

print("\nCosine Similarity Matrix:")

print(similarities)

# Compare individual sentences
print("\nIndividual Similarity Scores:")

print(
    "Revenue vs Sales:",
    similarities[0][1].item()
)

print(
    "Revenue vs Hiring:",
    similarities[0][2].item()
)

print(
    "Sales vs Hiring:",
    similarities[1][2].item()
)