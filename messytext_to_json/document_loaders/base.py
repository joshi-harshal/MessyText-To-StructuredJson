"""Abstract contract for every document loader.

A loader has exactly one job: turn a file on disk into a :class:`RawDocument`.
It must NOT try to understand the content - no field extraction, no cleanup
beyond what is needed to produce readable text.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ..models import RawDocument


class DocumentLoader(ABC):
    """Base class for "file -> RawDocument" converters.

    Subclasses set :attr:`extensions` and implement :meth:`load`.

    Example of a future concrete loader::

        class TextLoader(DocumentLoader):
            extensions = (".txt", ".text")

            def load(self, path: Path) -> RawDocument:
                ...
    """

    #: File suffixes this loader understands, lower-case, with the dot (".txt").
    extensions: tuple[str, ...] = ()

    def can_load(self, path: Path) -> bool:
        """Return ``True`` if this loader is able to handle ``path``."""
        return path.suffix.lower() in self.extensions

    @abstractmethod
    def load(self, path: Path) -> RawDocument:
        """Read ``path`` and return its text plus basic metadata.

        Args:
            path: The file to read.

        Returns:
            A :class:`RawDocument` whose ``text`` may be empty if the file has
            no readable text (e.g. a scanned PDF without OCR).

        Raises:
            FileNotFoundError: If ``path`` does not exist.
        """

    def __repr__(self) -> str:
        return f"{type(self).__name__}(extensions={self.extensions})"
