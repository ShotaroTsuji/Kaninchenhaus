from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from palette import Palette


def rgb_to_iterm2_rgb(rgb: list[int]) -> dict[str, float | str]:
    """
    Convert 16 bit RGB values to iTerm2 profile dictionary

    `rgb` is a list of `int`s, which consists of RGB values ranging from 0 to 255.

    This function returns a `dict` in the format of (maybe) serialized `NSColor` object.

    iTerm2 requires `"Color Space"` key to interpret color values correctly.
    https://gitlab.com/gnachman/iterm2/-/issues/5917
    https://github.com/mbadolato/iTerm2-Color-Schemes/blob/ed2d5b967a5a3ef1afdfe6907a1d071c5a753323/schemes/Abernathy.itermcolors
    """
    [r, g, b] = rgb
    return {
        "Green Component": g / 255.0,
        "Red Component": r / 255.0,
        "Blue Component": b / 255.0,
        "Color Space": "sRGB",
    }


class ConvertToXfce4:
    def __init__(self, palette: Palette):
        self.palette = palette

    def generate(self) -> str:
        def color(name: str) -> str:
            return "#" + bytes(self.palette.truecolor_rgb(name)).hex()

        # Xfce Terminal expects the eight normal ANSI colors followed by the bright ones.
        names = ("black", "red", "green", "yellow", "blue", "magenta", "cyan", "white")
        colors = [color(f"{level}-{name}") for level in ("dim", "bright") for name in names]
        return "\n".join([
            "[Scheme]",
            f"Name={self.palette.name}",
            f"ColorForeground={color('dim-white')}",
            f"ColorBackground={color('background-color')}",
            f"ColorCursor={color('dim-white')}",
            "ColorCursorUseDefault=FALSE",
            f"ColorPalette={';'.join(colors)}",
        ])


class ConvertToiTerm2:
    palette: Palette

    def __init__(self, palette: Palette):
        self.palette = palette

    def generate(self) -> dict[str, dict[str, float | str]]:
        colors = {
            "Ansi 0 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("dim-black")),
            "Ansi 1 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("dim-red")),
            "Ansi 2 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("dim-green")),
            "Ansi 3 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("dim-yellow")),
            "Ansi 4 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("dim-blue")),
            "Ansi 5 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("dim-magenta")),
            "Ansi 6 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("dim-cyan")),
            "Ansi 7 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("dim-white")),
            "Ansi 8 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("bright-black")),
            "Ansi 9 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("bright-red")),
            "Ansi 10 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("bright-green")),
            "Ansi 11 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("bright-yellow")),
            "Ansi 12 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("bright-blue")),
            "Ansi 13 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("bright-magenta")),
            "Ansi 14 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("bright-cyan")),
            "Ansi 15 Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("bright-white")),
            "Background Color": rgb_to_iterm2_rgb(self.palette.background_color_rgb()),
            "Foreground Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("dim-white")),
            "Cursor Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("dim-white")),
            "Cursor Text Color": rgb_to_iterm2_rgb(self.palette.truecolor_rgb("bright-white")),
        }
        return colors
