# Design
`imgutils.convert`: `parse_args` -> `validate` (raises `ConvertError`) -> `convert`. `main` maps `ConvertError` to stderr + exit code 1 (argparse errors exit 2).
Format detection uses `PIL.Image.open(...).format` (content-based). Format aliases normalised via a `FORMATS` map name -> (Pillow format, extension).
