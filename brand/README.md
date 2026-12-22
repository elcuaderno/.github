# The El Cuaderno brand

The logo is Daftar's app icon: a panda that writes in a notebook, on an indigo tile. `icon.png` is the original art from [daftar-mac](https://github.com/elcuaderno/daftar-mac) (`art/icon.png`), and `monochrome.png` is its one-colour form. Every other file here is made from them.

| File | Where it is used |
| --- | --- |
| `icon.png` | The original icon, 1254 × 1254, with a white margin around the tile |
| `monochrome.png` | The one-colour icon, for themed launcher icons |
| `avatar.png` | The organization's avatar on GitHub: the tile without its margin, 500 × 500 |
| `social-preview.svg`, `social-preview.png` | The social preview image of each repository (1280 × 640) |

```bash
sips -c 940 940 icon.png --out /tmp/crop.png && sips -z 500 500 /tmp/crop.png --out avatar.png
rsvg-convert -w 1280 -h 640 social-preview.svg -o social-preview.png
```

The panda in `social-preview.svg` is `icon.png` at 540 pixels, embedded as base64 and clipped to the tile. The word "Daftar" is Literata (weight 700) drawn as paths, so no font is needed to render it.
