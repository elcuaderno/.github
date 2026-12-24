# CLAUDE.md

This is the community health repository of the `elcuaderno` organisation, the home of Daftar; GitHub applies its files to every repository that has none of its own.

- `profile/README.md` lists every repository of the organisation, one line each. When a repository is added, renamed, or removed, update the table and the "How they fit together" list, and the cards on `elcuaderno.github.io`.
- `brand/` holds the icon (from daftar-mac's `art/icon.png`), the flat icon for small sizes, the avatar, the banner and a social preview for each repository; `brand/README.md` says how they are made, and `just brand` makes the last two.
- Security reports go through GitHub private vulnerability reporting only. Never add an email address or another contact anywhere.
- `CODE_OF_CONDUCT.md` links to the Contributor Covenant 2.1; do not paste its full text.
- The workflows in `.github/workflows/` other than `ci.yaml` are `workflow_call` only, and other repositories call them by path at `@main`: renaming one or an input breaks them.
- `actions/setup-daftar-cli` is used by path at `@main` too, by the vaults that check their notes in CI. It needs the archive names and the `SHA256SUMS` file of a `daftar-linux` release: change them together.
- Markdown prose is one paragraph per line (MD013 is off in `.markdownlint-cli2.yaml`).
- Run `just ci` before a commit; CI runs the same three linters. Dependabot does not move the actionlint and zizmor versions and checksums in `actionlint.yaml`: move them by hand.
- The repository is public: no key, token, email address, or note from a real vault.
