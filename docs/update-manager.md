# SFAA Update Manager

`sfaa update` checks the official `sfaa` distribution metadata on PyPI and
compares the newest compatible version with the installed version.

When current, it prints:

```text
Checking for SFAA updates...
Your SFAA is already up to date.
```

## Commands

- `sfaa update`: check and install a newer stable release.
- `sfaa update --check` or `--no-install`: check without installing.
- `sfaa update --channel stable`: use stable releases (default).
- `sfaa update --channel beta`: include prereleases.
- `sfaa update --version X.Y.Z`: request a specific published version.

## Supported installation contexts

- pip-managed virtual environments.
- uv-managed virtual environments when the `uv` executable is available.
- pip-managed user-site installations.

System-wide installations, externally managed Python environments, editable
development installs, unknown installers, and unsupported contexts are refused
rather than modified. Use the package manager or environment manager that owns
those installations.

## Security contract

- Query the canonical PyPI JSON endpoint over HTTPS with a bounded timeout and
  response-size limit.
- Verify the expected distribution name and official repository URL.
- Ignore yanked releases and reject malformed or path-like versions.
- Never downgrade automatically.
- Never run downloaded installer scripts or shell commands supplied by metadata.
- Invoke pip or uv using fixed argument arrays without shell interpolation.
- Refuse unsupported environments instead of guessing the package manager.
- Verify the installed distribution version after installation.
- Never modify catalog files or user project directories.

The package manager validates downloaded artifacts using repository-provided
hashes. This is not a substitute for signed publisher identity or release
provenance verification; those remain release-engineering requirements.

The package namespace must be confirmed before publication. Release metadata,
wheel and source hashes, provenance, and changelog versions must agree.
Publishing a package or release requires maintainer authorization.
