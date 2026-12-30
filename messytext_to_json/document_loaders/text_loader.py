"""Loader for plain-text documents (.txt / .text)."""

from __future__ import annotations

from pathlib import Path

from ..models import RawDocument
from .base import DocumentLoader


class TextLoader(DocumentLoader):
    """Reads plain-text files into a :class:`RawDocument`.

    Roadmap S2. Open decision: which encoding to assume and what to do with
    undecodable bytes.
    """

    extensions = (".txt", ".text")

    def load(self, path: Path) -> RawDocument:
        # TODO (S2): implement me.
        #   1. Guard: raise FileNotFoundError if the file is missing.
        #   2. Read the file: path.read_text(encoding="utf-8", errors="replace").
        #   3. Return RawDocument(
        #          source_path=path,
        #          text=<the text>,
        #          metadata={"encoding": "utf-8", "size_bytes": ..., "loader": "text"},
        #      )
        raise NotImplementedError(
            "TextLoader.load() is not yet implemented - roadmap S2."
        )
