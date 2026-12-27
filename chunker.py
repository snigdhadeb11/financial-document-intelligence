from document_loader import load_pdf


def create_chunks(pages, chunk_size=2, overlap=0):

    if chunk_size < 1:
        raise ValueError("Use at least one line per chunk.")

    if not 0 <= overlap < chunk_size:
        raise ValueError("Overlap must be between 0 and chunk_size - 1.")

    step = chunk_size - overlap

    chunks = []

    for page_number, page in enumerate(pages, start=1):

        lines = page.splitlines()

        for start in range(0, len(lines), step):

            group = lines[start:start + chunk_size]

            text = " ".join(group).strip()

            if text:
                chunks.append({
                    "page": page_number,
                    "text": text
                })

            if start + chunk_size >= len(lines):
                break

    return chunks


if __name__ == "__main__":

    pages = load_pdf("reports/practice.pdf")

    chunks = create_chunks(pages, chunk_size=2, overlap=1)

    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):
        print(f"Chunk {index} | Page {chunk['page']} | {chunk['text']}")