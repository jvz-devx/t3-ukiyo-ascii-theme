# Ukiyo ASCII

A dark theme for [T3 Code](https://t3.codes): an ASCII-art Japanese night landscape with drifting sakura petals, frosted glass panels, and a vermilion, ice-cyan and wisteria palette.

![New thread](previews/new-thread.png)

## What it changes

- **Background:** an ASCII-art landscape with torii, drifting ASCII sakura petals and sparks, and a hanko seal in the corner.
- **Glass panels:** frosted sidebar, header, composer and popups. The composer breathes a soft lantern glow while you type.
- **Type:** SF Pro for prose and Monocraft for headings, code and the header.
- **Empty thread:** a big dithered "T3" wordmark above the composer.
- **Buttons and switches:** a glossy send button, glowing switches and toggles, and a soft glow along the bottom edge of active items.
- **Model picker:** search first, provider icons, then the model list, with glass keys for effort.
- **Effort keys:** the selected key slides between levels and shows an LED dot panel. The color goes from ice-cyan at the lowest level to sakura at the highest, and the dots twinkle faster and more densely as effort goes up.

![Model picker](previews/model-picker.png)

![Effort levels](previews/effort-levels.png)

## Install

1. Download [`ukiyo-ascii.json`](ukiyo-ascii.json).
2. In T3 Code, open Settings → Appearance, press Add, and drop the file in.
3. For the landscape background, also download [`ukiyo-ascii.webp`](ukiyo-ascii.webp) and put it next to the theme file in your T3 themes folder, named after the theme's id: `~/.t3/userdata/themes/ukiyo-ascii.webp`. The theme works without it, just without the landscape.

You can also ask an agent in a T3 Code thread to install it from this repo with the `t3_theme_set` tool, using `ukiyo-ascii` as the theme id.

## Requirements and notes

- A recent T3 Code Nightly (November 2026 or later). The model picker uses CSS anchor positioning, which needs a current Chromium/Electron.
- Install the [Monocraft](https://github.com/IdreesInc/Monocraft) font for the pixel headings. Without it, they fall back to your system monospace font.
- The effects are dark mode only. Light mode gets the palette without the extras.
- macOS Reduce Motion turns the animations off.
- Some rules, mainly the model picker, target T3's internal class names. If a T3 update changes them, those parts fall back to T3's normal look. Nothing breaks.

## Changing the art

The effort-key art is generated:

- `art/aurora.py` draws the dithered aurora strip (cyan, wisteria and sakura rows).
- `art/sparkle.py` draws the sparkle tiles for the twinkle.

```sh
mkdir -p out
uv run --with numpy --with pillow python3 art/aurora.py out/aurora
uv run --with numpy --with pillow python3 art/sparkle.py out
```

Each writes a `.datauri` file. Paste its contents into the matching `url(...)` in the theme's CSS (`--uk-aurora`, `--uk-spark-a/b/c`).

## Credits

The model picker layout, the effort keys and the LED dot shader are adapted from [Nyx](https://github.com/Deepusleepy/t3-nyx-theme) by Deepusleepy (MIT). The dither method in `art/aurora.py` is based on Nyx's `art.py`.

## License

[MIT](LICENSE)
