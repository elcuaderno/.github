# Lists the recipes.
default:
    @just --list

# Runs every check that CI runs.
ci: markdownlint actionlint

# Lints every Markdown file.
markdownlint:
    pnpm dlx markdownlint-cli2@0.24.2

# Lints the GitHub Actions workflows.
actionlint:
    {{ if `command -v actionlint || true` == "" { "go run github.com/rhysd/actionlint/cmd/actionlint@v1.7.12" } else { "actionlint" } }}
