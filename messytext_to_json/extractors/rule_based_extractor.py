"""Deterministic, rule-based extraction (regex + keyword rules).

Chosen as the first extractor because it is easy to read, debug and unit test.
It is the place where the project-specific knowledge lives ("a total usually
starts with 'Total:' ...").
"""

from __future__ import annotations

from ..models import FieldDict, RawDocument
from .base import BaseExtractor


class RuleBasedExtractor(BaseExtractor):
    """Finds fields in messy text using regular expressions and keywords.

    Roadmap S5. Start with ONE document type and only a handful of fields; add
    more rules once the first ones work.
    """

    name = "rule-based"

    def extract(self, document: RawDocument) -> FieldDict:
        # TODO (S5): implement me.
        #   1. Decide the target fields for the first document type
        #      (example: vendor, invoice_number, date, total_amount).
        #   2. Write small, named regex patterns (module-level constants) and
        #      apply them to document.text.
        #   3. Normalise values (strip spaces, parse numbers/dates).
        #   4. Return only the fields that were actually found.
        raise NotImplementedError(
            "RuleBasedExtractor.extract() is not yet implemented - roadmap S5."
        )
