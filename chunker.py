from document_loader import load_pdf


def create_chunks(pages, chunk_size=2):

    if chunk_size < 1:
        raise ValueError("Use at least one line per chunk.")

    chunks = []

    for page_number, page in enumerate(pages, start=1):

        lines = page.splitlines()

        for start in range(0, len(lines), chunk_size):

            group = lines[start:start + chunk_size]

            text = " ".join(group).strip()

            if text:
                chunks.append({
                    "page": page_number,
                    "text": text
                })

    return chunks


if __name__ == "__main__":

    pages = load_pdf("reports/practice.pdf")

    chunks = create_chunks(pages, chunk_size=2)

    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):
        print(f"Chunk {index} | Page {chunk['page']} | {chunk['text']}")