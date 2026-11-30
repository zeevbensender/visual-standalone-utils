# Open questions (resolved with defaults; reopen if you disagree)
- [x] Argument style? Named long options (`--input`, `--format`, `--output-dir`, `--overwrite`).
- [x] Supported formats? png, jpeg (jpg alias), webp, bmp, gif, tiff.
- [x] Output filename? Input stem + target extension (`jpeg` -> `.jpg`, `tiff` -> `.tiff`).
- [x] Alpha to non-alpha formats? Flatten onto white background.
- [x] Output dir missing? Create it.
- [x] Multi-frame images? Only first frame is converted.
- [x] Python version management? `.python-version` (pyenv/uv) + `pyproject.toml`.
