from document_loader import load_pdf

pages = load_pdf("reports/practice.pdf")

print("Pages loaded:", len(pages))

keyword = input("Enter a keyword: ").strip().lower()

found = False

if not keyword:
    print("Please enter a keyword.")

else:
    for number, text in enumerate(pages, start=1):

        for line in text.splitlines():

            if keyword in line.lower():
                print(f"Page {number}: {line}")
                found = True

    if not found:
        print("Information not found")