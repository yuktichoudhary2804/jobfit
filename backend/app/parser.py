from io import BytesIO

from pypdf import PdfReader
from pypdf.errors import PdfReadError, PyPdfError

class ResumeParseError(Exception):
    """The uploaded file can't be read as a resume."""
    
def extract_text(data:bytes) -> str:
    try:
        reader = PdfReader(BytesIO(data))
        pages = [page.extract_text() or "" for page in reader.pages]
    except PyPdfError as exc:
        raise ResumeParseError("This file is not a readable PDF.") from exc
    
    text = "\n".join(pages).strip()
    if not text:
        raise ResumeParseError("No text could be extracted from the PDF.")
    return text