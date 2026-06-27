# google-doc-type

Simulates human typing in Google Docs so the edit history looks natural.

## How it works

Types text character by character with randomized delays, pauses after punctuation, and longer breaks between sentences — mimicking real typing patterns.

## Usage

```bash
uv sync
uv run type_into_doc.py
```

Then follow the prompts:
- **0** — use text hardcoded in `TEXT` variable, or pass it as a CLI argument
- **1** — load from a `.docx` file (preserves indentation and line breaks)
- **2** — load from a `.pdf` file (preserves line breaks)
- **3** — load from a `.txt` file

After selecting, you have **8 seconds** to switch to your browser and click inside the Google Doc before typing begins.
## Requirements

- Python 3.10+

```bash
uv sync
```

**Linux only:** install `xclip` for non-ASCII character support:

```bash
sudo apt install xclip
```
