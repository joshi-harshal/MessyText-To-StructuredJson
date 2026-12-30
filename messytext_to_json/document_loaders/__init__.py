"""Loader registry: which loaders exist and which one handles a given file."""

from __future__ import annotations

from pathlib import Path
from typing import Sequence

from .base import DocumentLoader
from .pdf_loader import PdfLoader
from .text_loader import TextLoader

__all__ = [
    "DocumentLoader",
    "TextLoader",
    "PdfLoader",
    "default_loaders",
    "find_loader",
]


def default_loaders() -> list[DocumentLoader]:
    """Return one instance of every loader the project knows about.

    Order matters: the first loader whose ``can_load()`` matches wins.
    """
    return [TextLoader(), PdfLoader()]


def find_loader(
    path: Path,
    loaders: Sequence[DocumentLoader] | None = None,
) -> DocumentLoader | None:
    """Return the loader that can handle ``path``, or ``None`` if unsupported."""
    for loader in loaders if loaders is not None else default_loaders():
        if loader.can_load(path):
            return loader
    return None
