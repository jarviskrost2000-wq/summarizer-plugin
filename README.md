# Peyro Summarizer Plugin

AI-powered document summarization plugin for <HOST_APP_NAME>. It uses the `google/flan-t5-small` model through Hugging Face Transformers.

## Features

- Summarizes documents using a local Flan-T5 model
- Distributed as a prebuilt Python wheel (`.whl`) through GitHub Releases
- Takes in path of type Path

## Requirements

- Python 3.9 or newer
- Dependencies (installed automatically): `PyMuPDF`, `unstructured`, `transformers`, `sentencepiece`, `torch`

## Installation

Add the wheel URL from the [Releases page](https://github.com/jarviskrost2000-wq/summarizer-plugin/releases) to your host app's `requirements.txt`:

```text
peyro-summarizer-plugin @ https://github.com/jarviskrost2000-wq/summarizer-plugin/releases/download/v0.1.0/peyro_summarizer_plugin-0.1.0-py3-none-any.whl
```

Then install:

```bash
pip install -r requirements.txt
```

To upgrade, change the version in the URL (both the tag and the filename) and run the install again.

## First run

The first time the plugin loads, it downloads the `google/flan-t5-small` model from Hugging Face and caches it (by default in `~/.cache/huggingface`). Later runs load from the cache without needing a network connection. To change the cache location, set the `HF_HOME` environment variable.

## Usage

```python
from peyro_summarizer.run import summarizer

plugin = summarizer(path)
result = plugi.get("path)
print(result)
#prints the path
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

### Example

```python
<A_REAL_WORKING_EXAMPLE>
```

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
- **Push a tag like `v0.1.0`:** does the same, and also publishes the wheel to a GitHub Release.

To release a new version:

```bash
# 1. Update `version` in pyproject.toml
# 2. Commit, then tag and push
git tag v0.1.1
git push origin v0.1.1
```

You can also build locally:

```bash
python -m pip install build
python -m build --wheel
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