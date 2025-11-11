import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

if __name__ == "__main__":
    pdf_path =r"D:\AI-Knowledge-Assistant\data\CV.pdf"

    text = extract_text_from_pdf(pdf_path)
    print(text[:500])  # print first 500 characters
