# Release and package publishing

SFAA publishes three coordinated artifacts from a validated release branch:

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
- the release branch `release/0.3.1`;
- the resulting Git tag `v0.3.1`.

The release process is deliberately gated:

1. Update the version and changelog on a validation branch.
2. Run the complete Quality workflow for that exact commit, including Windows CLI and installed-wheel tests.
3. Promote the validated commit to `main` and verify main CI and website deployment are green.
4. Create `release/0.3.1` from the validated `main` commit. The branch name must match the package version.
5. The publish workflow revalidates the release branch as an ancestor of `main`, verifies the version, runs the full test/build pipeline, and checks PyPI ownership/version availability.
6. After validated PyPI and GHCR publication, the workflow creates tag `v0.3.1` at that exact commit and creates the GitHub Release with the same wheel and source archives used for publication.

Do not publish from feature or validation branches. The release branch is a one-purpose release trigger and must point to an already validated `main` commit. The workflow uses PyPI OIDC Trusted Publishing and a narrowly scoped GitHub token.

A manual run on `main` remains available for validation and package publication; it does not create a GitHub Release. Do not rerun a successful publication for the same version; PyPI release files are immutable. Increment the project version and update the changelog before the next release.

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
- No package is published from pull-request or feature branches.
