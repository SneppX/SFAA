# SFAA update manager

`sfaa update` checks the official `sfaa` distribution metadata on PyPI and
compares the newest compatible SFAA version with the installed version.

## Expected behavior

When no newer release exists, it prints:

```text
Checking for SFAA updates...
Your SFAA is already up to date.
```

When a newer release exists, the command reports both versions, detects the
installation method, invokes the corresponding package manager without a shell,
and verifies the installed version after the operation.

## Commands

- `sfaa update` — stable channel; install an update when possible.
- `sfaa update --check` or `--no-install` — check only.
- `sfaa update --channel beta` — include prereleases.
- `sfaa update --version X.Y.Z` — request an exact published release.

## Supported installation contexts

- pip-managed virtual environments.
- uv-managed virtual environments when the `uv` executable is available.
- pip-managed user-site installations.

System-wide installations, externally managed Python environments, editable
development installs, unknown installers, and unsupported contexts are refused
rather than modified. Use the package manager or environment manager that owns
those installations.

## Security properties

- HTTPS release metadata with a bounded response size and timeout.
- Verifies the PyPI project name and official repository URL before trusting
  release metadata.
- Ignores yanked releases.
- Uses a strict release-version grammar and rejects path-like version strings.
- Uses argument arrays with no shell interpolation.
- Does not elevate privileges, execute downloaded scripts, or downgrade.
- Verifies the installed version after installation.

The package manager remains responsible for validating downloaded package
artifacts against repository-provided hashes. Release provenance and stronger
publisher identity verification are separate release-engineering requirements;
the updater does not claim cryptographic publisher authentication by itself.
