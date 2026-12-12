# Ukiyo ASCII

Ukiyo ASCII is a dark theme for [T3 Code](https://t3.codes). A vermilion torii and a moonlit Mount Fuji frame the conversation. The center stays dark so you can read the chat.

![New thread with an ASCII torii, Mount Fuji and the T3 wordmark](previews/new-thread.png)

## What's new in v3

- An animated SVG layer adds drifting petals, moonlight and ripples to the 3200 × 2000 ASCII landscape.
- The ASCII wordmark sits above the welcome text and hides in short windows.
- Menus are opaque. The composer picks up a pink and blue glow when focused.
- The model picker groups effort levels into balanced rows on larger screens. Smaller windows use T3's standard layout to leave room for the model list.

![Model picker](previews/model-picker.png)

![High effort selected](previews/effort-levels.png)

## Install or update

1. Download [ukiyo-ascii.json](https://raw.githubusercontent.com/jvz-devx/t3-ukiyo-ascii-theme/main/ukiyo-ascii.json) and [ukiyo-ascii.webp](https://raw.githubusercontent.com/jvz-devx/t3-ukiyo-ascii-theme/main/ukiyo-ascii.webp).
2. Put both files in `~/.t3/userdata/themes/`. If you already have Ukiyo ASCII, replace both files. Back up any local edits first.
3. In T3 Code, open **Settings → Appearance** and select **Ukiyo ASCII**. Use dark mode for the animated landscape.

## Requirements and notes

- A recent T3 Code Nightly (November 2026 or later). The model picker uses CSS anchor positioning, which needs a current Chromium/Electron.
- Install the [Monocraft](https://github.com/IdreesInc/Monocraft) font for the pixel headings. Without it, they fall back to your system monospace font.
- The effects are dark mode only. Light mode gets the palette without the extras.
- Enable Reduce Motion in macOS to keep the landscape and effort indicators still.
- The model picker uses some internal T3 selectors. A T3 update may change its layout.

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
