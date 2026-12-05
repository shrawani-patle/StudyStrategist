import pdfplumber
with pdfplumber.open("pyqs/paper1.pdf") as pdf:
    for number, page in enumerate(pdf.pages, start=1):
        text=page.extract_text()
        print(f"--- Page {number} ---")
        if text:
            print(text)
        else:
            print("(No text found: this page may be scanned)")
