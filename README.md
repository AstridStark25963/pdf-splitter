# PDF Page Splitter (GUI)

A small Windows-friendly GUI tool to split each page of a PDF into equal horizontal parts (default 3). Output is saved alongside the source file with the pattern `<name>_split_<n>.pdf`.

## Features
- GUI workflow: Open app → Select PDF → Choose part count (>=2) → Output.
- Keeps page order top-to-bottom per source page: `1-1, 1-2, 1-3, 2-1, 2-2, 2-3, ...`.
- Works offline; no cloud dependencies.

## Requirements (for running from source)
- Python 3.8+
- PyMuPDF (pymupdf)
- Tkinter (ships with standard Python on Windows)

Install deps in a clean virtual environment:
```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install --upgrade pip
pip install pymupdf
```

## Run from source
```bash
python pdf_split_gui.py
```

## Build a single-file EXE (PyInstaller)
Install PyInstaller in the same clean venv:
```bash
pip install pyinstaller
```

Build (no console window, single file):
```bash
pyinstaller --noconsole --onefile --name PDFSplitter --clean pdf_split_gui.py
```

The EXE will be in `dist/PDFSplitter.exe`. Distribute just that file to end users (they do not need Python installed).

### Notes on size
- A ~20–25 MB single-file EXE is normal due to PyMuPDF’s native components.
- Optional tweaks: add `--strip` (minor impact) or UPX if acceptable in your environment (may trigger AV flags).

## Usage
1. Launch the app (or `PDFSplitter.exe`).
2. Click **Browse...** to select a PDF.
3. Set **Parts** (integer >= 2, default 3).
4. Click **Output**.
5. Result is saved next to the original as `name_split_<parts>.pdf`.

## Troubleshooting
- If the output is empty or an error appears, verify the PDF is not password-protected.
- Very large PDFs: splitting many pages into many parts can produce large outputs; try smaller part counts.
- If you see DPI/rotation issues, ensure the source PDF is properly oriented; the tool slices by geometric boxes, preserving original rotation.

## License
MIT
