# Requirements: img-convert
Arguments:
- `--input` / `-i` (required): path to input image.
- `--format` / `-f` (required): target format (e.g. svg, png, jpeg, webp, bmp, gif, tiff).
- `--output-dir` / `-o` (optional): defaults to the input file's directory.
- `-w` / `--overwrite` (optional flag, default false).

Validation:
1. Input exists, is a regular file, is readable.
2. Target format is supported.
3. Target format differs from input format.
4. Input is a valid, supported image (detected by content, not extension).
5. Output dir exists (or is creatable) and is a directory.
6. Output file does not exist unless `--overwrite`.
7. Lossy-to-alpha cases (e.g. RGBA -> JPEG) are handled by flattening onto white.
8. SVG input is rasterized to the requested raster format; raster input converted to SVG is embedded as PNG.

Then convert and save as `<input stem>.<ext>` in the output dir. Exit 0 on success, non-zero with message on stderr otherwise.
