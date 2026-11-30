from io import BytesIO

import cairosvg
import pytest
from PIL import Image

from imgutils.convert import ConvertError, convert, main


@pytest.fixture
def png(tmp_path):
    p = tmp_path / "a.png"
    Image.new("RGBA", (4, 4), (255, 0, 0, 0)).save(p)
    return p


def test_convert_default_dir(png):
    out = convert(png, "jpeg")
    assert out == png.parent / "a.jpg"
    with Image.open(out) as im:
        assert im.format == "JPEG"
        assert im.getpixel((0, 0))[:3] == (255, 255, 255)


def test_output_dir_created(png, tmp_path):
    out = convert(png, "webp", tmp_path / "x" / "y")
    assert out.exists()


def test_missing_input(tmp_path):
    with pytest.raises(ConvertError):
        convert(tmp_path / "no.png", "jpeg")


def test_directory_input(tmp_path):
    with pytest.raises(ConvertError):
        convert(tmp_path, "jpeg")


def test_unsupported_format(png):
    with pytest.raises(ConvertError, match="unsupported output"):
        convert(png, "xyz")


def test_same_format(png):
    with pytest.raises(ConvertError, match="already"):
        convert(png, "PNG")


def test_not_an_image(tmp_path):
    f = tmp_path / "t.png"
    f.write_text("hello")
    with pytest.raises(ConvertError, match="not a valid image"):
        convert(f, "jpeg")


def test_overwrite(png):
    convert(png, "bmp")
    with pytest.raises(ConvertError, match="overwrite"):
        convert(png, "bmp")
    convert(png, "bmp", overwrite=True)


def test_output_dir_is_file(png, tmp_path):
    f = tmp_path / "f"
    f.write_text("x")
    with pytest.raises(ConvertError, match="not a directory"):
        convert(png, "jpeg", f)


def test_main_exit_codes(png, capsys):
    assert main(["-i", str(png), "-f", "gif"]) == 0
    assert main(["-i", str(png), "-f", "png"]) == 1
    assert "error:" in capsys.readouterr().err


def test_main_overwrite_short_option(png, capsys):
    convert(png, "gif")
    assert main(["-i", str(png), "-f", "gif", "-w"]) == 0
    assert "a.gif" in capsys.readouterr().out


def test_convert_svg_to_png(tmp_path):
    svg = tmp_path / "vector.svg"
    svg.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="8" height="6">'
        '<rect width="8" height="6" fill="red"/></svg>'
    )

    out = convert(svg, "png")

    with Image.open(out) as image:
        assert image.size == (8, 6)
        assert image.getpixel((0, 0)) == (255, 0, 0)


def test_convert_png_to_svg(png):
    out = convert(png, "svg")

    assert out.read_text().startswith('<svg xmlns="http://www.w3.org/2000/svg"')
    with Image.open(BytesIO(cairosvg.svg2png(url=str(out)))) as rendered:
        assert rendered.size == (4, 4)


def test_invalid_svg(tmp_path):
    svg = tmp_path / "invalid.svg"
    svg.write_text("<svg>")

    with pytest.raises(ConvertError, match="not a valid image"):
        convert(svg, "png")
