"""Writes one :class:`StructuredRecord` to a JSON file in the output folder."""

from __future__ import annotations

from pathlib import Path

from ..models import StructuredRecord


class JsonWriter:
    """Persists structured records as pretty-printed ``.json`` files.

    Default naming: ``Output-StructuredJson/<input-stem>.json`` so converting
    the same document twice overwrites instead of piling up files.

    Roadmap S3 (``write()``).
    """

    def __init__(self, output_dir: Path) -> None:
        self.output_dir = output_dir

    def target_path(self, record: StructuredRecord) -> Path:
        """Where ``record`` will be written: ``<output_dir>/<stem>.json``."""
        return self.output_dir / f"{Path(record.source_file).stem}.json"

    def write(self, record: StructuredRecord) -> Path:
        """Write ``record`` as JSON and return the path of the written file.

        Args:
            record: The structured result for one document.

        Returns:
            The path of the created ``.json`` file.
        """
        # TODO (S3): implement me.
        #   1. self.output_dir.mkdir(parents=True, exist_ok=True)
        #   2. target = self.target_path(record)
        #   3. target.write_text(
        #          json.dumps(record.to_dict(), indent=2, ensure_ascii=False),
        #          encoding="utf-8",
        #      )
        #   4. return target
        raise NotImplementedError(
            "JsonWriter.write() is not yet implemented - roadmap S3."
        )
