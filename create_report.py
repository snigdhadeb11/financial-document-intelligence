from pathlib import Path
import pymupdf

path = Path("reports/quarterly_demo.pdf")

if path.exists():
    raise SystemExit("This PDF already exists.")

with pymupdf.open() as pdf:

    page = pdf.new_page()

    page.insert_text(
        (72, 72),
        "Northbank Tools Q1 2026\nInventory increased by 8%."
    )

    pdf.save(str(path))

print("Quarterly report created successfully.")