# The El Cuaderno brand

The logo is Daftar's app icon: a panda that writes in a notebook, in front of an indigo wall. `icon.png` is the art from [daftar-mac](https://github.com/elcuaderno/daftar-mac) (`art/icon.png`), a generated picture since Daftar 0.42.0 for macOS and 0.84.0 for Android, and `monochrome.png` is its one-colour form. `icon-small.svg` is the same scene drawn flat, because the original turns into a grey spot below 64 pixels.

| File | Where it is used |
| --- | --- |
| `icon.png` | The icon, 1024 × 1024, to its edges: each place rounds the corners itself |
| `icon-small.svg` | The flat icon for small sizes: the browser tab and the header of the website |
| `monochrome.png` | The one-colour icon, for themed launcher icons |
| `avatar.png` | The organization's avatar on GitHub: the icon at 500 × 500 |
| `banner/light.png`, `banner/dark.png` | The banner of the organization's profile, 1660 × 480 |
| `social/<repository>.png` | The social preview of each repository, 1280 × 640, with a bookmark in its own colour |
| `social/play-feature.png` | The feature graphic of Daftar on Google Play, 1024 × 500 |

```bash
sips -z 500 500 icon.png --out avatar.png
just brand # the banner, the social previews and the feature graphic; it needs uv and rsvg-convert
```

A new repository gets a line in `make-social.py`. GitHub has no API for the social preview, so a person uploads it in the settings of the repository. `social/website.png` is also `site/assets/social-preview.png` on the website, and `social/org.png` is for this repository.

The titles are in Literata (weight 600), and the banner's other words, the Persian one too, are in Vazirmatn. The scripts draw them as paths. Both typefaces are in `fonts/` under the SIL Open Font License, each with its licence beside it.
