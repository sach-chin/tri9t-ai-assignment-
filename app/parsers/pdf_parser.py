import fitz  # PyMuPDF


class PDFParser:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path

    def get_page_count(self):
        doc = fitz.open(self.pdf_path)
        return len(doc)

    def extract_blocks(self):
        doc = fitz.open(self.pdf_path)

        pages = []

        for page_number, page in enumerate(doc, start=1):

            blocks = page.get_text("dict")["blocks"]

            pages.append({
                "page": page_number,
                "blocks": blocks
            })

        doc.close()

        return pages