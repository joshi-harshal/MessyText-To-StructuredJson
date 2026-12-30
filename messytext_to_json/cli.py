"""Command line interface: ``python -m messytext_to_json [options]``.

The CLI is intentionally thin - it parses arguments, builds Settings and the
pipeline, and reports what happened. All real work belongs in the package.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

from .config import DEFAULT_INPUT_DIR, DEFAULT_OUTPUT_DIR, SUPPORTED_EXTENSIONS, Settings
from .pipeline import ConversionPipeline


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser (kept separate so it is easy to test)."""
    parser = argparse.ArgumentParser(
        prog="messytext_to_json",
        description=(
            "Convert messy .txt / .pdf documents into structured JSON files. "
            "(Boilerplate build: conversion logic is not implemented yet.)"
        ),
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=DEFAULT_INPUT_DIR,
        help=f"folder with the documents to convert (default: {DEFAULT_INPUT_DIR})",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help=f"folder that receives the JSON files (default: {DEFAULT_OUTPUT_DIR})",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="only list the documents that would be converted, then exit",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="print extra detail while working",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    args = build_parser().parse_args(argv)

    settings = Settings(
        input_dir=args.input_dir.expanduser().resolve(),
        output_dir=args.output_dir.expanduser().resolve(),
    )
    settings.ensure_dirs()
    pipeline = ConversionPipeline.default(settings)

    if args.verbose:
        print(f"input  : {settings.input_dir}")
        print(f"output : {settings.output_dir}")

    files = pipeline.iter_input_files()

    if args.list:
        if not files:
            print(f"No supported documents found in {settings.input_dir}")
            print(f"Supported extensions: {', '.join(SUPPORTED_EXTENSIONS)}")
            return 0
        print(f"{len(files)} document(s) would be converted:")
        for path in files:
            print(f"  - {path.name}")
        return 0

    if not files:
        print(f"No supported documents found in {settings.input_dir}")
        print(f"Supported extensions: {', '.join(SUPPORTED_EXTENSIONS)}")
        return 0

    try:
        written = pipeline.run()
    except NotImplementedError as exc:
        print(str(exc))
        return 0

    for path in written:
        print(f"wrote {path}")
    return 0
