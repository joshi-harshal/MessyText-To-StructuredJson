"""Project-wide settings: where the messy input documents live and where JSON goes."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

# The project root is the folder that contains the ``messytext_to_json`` package.
PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent

# Folder that holds the messy .txt / .pdf documents to convert.
DEFAULT_INPUT_DIR: Path = PROJECT_ROOT / "Input-MessyDocs"

# Folder that receives the generated .json files.
DEFAULT_OUTPUT_DIR: Path = PROJECT_ROOT / "Output-StructuredJson"

# File types the project plans to support (loaders advertise their own subset).
SUPPORTED_EXTENSIONS: tuple[str, ...] = (".txt", ".text", ".pdf")


@dataclass(frozen=True)
class Settings:
    """Runtime configuration.

    Only two knobs for now, both folders. Everything else (encoding, output
    naming, schema) will be added here as the roadmap steps are implemented,
    so the rest of the code never hard-codes paths.

    Attributes:
        input_dir:  Folder scanned for input documents.
        output_dir: Folder that receives the generated JSON files.
    """

    input_dir: Path = DEFAULT_INPUT_DIR
    output_dir: Path = DEFAULT_OUTPUT_DIR

    def ensure_dirs(self) -> None:
        """Create the input and output folders if they do not exist yet."""
        self.input_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)
