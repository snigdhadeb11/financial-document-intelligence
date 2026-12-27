import pymupdf

# Read our existing text report
with open("reports/annual.txt", encoding="utf-8") as file:
    text = file.read()

# Create a practice PDF
with pymupdf.open() as pdf:
    page = pdf.new_page()
    page.insert_text((72, 72), text)
    pdf.save("reports/practice.pdf")

# Read the PDF and extract its text
with pymupdf.open("reports/practice.pdf") as pdf:
    page = pdf[0]
    extracted_text = page.get_text()

print(extracted_text)