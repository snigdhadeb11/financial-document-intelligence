with open("reports/annual.txt", "r", encoding="utf-8") as file:
    text = file.read()

lines = text.splitlines()

keyword = input("Enter a keyword: ").strip()

found = False

for line in lines:
    if keyword and keyword.lower() in line.lower():
        print(line)
        found = True

if not found:
    print("Information not found")