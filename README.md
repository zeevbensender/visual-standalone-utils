# visual-standalone-utils
## Setup
```
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## img-convert
```
img-convert --input photo.png --format jpeg [--output-dir out/] [-w|--overwrite]
```
Supported formats: png, jpeg/jpg, webp, bmp, gif, tiff/tif. See `docs/` for specs.
