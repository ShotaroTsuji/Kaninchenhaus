# Kaninchenhaus

## Palette script usage

The palette scripts read `palette/db.json` and generate palette previews, iTerm2 or Xfce Terminal
theme files. Run `palette.py` from the `palette` directory because it reads
`db.json` from the current working directory.

```sh
cd palette
```

By default, `palette.py` uses the `KaninchenhausDark` object in `db.json`. To use
another top-level palette object, pass `--palette`. Separate names with commas
to render multiple palettes side by side.

```sh
python3 palette.py --palette KaninchenhausDark render
python3 palette.py --palette KaninchenhausLight render
python3 palette.py --palette KaninchenhausDark,KaninchenhausLight render
```

### Preview in a browser

Start a local HTTP server for the palette preview.

```sh
python3 palette.py run
```

Then open:

```text
http://localhost:8000/
http://localhost:8000/truecolor
http://localhost:8000/xterm
```

`/truecolor` and `/xterm` render terminal-like previews with each palette's own
background color and sample text in each palette color. Start the server with a
comma-separated `--palette` value to compare themes in the browser.

### Render HTML

Print the palette preview HTML to standard output.

```sh
python3 palette.py render
```

To write it to a file:

```sh
python3 palette.py render > palette.html
```

### Generate iTerm2 colors

Print an iTerm2 `.itermcolors` plist to standard output.

```sh
python3 palette.py iterm-colors
```

To update the theme file:

```sh
python3 palette.py --palette KaninchenhausDark iterm-colors > "../themes/Kaninchenhaus Dark.itermcolors"
python3 palette.py --palette KaninchenhausLight iterm-colors > "../themes/Kaninchenhaus Light.itermcolors"
```

### Xfce Terminal

To install both presets for your user, run the following from the `palette`
directory.

```sh
schemes="${XDG_CONFIG_HOME:-$HOME/.config}/xfce4/terminal/colorschemes"
mkdir -p "$schemes"
cp "../themes/Kaninchenhaus Dark.theme" "../themes/Kaninchenhaus Light.theme" "$schemes/"
```

Open **Preferences → Colors → Presets** in Xfce Terminal and choose
`KaninchenhausDark` or `KaninchenhausLight`.

After editing `db.json`, regenerate the presets with

```sh
python3 palette.py --palette KaninchenhausDark xfce4-colors > "../themes/Kaninchenhaus Dark.theme"
python3 palette.py --palette KaninchenhausLight xfce4-colors > "../themes/Kaninchenhaus Light.theme"
```
