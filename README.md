# MessyText → Structured JSON

Read messy, human-written documents (plain text or PDF) and convert them into clean,
structured **JSON** files in a separate output folder.

> **Status: boilerplate / skeleton only.**
> The folders, classes and command line entry point are in place, but the real parsing
> logic is deliberately left as `NotImplementedError` so it can be built (and learned)
> step by step.

---

## What the project will do

```
Input-MessyDocs/            Output-StructuredJson/
  letter.txt        ──▶       letter.json
  invoice.pdf       ──▶       invoice.json
```

* **Input** – one or more `.txt` / `.pdf` documents in `Input-MessyDocs/`.
* **Processing** – read the file → extract text → pull out meaningful fields → normalize them.
* **Output** – one pretty-printed `.json` file per input document in `Output-StructuredJson/`.

---

## Project layout

```
MessyText-To-StructuredJson/
├── README.md                        ← you are here
├── requirements.txt                 ← runtime deps (python-dotenv)
├── .gitignore
├── .env.example                     ← template for local secrets (safe to commit)
├── Input-MessyDocs/                 ← drop your messy .txt / .pdf files here
├── Output-StructuredJson/           ← generated JSON files land here
└── messytext_to_json/               ← the Python package (skeleton)
    ├── __init__.py
    ├── __main__.py                  ← allows: python -m messytext_to_json
    ├── cli.py                       ← argument parsing + entry point
    ├── config.py                    ← Settings: where input/output folders are
    ├── models.py                    ← RawDocument, StructuredRecord
    ├── pipeline.py                  ← ConversionPipeline: the glue
    ├── document_loaders/            ← file  → RawDocument
    │   ├── __init__.py              ← default_loaders() / find_loader()
    │   ├── base.py                  ← DocumentLoader (abstract)
    │   ├── text_loader.py           ← TextLoader
    │   └── pdf_loader.py            ← PdfLoader
    ├── extractors/                  ← RawDocument → dict of fields
    │   ├── __init__.py
    │   ├── base.py                  ← BaseExtractor (abstract)
    │   └── rule_based_extractor.py  ← RuleBasedExtractor
    └── writers/                     ← StructuredRecord → .json file
        ├── __init__.py
        └── json_writer.py           ← JsonWriter
```

---

## Setup

Requires **Python 3.10+** (developed on 3.13). No third-party packages yet.

```bash
# from the project root
python -m venv .venv
.venv\Scripts\activate        # Windows (cmd / PowerShell)
# source .venv/bin/activate   # macOS / Linux

python -m pip install -r requirements.txt
```

---

## Configuration & secrets (safety rules only, for now)

Nothing needs a key today — the rule-based pipeline is fully local. Credentials only
become relevant for the optional LLM extractor (roadmap step S11).

**The protection is in place from day one; the loading code is not** (planned step S1b):

* `.env` and `.env.*` (e.g. `.env.local`) are **git-ignored**; only `.env.example` is
  committed. A real key therefore cannot be added to the repository by accident.
* `.env.example` is the template — create your local copy with
  `copy .env.example .env` (bash: `cp .env.example .env`). It declares
  `MESSYTEXT_INPUT_DIR`, `MESSYTEXT_OUTPUT_DIR`, `LLM_PROVIDER`, `LLM_MODEL`, `LLM_API_KEY`.
* Intended precedence: **CLI flag > environment/`.env` > built-in default**, and real
  environment variables win over `.env` values. Enforced once S1b lands.
* Reading `.env` (python-dotenv), masked display and `MissingSecretError` are **not
  written yet** — that is step S1b, built together step by step.

> **Never put a real key in a committed file.** If one ever lands in git history, rotate
> it — deleting the file is not enough, the secret stays in the history.

---

## Try the skeleton

```bash
# show the CLI options
python -m messytext_to_json --help

# list the documents the pipeline *would* convert
python -m messytext_to_json --list

# point it at other folders (optional)
python -m messytext_to_json --input-dir some\folder --output-dir some\output
```

