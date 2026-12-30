"""Plain data containers that the whole pipeline passes around.

No logic lives here on purpose: these are the "vocabulary" of the project.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

# A mapping of field name -> value, e.g. {"vendor": "ACME", "total": 42.5}.
FieldDict = dict[str, Any]


@dataclass
class RawDocument:
    """The text of one input file, exactly as a loader read it.

    This is the *before* picture: messy, unstructured, no interpretation.

    Attributes:
        source_path: Absolute or relative path of the file the text came from.
        text:        The extracted text (may be empty for a text-less PDF).
        metadata:    Extra facts the loader knows (page count, encoding, ...).
    """

    source_path: Path
    text: str
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def name(self) -> str:
        """File name of the source document, e.g. ``invoice.pdf``."""
        return self.source_path.name

    @property
    def stem(self) -> str:
        """File name without extension, e.g. ``invoice`` (used for output names)."""
        return self.source_path.stem


@dataclass
class StructuredRecord:
    """One document converted into structured fields.

    This is the *after* picture and the object that becomes the JSON file.
    Fields stay a plain dict for now so the extractor can evolve freely; a
    formal schema (pydantic / jsonschema) is a later roadmap step.

    Attributes:
        source_file:   Name of the input document this record came from.
        document_type: What kind of document we think it is (e.g. "invoice").
        fields:        The extracted, normalised values.
        warnings:      Non-fatal problems found while extracting (missing fields, ...).
    """

    source_file: str
    document_type: str = "unknown"
    fields: FieldDict = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Return a plain ``dict`` ready for ``json.dump``."""
        return asdict(self)
