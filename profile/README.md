<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elcuaderno/.github/main/brand/banner/dark.png">
    <img src="https://raw.githubusercontent.com/elcuaderno/.github/main/brand/banner/light.png" width="830" alt="El Cuaderno, the home of Daftar, beside a panda that writes in a notebook">
  </picture>
</p>

# El Cuaderno

_El cuaderno_ is Spanish for "the notebook", as _daftar_ is in Persian. This organisation is the home of **Daftar**.

Daftar is a family of native apps for a Markdown vault that is kept in a Git repository. The vault is plain Markdown in Obsidian's syntax: wikilinks, embeds, callouts, highlights, the Tasks plugin's emoji, Bases and canvases. Each app reads and writes the same files with the same rules, syncs them with Git, and needs no server and no account. Persian and other right-to-left text reads right to left in every app.

The website, [elcuaderno.github.io](https://elcuaderno.github.io), has the downloads and a guide to start.

## Repositories

| Repository | What it is |
| --- | --- |
| [daftar-linux](https://github.com/elcuaderno/daftar-linux) | Daftar for Linux, in Rust with GTK 4 and libadwaita, and `daftar-cli`, the command line and MCP server that also runs on macOS and Windows. The shared specs are in its `docs/specs/`. |
| [daftar-mac](https://github.com/elcuaderno/daftar-mac) | Daftar for macOS, in Swift with SwiftUI and AppKit: a reader with a reading cursor, an editor that styles as you type, quick capture from the menu bar and an optional Neovim mode. |
| [daftar-android](https://github.com/elcuaderno/daftar-android) | Daftar for Android, in Kotlin with Jetpack Compose: offline reading, an editor, tasks with a board, home screen widgets and quick capture. |
| [homebrew-tap](https://github.com/elcuaderno/homebrew-tap) | `brew tap elcuaderno/tap`: the Daftar cask for macOS and the `daftar-cli` formula. |
| [elcuaderno.github.io](https://github.com/elcuaderno/elcuaderno.github.io) | The website, with install steps for every platform. |
| [bocetos](https://github.com/elcuaderno/bocetos) | Design proposals for the apps, each as [a page](https://elcuaderno.github.io/bocetos/) and a PDF. |
| [muestra](https://github.com/elcuaderno/muestra) | A sample vault of invented notes, to try the apps with. |
| [.github](https://github.com/elcuaderno/.github) | This profile, the community files, the brand and the shared workflows. |

## How they fit together

- **One vault:** Markdown files in a Git repository that you own.
- **Four programs that read and write it:** daftar-linux, daftar-mac and daftar-android are the apps, and `daftar-cli` is for a terminal, CI and agents. A change that one of them pushes reaches the others with Git.
- **One set of rules:** the specs in `docs/specs/` of daftar-linux, which all of them keep.

The three apps share no code, but they share rules. A rule that more than one app keeps is written once as a spec in [daftar-linux/docs/specs](https://github.com/elcuaderno/daftar-linux/tree/main/docs/specs), and each app has tests by the spec's names. `daftar-cli` formats, lints and audits a vault, answers queries, and serves the vault to AI agents over MCP, on stdio or over HTTP (`ghcr.io/elcuaderno/daftar-cli`).

## Install

- **macOS:** `brew install --cask elcuaderno/tap/daftar`
- **Linux:** `yay -S daftar-bin` on Arch, or the archive from a [release](https://github.com/elcuaderno/daftar-linux/releases)
- **Android:** the APK from a [release](https://github.com/elcuaderno/daftar-android/releases), or through [Obtainium](https://github.com/ImranR98/Obtainium); a listing on Google Play is in preparation
- **The command line:** `brew install elcuaderno/tap/daftar-cli`, or `yay -S daftar-cli-bin`

## Contributing

Read [CONTRIBUTING.md](https://github.com/elcuaderno/.github/blob/main/CONTRIBUTING.md) and the [code of conduct](https://github.com/elcuaderno/.github/blob/main/CODE_OF_CONDUCT.md). Report a security problem as [SECURITY.md](https://github.com/elcuaderno/.github/blob/main/SECURITY.md) says, never in a public issue.
