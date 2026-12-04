# Release and package publishing

SFAA publishes three coordinated artifacts from a validated version tag:

- **PyPI** hosts the Python wheel and source distribution used by `pip install sfaa`.
- **GitHub Container Registry (GHCR)** hosts the OCI image used with Docker or another OCI-compatible runtime.
- **GitHub Releases** hosts release notes and the exact wheel/source archives built by the release workflow.

GitHub Packages does not provide a Python package index. Do not configure pip to use GHCR; the OCI image is a separate container distribution.

## Trusted Publishing configuration

The PyPI project already exists. Publishing uses PyPI Trusted Publishing with GitHub OIDC; do not create or store a long-lived API token.

Verify the publisher configuration in [PyPI Trusted Publisher settings](https://pypi.org/manage/account/publishing/):

1. Owner: `SneppX`.
2. Repository: `SFAA`.
3. Workflow filename: `publish.yml`.
4. GitHub environment: `pypi`.
5. PyPI project: `sfaa`.

The workflow's PyPI job receives only `id-token: write`; no PyPI API token is stored in GitHub Secrets.

## Version and release process

The current release target is **0.3.1**. Keep these values aligned:

- `project.version` in `pyproject.toml`;
- the source fallback in `sfaa/__init__.py`;
- the Git tag `v0.3.1`.

Before creating a tag:

1. Update the version and changelog on a validation branch.
2. Run the complete Quality workflow for that exact commit.
3. Promote the validated commit to `main` and verify main CI is green.
4. Create the matching version tag on that validated main commit.

The `Publish SFAA distributions` workflow verifies that the tag matches the package version and that the tagged commit is reachable from `main`. It runs tests, catalog validation, package builds, Twine metadata checks, offline wheel verification, PyPI ownership/version preflight, and a Docker image build before publishing.

After successful build validation, it publishes the wheel and source distribution to PyPI using OIDC and publishes the matching versioned and `latest` OCI image tags to GHCR. Only after both publishing jobs succeed does it create a GitHub Release and attach the exact validated wheel and source archive.

A manual run on `main` validates and publishes the current package version to PyPI/GHCR; it does not create a GitHub Release. Do not rerun a successful publication for the same version; PyPI release files are immutable. Increment the project version and update the changelog before the next release.

## GHCR visibility

The canonical package is [SneppX/SFAA on GitHub Packages](https://github.com/orgs/SneppX/packages/container/sfaa). GitHub may create a new container package as private. To make anonymous pulls possible, open the package page, choose **Package settings**, and change visibility to **Public**.

The canonical image is:

```bash
docker pull ghcr.io/sneppx/sfaa:0.3.1
docker pull ghcr.io/sneppx/sfaa:latest
docker run --rm ghcr.io/sneppx/sfaa:0.3.1 --version
```

## Python installation

```bash
python -m pip install --upgrade sfaa
sfaa --version
```

## Release integrity

- Actions are pinned to immutable commit SHAs.
- Build and publish jobs are separated.
- PyPI uses OIDC Trusted Publishing.
- The GHCR job receives only repository read and package write permissions.
- The GitHub Release job receives only contents write permission.
- Release assets are the same archives built and verified before publication.
- The published container runs as an unprivileged user.
- No package is published from pull-request or validation branches.
