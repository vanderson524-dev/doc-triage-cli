# doc-triage-cli

A lightweight, open-source Python CLI and library for automated PDF document triage, key-clause extraction, and structured JSON/Markdown reporting.

## Overview
Parsing multi-page technical documents, contracts, and policy PDFs often requires repetitive manual review. `doc-triage-cli` extracts raw text cleanly, segments sections, and structures critical metadata into machine-readable formats ready for downstream automation workflows.

## Features
- **Fast PDF Text Extraction:** Clean page-by-page parsing with metadata preservation.
- **Rule & Pattern Triage:** Built-in regex and keyword classifiers for dates, monetary values, obligations, and deadlines.
- **Structured Output:** Exports results to clean `JSON` or summary `Markdown` reports.
- **Zero-Bloat Architecture:** Minimal dependencies for easy integration into local AI agents and pipelines.

## Installation

```bash
git clone [https://github.com/SEU-USUARIO/doc-triage-cli.git](https://github.com/SEU-USUARIO/doc-triage-cli.git)
cd doc-triage-cli
pip install -r requirements.txt
