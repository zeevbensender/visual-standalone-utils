"""Convert an image file to a different format."""
import argparse
import sys
from pathlib import Path

from PIL import Image, UnidentifiedImageError

FORMATS = {
    "png": ("PNG", ".png"),
    "jpeg": ("JPEG", ".jpg"),
    "jpg": ("JPEG", ".jpg"),
    "webp": ("WEBP", ".webp"),
    "bmp": ("BMP", ".bmp"),
    "gif": ("GIF", ".gif"),
    "tiff": ("TIFF", ".tiff"),
    "tif": ("TIFF", ".tiff"),
}
NO_ALPHA = {"JPEG", "BMP"}


class ConvertError(Exception):
    pass


def parse_args(argv=None):
    p = argparse.ArgumentParser(prog="img-convert", description=__doc__)
    p.add_argument("-i", "--input", required=True, help="path to the input image")
    p.add_argument("-f", "--format", required=True, help="target format: " + ", ".join(sorted(FORMATS)))
    p.add_argument("-o", "--output-dir", help="output directory (default: input file's directory)")
    p.add_argument("-w", "--overwrite", action="store_true", help="overwrite existing output file")
    return p.parse_args(argv)


def validate(input_path, fmt, output_dir, overwrite):
    """Return (pillow_format, output_path) or raise ConvertError."""
    src = Path(input_path)
    if not src.exists():
        raise ConvertError(f"input path does not exist: {src}")
    if not src.is_file():
        raise ConvertError(f"input path is not a file: {src}")
    key = fmt.strip().lower().lstrip(".")
    if key not in FORMATS:
        raise ConvertError(f"unsupported output format '{fmt}'; supported: {', '.join(sorted(FORMATS))}")
    target, ext = FORMATS[key]
    try:
        with Image.open(src) as img:
            source_format = img.format
    except UnidentifiedImageError:
        raise ConvertError(f"input is not a valid image: {src}")
    except OSError as e:
        raise ConvertError(f"cannot read input '{src}': {e}")
    if source_format not in {v[0] for v in FORMATS.values()}:
        raise ConvertError(f"unsupported input format: {source_format}")
    if source_format == target:
        raise ConvertError(f"input is already in {target} format")
    out_dir = Path(output_dir) if output_dir else src.parent
    if out_dir.exists() and not out_dir.is_dir():
        raise ConvertError(f"output path is not a directory: {out_dir}")
    out = out_dir / (src.stem + ext)
    if out.exists() and not overwrite:
        raise ConvertError(f"output file exists (use --overwrite): {out}")
    return target, out


def convert(input_path, fmt, output_dir=None, overwrite=False):
    target, out = validate(input_path, fmt, output_dir, overwrite)
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(input_path) as img:
            img.seek(0)
            img.load()
            if target in NO_ALPHA and (img.mode in ("RGBA", "LA", "PA") or "transparency" in img.info):
                rgba = img.convert("RGBA")
                bg = Image.new("RGB", rgba.size, (255, 255, 255))
                bg.paste(rgba, mask=rgba.getchannel("A"))
                img = bg
            elif target == "JPEG" and img.mode not in ("RGB", "L", "CMYK"):
                img = img.convert("RGB")
            elif target == "BMP" and img.mode not in ("1", "L", "P", "RGB"):
                img = img.convert("RGB")
            img.save(out, format=target)
    except (OSError, ValueError, Image.DecompressionBombError) as e:
        raise ConvertError(f"conversion failed: {e}")
    return out


def main(argv=None):
    args = parse_args(argv)
    try:
        out = convert(args.input, args.format, args.output_dir, args.overwrite)
    except ConvertError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
