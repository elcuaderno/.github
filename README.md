# elcuaderno/.github

_El cuaderno_ is Spanish for "the notebook", the Spanish word for the Persian _daftar_.

This is the community health repository of the [elcuaderno](https://github.com/elcuaderno) organisation, the home of Daftar. GitHub uses its files for every repository in the organisation that has no file of its own.

## What is here

- [`profile/README.md`](profile/README.md) is the organisation's front page: what Daftar is, and every repository in it.
- [`brand/`](brand/) has the logo, the avatar and the social preview image.
- [`SECURITY.md`](SECURITY.md) says how to report a vulnerability: through GitHub's private vulnerability reporting, never in a public issue.
- [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) apply to every repository.
- [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) has the bug and feature issue forms, and [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) is the pull request template.
- [`.github/workflows/`](.github/workflows/) has reusable workflows that other repositories call.
- [`actions/`](actions/) has the actions that other repositories use as a step.

## Reusable workflows

Call them from a job in another repository's workflow:

```yaml
jobs:
  markdownlint:
    uses: elcuaderno/.github/.github/workflows/markdownlint.yaml@main
  actionlint:
    uses: elcuaderno/.github/.github/workflows/actionlint.yaml@main
```

`markdownlint.yaml` runs [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) on `**/*.md`; the `globs` input changes the files, and a `.markdownlint-cli2.yaml` in the calling repository changes the rules. `actionlint.yaml` runs [actionlint](https://github.com/rhysd/actionlint) and [zizmor](https://github.com/zizmorcore/zizmor), which looks for security problems, on the workflows. The `version` input picks the actionlint release and goes with `sha256`, the checksum of its `linux_amd64` archive.

## Actions

`setup-daftar-cli` puts a released `daftar-cli` on the `PATH` of a Linux or macOS job, for a vault that formats, lints and audits its notes in CI:

```yaml
steps:
  - uses: elcuaderno/.github/actions/setup-daftar-cli@main
  - run: daftar-cli check
```

It installs the newest release, or the one the `version` input names, and stops when the archive does not match the `SHA256SUMS` of that release. That finds a damaged download, not a release that was replaced together with its checksums.

## Checks

```bash
just ci
```

It runs markdownlint-cli2 through `pnpm dlx`, actionlint (the installed one, else through `go run`) and zizmor (skipped when it is not installed), the same checks as the CI workflow.

## License

[MIT](LICENSE)
