"""Command line interface: ``python -m messytext_to_json [options]``.

The CLI is intentionally thin - it parses arguments, builds Settings and the
pipeline, and reports what happened. All real work belongs in the package.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

from .config import DEFAULT_INPUT_DIR, DEFAULT_OUTPUT_DIR, SUPPORTED_EXTENSIONS, Settings
from .document_loaders import find_loader
from .pipeline import ConversionPipeline


# Process exit codes. 0 = everything asked for happened; 1 = a problem was
# reported and nothing was converted (or nothing matched at all); 2 is left to
# argparse for a bad command line; 3 = the pipeline is still a stub (S2-S6).
EXIT_OK = 0
EXIT_NOTHING_DONE = 1
EXIT_NOT_IMPLEMENTED = 3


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
        "target",
        nargs="?",
        type=Path,
        default=None,
        help="one file or one folder to convert (default: every supported file in --input-dir)",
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


def _resolve_target(
    target: Path | None,
    input_dir: Path,
) -> tuple[Path | None, Path | None]:
    """Work out the folder to scan and, optionally, the single file to convert.

    Roadmap S1c - the five cases are described in docs/private/Project plan.md
    section 7. Returns ``(folder_to_scan, single_file_only)``; a target that
    matches nothing gives ``(None, None)`` so the caller can report it.
    """
    folder: Path | None = input_dir
    single_file_only: Path | None = None
    target = target.expanduser() if target is not None else None
    if target is not None:
        if target.is_dir():
            folder = target
        elif target.is_file():
            folder, single_file_only = target.parent, target
        else:
            candidate = input_dir / target
            if candidate.is_dir():
                folder = candidate
            elif candidate.exists():
                single_file_only = candidate
            else:
                folder = None
    if folder is not None:
        folder = folder.expanduser().resolve()
    if single_file_only is not None:
        single_file_only = single_file_only.expanduser().resolve()
    return folder, single_file_only


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    args = build_parser().parse_args(argv)

    input_dir = args.input_dir.expanduser().resolve()
    output_dir = args.output_dir.expanduser().resolve()

    folder, single_file_only = _resolve_target(args.target, input_dir)

    if folder is None:
        print(f"Not found: {args.target}")
        available = ConversionPipeline.default(
            Settings(input_dir=input_dir, output_dir=output_dir)
        ).iter_input_files()
        if available:
            print(f"Available documents in {input_dir}:")
            for path in available:
                print(f"  - {path.name}")
        else:
            print(f"No supported documents found in {input_dir}")
            print(f"Supported extensions: {', '.join(SUPPORTED_EXTENSIONS)}")
        return EXIT_NOTHING_DONE

    settings = Settings(input_dir=folder, output_dir=output_dir)
    settings.ensure_dirs()
    pipeline = ConversionPipeline.default(settings)

    if args.verbose:
        print(f"input  : {settings.input_dir}")
        print(f"output : {settings.output_dir}")
        if single_file_only is not None:
            print(f"target : {single_file_only}")

    if (
        single_file_only is not None
        and find_loader(single_file_only, pipeline.loaders) is None
    ):
        print(f"Unsupported document type: {single_file_only.name}")
        print(f"Supported extensions: {', '.join(SUPPORTED_EXTENSIONS)}")
        return EXIT_NOTHING_DONE

    files = pipeline.iter_input_files(single_file_only=single_file_only)

    if args.list:
        if not files:
            print(f"No supported documents found in {settings.input_dir}")
            print(f"Supported extensions: {', '.join(SUPPORTED_EXTENSIONS)}")
            return EXIT_NOTHING_DONE
        print(f"{len(files)} document(s) would be converted:")
        for path in files:
            print(f"  - {path.name}")
        return EXIT_OK

    if not files:
        print(f"No supported documents found in {settings.input_dir}")
        print(f"Supported extensions: {', '.join(SUPPORTED_EXTENSIONS)}")
        return EXIT_NOTHING_DONE

    try:
        written = pipeline.run()
    except NotImplementedError as exc:
        print(str(exc))
        return EXIT_NOT_IMPLEMENTED

    for path in written:
        print(f"wrote {path}")
    return EXIT_OK
