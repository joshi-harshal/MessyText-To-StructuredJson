"""Extractor implementations and the shared base class."""

from __future__ import annotations

from .base import BaseExtractor
from .rule_based_extractor import RuleBasedExtractor

__all__ = ["BaseExtractor", "RuleBasedExtractor"]
