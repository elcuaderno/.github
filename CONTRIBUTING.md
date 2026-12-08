# Contributing to Daftar

Thank you for helping. These rules apply to every repository in the organisation; a repository's own `README.md` and `CLAUDE.md` add the rules for its language and its build.

## Before you start

- Open an issue before a large change, so we can agree on the shape first.
- Security problems go through private vulnerability reporting, as [SECURITY.md](SECURITY.md) says, never through a public issue.
- Read the [code of conduct](CODE_OF_CONDUCT.md).

## The vault comes first

Every app reads and writes the same Markdown files, and a person's notes must never be damaged.

- A write changes only the lines it means to change, and keeps every other byte as it was.
- A write refuses when the file changed on disk since it was read.
- The vault stays plain Markdown that Obsidian can still read.
- A rule that more than one app keeps is a spec in [daftar-linux/docs/specs](https://github.com/elcuaderno/daftar-linux/tree/main/docs/specs). A change to such a rule starts in the spec, then goes to each app with its tests.

## Keep secrets out

Every repository here is public. Never commit a key, a token, an email address, or notes from a real vault. Tests make their own throwaway vaults in temporary folders.

## Make the change

1. Fork the repository and make a branch.
2. Keep the change small and about one thing.
3. Add or change tests for what you change.
4. Run the repository's checks (`just lint` and `just test`, or `just ci`), the same as its CI workflow.
5. Update the `README.md` and the `CLAUDE.md` when the change makes them stale.

## Commits and pull requests

- Commit subjects follow [Conventional Commits](https://www.conventionalcommits.org/): `feat:`, `fix:`, `docs:`, `chore:`, and so on.
- In Markdown, write one paragraph per line; do not wrap lines by hand.
- Fill in the pull request template, and link the issue it closes.

## License

The apps are released under the GPL-3.0, and this repository under the MIT License. By contributing, you agree that your work is released under the license of the repository you contribute to.
