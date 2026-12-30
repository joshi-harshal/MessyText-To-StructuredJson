"""Abstract contract for every extractor.

A loader gives us messy text; an extractor turns that text into meaning:
a flat dictionary of named fields (still messy, but structured).
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from ..models import FieldDict, RawDocument


class BaseExtractor(ABC):
    """Base class for "RawDocument -> dict of fields" strategies.

    Different strategies (regex rules, an LLM call, a trained model) can be
    swapped without touching the pipeline, because they all share this method.
    """

    #: Short human-readable name, used in logs and in the output JSON.
    name: str = "base"

    @abstractmethod
    def extract(self, document: RawDocument) -> FieldDict:
        """Return the fields found in ``document``.

        Args:
            document: The raw text plus its metadata.

        Returns:
            A dictionary of field name -> value. Missing information should be
            omitted (or set to ``None``), never invented.
        """

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r})"
