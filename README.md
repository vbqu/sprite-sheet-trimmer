# Sprite Sheet Trimmer · SpriteTrim

Remove transparent margins from an entire animation without making the character jump from frame to frame.

**[Download ZIP](https://github.com/vbqu/sprite-sheet-trimmer/archive/refs/heads/main.zip)** · by [vbqu](https://github.com/vbqu)

![Shared crop and playback preview in SpriteTrim](preview.png)

## Try it

Extract the ZIP and open **index.html** in a recent Chromium browser. Keep **fflate.js** beside it. The example uses eight original frames. Choose a transparent PNG, enter the column and row counts, then check the animation before exporting.

- **Padding** retains up to 16 original pixels around the visible area, clipped to each tile.
- **Ignore alpha** excludes faint pixels from the bounds calculation only. Pixels inside the crop keep their colors and transparency.
- **Preview FPS** affects playback and metadata. The exported PNG is a static sprite sheet.

## Why one crop?

An individual tight crop can shift the origin of every frame. SpriteTrim combines the visible bounds of all frames in tile coordinates, then applies the same rectangle to every tile. Empty frames keep their place. An entirely empty sheet is rejected.

Download the sheet alone or a ZIP with **sheet.png** and **frames.json**. Frames run left to right, then top to bottom. To keep the old anchor, subtract `offsetX` and `offsetY` from its original pixel coordinates. The JSON also includes output frame dimensions, grid size, count, input frame dimensions and playback FPS.

The source must be a uniform grid without gutters. Up to 64 rows and columns, 32 MiB, 16 megapixels and 8192 pixels per side. The pixel scan runs locally. Large sheets may pause the tab.

For GIF export, open the resulting sheet in [SheetLoop](https://github.com/vbqu/sprite-sheet-to-gif).


## Optional Windows setup

Run **Install.cmd** after extracting. This copies the app into `%LOCALAPPDATA%\Programs\SpriteTrim` and adds **SpriteTrim.cmd** to the Start menu. Remove that folder and the launcher under `%APPDATA%\Microsoft\Windows\Start Menu\Programs` to uninstall. The installer has not been tested on Windows.

## Development

Edit **index.html** directly. No build step, network requests or accounts. ZIP export uses [fflate 0.8.2](https://github.com/101arrowz/fflate) ([license](LICENSE-fflate)). Project code is [MIT](LICENSE).

Run the offline Chromium checks with Python 3.10+.

```sh
python -m pip install playwright pillow
python -m playwright install chromium
python test.py
```

Set `SCREENSHOT=1` to regenerate the README preview or `CHROMIUM` to select an installed executable.
