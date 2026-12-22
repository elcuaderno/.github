# CLAUDE.md

This is the community health repository of the `elcuaderno` organisation, the home of Daftar; GitHub applies its files to every repository that has none of its own.

- `profile/README.md` lists every repository of the organisation, one line each. When a repository is added, renamed, or removed, update the table and the "How they fit together" list, and the cards on `elcuaderno.github.io`.
- `brand/` holds the icon (from daftar-mac's `art/icon.png`), the avatar and the social preview; `brand/README.md` has the commands that make them.
- Security reports go through GitHub private vulnerability reporting only. Never add an email address or another contact anywhere.
- `CODE_OF_CONDUCT.md` links to the Contributor Covenant 2.1; do not paste its full text.
- The workflows in `.github/workflows/` other than `ci.yaml` are `workflow_call` only, and other repositories call them by path at `@main`: renaming one or an input breaks them.
- Markdown prose is one paragraph per line (MD013 is off in `.markdownlint-cli2.yaml`).
- Run `just ci` before a commit; CI runs the same three linters. Dependabot does not move the actionlint and zizmor versions and checksums in `actionlint.yaml`: move them by hand.
- The repository is public: no key, token, email address, or note from a real vault.
