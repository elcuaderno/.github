# Lists the recipes.
default:
    @just --list

# Runs every check that CI runs.
ci: markdownlint actionlint zizmor

# Lints every Markdown file.
markdownlint:
    pnpm dlx markdownlint-cli2@0.24.2

# Lints the GitHub Actions workflows.
actionlint:
    {{ if `command -v actionlint || true` == "" { "go run github.com/rhysd/actionlint/cmd/actionlint@v1.7.12" } else { "actionlint" } }}

# Looks for security problems in the workflows; skipped when zizmor is not installed.
zizmor:
    #!/usr/bin/env sh
    if command -v zizmor >/dev/null 2>&1; then
        zizmor --offline --min-severity medium .github/workflows actions
    else
        echo "zizmor is not installed: skipping (brew install zizmor)"
    fi

# Makes the banner and the social previews again, after a change of their scripts; needs uv and rsvg-convert.
brand:
    uv run --no-project --with fonttools,brotli,uharfbuzz,pillow brand/make-banner.py
    uv run --no-project --with fonttools,brotli,uharfbuzz,pillow brand/make-social.py