The repo ships ten synthetic documents in `Input-MessyDocs/` - a clean invoice, an
OCR-scrambled receipt, a customer email in `.txt` and `.pdf`, a vendor letter, a standup
note, plus `.docx` / `.log` fixtures for the "unsupported type" paths. They contain no real
data, so the commands below work on a fresh clone.

Right now a real conversion stops with a single plain line and exit code **3**:

```
ConversionPipeline.run() is not yet implemented - roadmap S6.
```

Each `roadmap S<n>` id names the development step that will implement that piece.

### Point at a file, or at a folder

```bash
# convert everything in the input folder (the default)
python -m messytext_to_json

# convert ONE file from the input folder
python -m messytext_to_json invoice.txt

# a folder path: convert every supported file inside it
python -m messytext_to_json "D:\invoices"

# a file path anywhere on disk: convert just that file
python -m messytext_to_json "D:\invoices\invoice_0042.pdf"

# preview the selection first - works with every form above
python -m messytext_to_json --list invoice.txt
```

**Ruling:** a **file** converts that one file; a **folder** converts every supported file
inside it; nothing given means the input folder (`Input-MessyDocs/` or `--input-dir`).
Output always goes to `--output-dir`.

> ℹ️ **Implemented as step S1c.** `--list` previews the same selection, a target that
> matches nothing is reported (exit code 1) together with the documents that *are*
> available, and an unsupported type lists the accepted extensions.

### Exit codes

| Code | Meaning |
| --- | --- |
| `0` | The requested work happened: files were converted, or `--list` found documents |
| `1` | A problem was reported and nothing was converted - target not found, unsupported type, or nothing supported in the folder |
| `2` | Bad command line (argparse) |
| `3` | Conversion is still a stub - `run()` is not implemented yet (roadmap S2-S6) |

An empty selection exits `1`, not `0`, so a script or CI job can tell "nothing matched"
from "worked fine".

---

## How the pieces fit together

```
                    ┌─────────────────┐
  Input-MessyDocs/  │  DocumentLoader │   .txt → TextLoader
   letter.txt  ───▶ │  (text_loader / │ ──▶ RawDocument(source_path, text, metadata)
   invoice.pdf      │   pdf_loader)   │
                    └─────────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  BaseExtractor  │   RuleBasedExtractor (later: LLM extractor)
                    │   .extract()    │ ──▶ {"vendor": "...", "total": 42.5, ...}
                    └─────────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ StructuredRecord│   models.py – the shape of our JSON output
                    └─────────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │   JsonWriter    │ ──▶ Output-StructuredJson/letter.json
                    └─────────────────┘

ConversionPipeline ties them together:  load → extract → structure → write
```

### Class map

| Class / function | File | Responsibility |
| --- | --- | --- |
| `Settings` | `config.py` | Holds the input/output folder paths, creates them if missing. |
| `RawDocument` | `models.py` | Raw text + metadata of one source file. |
| `StructuredRecord` | `models.py` | The structured result for one document (becomes the JSON). |
| `DocumentLoader` | `document_loaders/base.py` | Abstract: `can_load(path)`, `load(path) -> RawDocument`. |
| `TextLoader` | `document_loaders/text_loader.py` | `.txt` / `.text` files. |
| `PdfLoader` | `document_loaders/pdf_loader.py` | `.pdf` files (text layer, not OCR). |
| `default_loaders()` / `find_loader()` | `document_loaders/__init__.py` | Loader registry + file-type lookup. |
| `BaseExtractor` | `extractors/base.py` | Abstract: `extract(RawDocument) -> dict`. |
| `RuleBasedExtractor` | `extractors/rule_based_extractor.py` | Regex / keyword based field extraction. |
| `JsonWriter` | `writers/json_writer.py` | Writes `StructuredRecord` to `<output_dir>/<name>.json`. |
| `ConversionPipeline` | `pipeline.py` | Discover files, run the steps, return written paths. |
| `main()` | `cli.py` | Command line parsing and error reporting. |

