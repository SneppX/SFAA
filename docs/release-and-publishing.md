# Release and package publishing

SFAA can distribute three coordinated artifacts after an explicitly approved release:

- **PyPI** hosts the Python wheel and source distribution used by `pip install sfaa`.
- **GitHub Container Registry (GHCR)** hosts the OCI image used with Docker or another OCI-compatible runtime.
- **GitHub Releases** hosts release notes and the exact wheel/source archives built by the release workflow.

GitHub Packages does not provide a Python package index. Do not configure pip to use GHCR; the OCI image is a separate container distribution.

## Publishing authorization

**A push, tag, branch, or successful CI run is not authorization to publish.** Release publication must be deliberately initiated by the repository maintainer after they approve the exact version and artifacts.

The development policy is main-only: no release branches, validation branches, feature branches, or pull requests are part of the normal workflow. Validate the exact commit on `main` before any release action. A release version is selected by the maintainer; do not infer or increment it automatically.

The publishing workflow must be manually gated and must not publish merely because a tag or `release/*` branch was pushed. Before enabling a release workflow, verify that its manual input requires an explicit publication confirmation and the exact approved version. If that gate is absent, do not run the workflow.

## Trusted Publishing configuration

The PyPI project uses GitHub Actions OIDC Trusted Publishing; do not create or store a long-lived API token.

Verify the publisher configuration in [PyPI Trusted Publisher settings](https://pypi.org/manage/account/publishing/):

1. Owner: `SneppX`.
2. Repository: `SFAA`.
3. Workflow filename: `publish.yml`.
4. GitHub environment: `pypi`.
5. PyPI project: `sfaa`.

The PyPI job should receive only `id-token: write`; no PyPI API token belongs in GitHub Secrets.

## Required release procedure

1. The maintainer explicitly chooses and approves the version and intended destinations.
2. Update package metadata, source fallback version, changelog, docs, and release notes consistently on `main`.
3. Run every applicable quality, security, packaging, and website workflow against the exact candidate commit.
4. Verify wheel and sdist contents, package metadata, checksums, provenance attestations, and the OCI image before publication.
5. Confirm that the version is not already published and that the PyPI project identity belongs to SFAA.
6. Only then may the maintainer manually invoke the gated publishing workflow with the exact approved version and explicit confirmation.
7. Verify the published PyPI files, GHCR digest/tags, GitHub Release assets, and installation/update smoke tests.
8. Record the immutable commit SHA and artifact digests in the release record.

Do not rerun an immutable publication for a version that already exists. If any preflight, provenance, test, or identity check fails, stop and investigate rather than bypassing the check.

## GHCR visibility

The canonical package is [SneppX/SFAA on GitHub Packages](https://github.com/orgs/SneppX/packages/container/sfaa). GitHub may create a new container package as private. Confirm intended visibility with the maintainer before changing package visibility.

## Python installation

```bash
python -m pip install --upgrade sfaa
sfaa --version
```

## Release integrity requirements

- Pin GitHub Actions to immutable commit SHAs.
- Separate build, verification, and publishing jobs.
- Use PyPI OIDC Trusted Publishing.
- Grant each job only the permissions it needs.
- Publish the exact archives built and verified before publication.
- Record checksums and provenance attestations.
- Run the container as an unprivileged user.
- Never publish automatically from a branch or tag push.
