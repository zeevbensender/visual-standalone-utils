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
Supported formats: svg, png, jpeg/jpg, webp, bmp, gif, tiff/tif. SVG input is rasterized; raster input converted to SVG is embedded as a PNG image. See `docs/` for specs.
