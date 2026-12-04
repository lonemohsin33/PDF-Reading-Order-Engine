from pypdf import PdfReader
from app.reading_engine.engine import Fragment, reconstruct_page


def extract_pdf_pages(file_path):
    """Extract each page and reconstruct its reading order using geometric rules."""
    reader = PdfReader(file_path)
    pages = []
    for page_number, page in enumerate(reader.pages, start=1):
        fragments = []
        def visitor(text, cm, tm, font_dict, font_size):
            if not text or not text.strip():
                return
            x = float(tm[4])
            y = float(tm[5])
            fragments.append(Fragment(text=text, x=x, y=y,
                                      width=max(len(text) * float(font_size) * 0.45, 1.0),
                                      height=max(float(font_size), 1.0)))
        page.extract_text(visitor_text=visitor)
        width = float(page.mediabox.width)
        result = reconstruct_page(fragments, width)
        pages.append({"page_number": page_number, "text": result["text"],
                      "sentences": result["sentences"], "line_count": result["line_count"],
                      "column_count": result["column_count"]})
    return pages
