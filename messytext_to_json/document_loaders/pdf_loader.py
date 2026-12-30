"""Loader for PDF documents (.pdf).

Only PDFs with a real text layer are planned; OCR for scanned pages would be a
separate later step. The third-party package ``pypdf`` is the intended tool
(see requirements.txt) and is NOT imported yet on purpose.
"""

from __future__ import annotations

from pathlib import Path

from ..models import RawDocument
from .base import DocumentLoader


class PdfLoader(DocumentLoader):
    """Reads the text layer of a PDF into a :class:`RawDocument`.

    Roadmap S8.
    """

    extensions = (".pdf",)

    def load(self, path: Path) -> RawDocument:
        # TODO (S8): implement me.
        #   1. Guard: raise FileNotFoundError if the file is missing.
        #   2. Open the PDF (pypdf.PdfReader) - import pypdf *inside* this
        #      method so the rest of the project stays dependency-free.
        #   3. Join page texts into one string.
        #   4. Return RawDocument(
        #          source_path=path,
        #          text=<all pages joined>,
        #          metadata={"pages": <page count>, "loader": "pdf"},
        #      )
        raise NotImplementedError(
            "PdfLoader.load() is not yet implemented - roadmap S8."
        )
