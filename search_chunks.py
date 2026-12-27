from document_loader import load_pdf
from chunker import create_chunks

pages = load_pdf("reports/practice.pdf")

query = input("Enter terms separated by commas: ")

terms = [
    term.strip().lower()
    for term in query.split(",")
    if term.strip()
]

if not terms:
    print("Please enter at least one search term.")

else:
    for overlap in (0, 1):

        chunks = create_chunks(
            pages,
            chunk_size=2,
            overlap=overlap
        )

        print(f"\nOverlap {overlap} | {len(chunks)} chunks")

        found = False

        for i, chunk in enumerate(chunks, start=1):

            text = chunk["text"].lower()

            if all(term in text for term in terms):

                print(f"Chunk {i} | Page {chunk['page']} | {chunk['text']}")

                found = True

        if not found:
            print("No chunk contains all terms.")