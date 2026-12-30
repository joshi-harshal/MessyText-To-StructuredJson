"""The glue: find input files, run load -> extract -> structure -> write.

Nothing document-specific lives here; the pipeline only orchestrates the
pluggable pieces so each step can be developed and tested on its own.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .config import Settings
from .document_loaders import DocumentLoader, default_loaders, find_loader
from .extractors import BaseExtractor, RuleBasedExtractor
from .models import StructuredRecord
from .writers import JsonWriter


@dataclass
class ConversionPipeline:
    """One configured conversion run.

    Attributes:
        settings:  Where to read from and write to.
        loaders:   Available document loaders (first match wins per file).
        extractor: Strategy used to pull fields out of the text.
        writer:    Where the finished record is saved.
    """

    settings: Settings
    loaders: list[DocumentLoader]
    extractor: BaseExtractor
    writer: JsonWriter

    @classmethod
    def default(cls, settings: Settings | None = None) -> "ConversionPipeline":
        """Build the pipeline with the default loaders, extractor and writer."""
        settings = settings or Settings()
        return cls(
            settings=settings,
            loaders=default_loaders(),
            extractor=RuleBasedExtractor(),
            writer=JsonWriter(settings.output_dir),
        )

    def iter_input_files(self, single_file_only: Path | None = None) -> list[Path]:
        """Return every supported file in the input folder, sorted by name.

        Args:
            single_file_only: When given, return just this one file.
        """
        if single_file_only is not None:
            return [single_file_only]
        input_dir = self.settings.input_dir
        if not input_dir.is_dir():
            return []
        return sorted(
            path
            for path in input_dir.iterdir()
            if path.is_file() and find_loader(path, self.loaders) is not None
        )

    def convert_file(self, path: Path) -> StructuredRecord:
        """Convert a single input file into a :class:`StructuredRecord`.

        Intended flow (roadmap S6):
            loader  = find_loader(path, self.loaders)   # already available
            raw     = loader.load(path)                 # roadmap S2 / S8
            fields  = self.extractor.extract(raw)       # roadmap S5
            record  = StructuredRecord(
                          source_file=path.name,
                          document_type=...,            # decided by the extractor later
                          fields=fields,
                      )
            return record
        """
        # TODO (S6): implement the flow described in the docstring.
        # Watch out for: unsupported file types, empty text, loader errors.
        raise NotImplementedError(
            "ConversionPipeline.convert_file() is not yet implemented - roadmap S6."
        )

    def run(self) -> list[Path]:
        """Convert every input file and return the paths of the written JSON files."""
        # TODO (S6): implement me.
        #   for path in self.iter_input_files():   # pass single_file_only from main()
        #       record = self.convert_file(path)
        #       written.append(self.writer.write(record))
        # main() already resolves the target, so give run() that list (or the
        # single_file_only value) instead of re-scanning blindly.
        raise NotImplementedError(
            "ConversionPipeline.run() is not yet implemented - roadmap S6."
        )
