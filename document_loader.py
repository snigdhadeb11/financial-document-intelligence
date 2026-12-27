import pymupdf


def load_pdf(file_path):
    pages = []

    with pymupdf.open(file_path) as pdf:
        for page in pdf:
            pages.append(page.get_text())

    return pages