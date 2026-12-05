# Peyro Summarizer Plugin

AI-powered document summarization plugin. It uses the `google/flan-t5-small` model through Hugging Face Transformers.

## Features

- Summarizes documents using a local Flan-T5 model
- Distributed as a prebuilt Python wheel (`.whl`) through GitHub Releases
- Takes in path of type string

## Requirements

- Python 3.9 or newer
- Dependencies (installed automatically): `PyMuPDF`, `unstructured`, `transformers`, `sentencepiece`, `torch`

## Installation

Run on yoyr terminal

```bash
pip install peyro_summarizer
```

To upgrade

```bash
pip install --upgrade peyro_summarizer
```

## First run

The first time the plugin loads, it downloads the `google/flan-t5-small` model from Hugging Face and caches it (by default in `~/.cache/huggingface`). Later runs load from the cache without needing a network connection. To change the cache location, set the `HF_HOME` environment variable.

## Usage

```python
from peyro_summarizer.run import summarizer
import asyncio

plugin = asyncio.run(summarizer(path))
if plugin["success"]:
    result = plugin.get("path)
    print(result)
#prints the path of where the summary is stored
```

### Input

It takes in the full path of where tge document
is stored on your device

### Output

{
    "message": "...",
    "path": "..." or None,
    "success": bool or None,
}

path key contains the path where it's stored on
your device


## Development

Clone the repo and install in editable mode with the dev tools:

```bash
git clone https://github.com/jarviskrost2000-wq/summarizer-plugin.git
cd src
pip install -e ".[dev]"
```

The dev extras include `pytest` and `ruff`.

### Building the wheel

Builds run on GitHub Actions:

- **Push to `dev`:** builds the wheel, runs a smoke test (installs it in a clean environment and imports it), and uploads it as a workflow artifact.
- **Push a tag like `v*.*.*v`:** does the same, and also publishes the package to a GitHub Release.

To release a new version:

```bash
# 1. Update `version` in pyproject.toml
# 2. Commit, then tag and push
# 3. Versions must be cross checked before push to prevent overwrite
git tag v*.*.*
git push origin v*.*.*
```

## Project structure

```text
src/
├── .github/workflows/build-wheel.yml
├── pyproject.toml
└── src/peyro_summarizer/
    └── inference.py
    |__ chunk.py
    |__ config.py
    |__ pdf_exporter.py
    |__ __init__.py
    |__ run.py
    |__ models/
         |__ model_manager.py
```

## License

Peyro

## Author

Jarvis
