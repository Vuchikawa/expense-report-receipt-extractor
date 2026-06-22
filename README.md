# Expense Report Receipt Extractor

This project extracts expenses from receipt images using a local Ollama model through LangChain agents. It scans the `data/` folder, sends each supported image to a receipt extraction subagent, and writes the final structured result to `output/expenses.csv`.

## What It Does

- Reads receipt images from `data/`.
- Supports `.jpg`, `.jpeg`, and `.png` files.
- Uses a supervisor agent to coordinate one extraction per image.
- Uses a receipt subagent to extract the filename, a short description, and the final paid amount.
- Saves the consolidated result as a CSV file.
- Includes a helper script to convert `.heic` images to `.png`.

## Project Structure

```text
.
|-- data/                         # Input receipt images
|-- output/                       # Generated CSV files
|-- scripts/
|   `-- convert_heic_to_png.py    # Optional HEIC to PNG converter
|-- src/
|   `-- app/
|       |-- agents/               # Supervisor and receipt subagent
|       |-- config/               # Paths and Ollama model configuration
|       |-- prompts/              # Agent prompts
|       |-- tools/                # LangChain tools used by the supervisor
|       |-- utils/                # Image helpers and Pydantic models
|       `-- main.py               # Main application entry point
|-- environment.yml               # Conda environment definition
|-- requirements.txt              # pip dependencies
`-- README.md
```

## Requirements

- Python 3.12
- Ollama running locally or reachable through `OLLAMA_BASE_URL`
- A local Ollama model that can process receipt images and work with the LangChain agent flow

The default model configured in the project is:

```text
gemma4:12b
```

You can override it with the `OLLAMA_MODEL` environment variable.

## Setup

### pip

Create and activate a virtual environment, then install the dependencies:

```powershell
pip install -r requirements.txt
```

## Ollama Configuration

Make sure Ollama is running and the selected model is available:

```powershell
ollama pull gemma4:12b
```

Optional environment variables:

```powershell
$env:OLLAMA_MODEL = "gemma4:12b"
$env:OLLAMA_BASE_URL = "http://localhost:11434"
```

If `OLLAMA_BASE_URL` is not set, LangChain uses its default Ollama connection
settings.

## Usage

Place receipt images in the `data/` folder:

```text
data/
|-- receipt-001.png
|-- receipt-002.jpg
`-- receipt-003.jpeg
```

Run the extractor:

```powershell
python src\app\main.py
```

The generated CSV is saved to:

```text
output/expenses.csv
```

The CSV contains one row per receipt with these fields:

- `filename`
- `description`
- `value`

## Converting HEIC Images

If your receipts are in `.heic` format, convert them to `.png` first:

```powershell
python scripts\convert_heic_to_png.py --input data
```

To remove the original `.heic` files after successful conversion:

```powershell
python scripts\convert_heic_to_png.py --input data --remove-original
```

## Notes

- The application currently processes only image files, not PDFs.
- The `description` field is capped at 60 characters.
- The `value` field is normalized to a numeric value before writing the CSV.
- The quality of the output depends on the selected Ollama model and the readability of the receipt images.

## References

- [LangChain subagents](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents)
- [LangChain structured output](https://docs.langchain.com/oss/python/langchain/structured-output)
