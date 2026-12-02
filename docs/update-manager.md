# SFAA Update Manager

`sfaa update` checks the published SFAA package release and upgrades the active Python interpreter's managed SFAA installation when a newer compatible version exists.

When current, it prints:

```text
Checking for SFAA updates...
Your SFAA is already up to date.
```

## Commands

- `sfaa update`: check and install a newer stable release.
- `sfaa update --check`: check without installing.
- `sfaa update --channel stable`: use stable releases (default).
- `sfaa update --channel beta`: include pre-release versions.
- `sfaa update --version X.Y.Z`: request a specific published version.

## Safety contract

- Query the canonical PyPI JSON endpoint over HTTPS with a bounded timeout.
- Accept only strict three-part numeric versions with optional alpha, beta, or release-candidate suffixes.
- Never downgrade automatically.
- Never run a downloaded installer script or a command supplied by release metadata.
- Invoke pip only as the current interpreter's module with fixed arguments.
- Refuse automatic updates for editable development installs.
- Do not bypass externally-managed-environment protections.
- Verify the installed distribution version after the installer exits.
- Never modify catalog files or user project directories.

The initial implementation supports pip-managed installations. uv-specific installation management, OS package managers, offline update bundles, signed release manifests, and rollback orchestration remain future work. Unsupported installation methods receive an explicit message rather than a guessed update command.

The package name must be confirmed on PyPI before publication. Stable release metadata, wheel hashes, source archive hashes, provenance, and changelog version must agree. Publishing a package or release requires maintainer authorization.
