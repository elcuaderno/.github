# Security policy

Daftar reads and writes a person's notes, runs Git with their SSH keys, and `daftar-cli` can serve a vault over HTTP, so we take security reports seriously.

## Report a vulnerability

Report a vulnerability privately through GitHub: open the repository that has the problem, go to its **Security** tab, and press **Report a vulnerability**. GitHub's [private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability) keeps the report between you and the maintainers until a fix is out.

Do not open a public issue, a pull request, or a discussion for a security problem.

## What to include

- The repository, the version or the commit, and the platform.
- What an attacker can do, and what they need first (access to the device, to the vault's repository, to the network).
- The steps to reproduce it, with a throwaway vault and a throwaway key.

Never send a real SSH key, a token, or notes from a real vault.

## What happens next

We confirm the report, agree on the problem with you, fix it, and publish a GitHub security advisory that credits you, unless you ask us not to.

## Supported versions

Only the latest release of each app gets security fixes.
