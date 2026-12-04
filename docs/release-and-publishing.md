# Release and package publishing

SFAA publishes two complementary distributions:

- **PyPI** hosts the Python wheel and source distribution used by \`pip install sfaa\`.
- **GitHub Container Registry (GHCR)** hosts the OCI image used with Docker or another OCI-compatible runtime.

GitHub Packages does not provide a Python package index. Do not configure pip to use GHCR; the OCI image is a separate container distribution.

## Before the first PyPI publication

Configure PyPI Trusted Publishing; do not create or store a long-lived API token.

1. Open [PyPI Trusted Publisher settings](https://pypi.org/manage/account/publishing/).
2. Add a pending publisher for project name \`sfaa\`.
3. Set owner to \`ammar49-cyber\`.
4. Set repository to \`Skills-for-all-AI\`.
5. Set workflow filename to \`publish.yml\`.
6. Set GitHub environment to \`pypi\`.
7. Save the pending publisher.

The workflow uses GitHub OIDC and the \`pypa/gh-action-pypi-publish\` action. Its PyPI job receives only \`id-token: write\`; no PyPI token is stored in GitHub Secrets.

## Publish

The \`Publish SFAA distributions\` workflow can be started from a version tag (\`v0.2.0\`, for example) or manually from the Actions tab on \`main\`.

The workflow:
- verifies that a tag matches \`project.version\`;
- requires tag commits to be reachable from \`main\`;
- runs tests, catalog validation, package builds, Twine metadata checks, and offline wheel verification;
- checks PyPI project ownership and version availability;
- publishes the wheel and source distribution to PyPI only after validation;
- builds and publishes the matching OCI image to GHCR.

A manual run on \`main\` publishes the version declared in \`pyproject.toml\`. Do not rerun a successful publication for the same version; PyPI release files are immutable. Increment \`project.version\` and update the package changelog before the next release.

## GHCR visibility

The first successful GHCR push creates the package at:

\`https://github.com/ammar49-cyber/Skills-for-all-AI/pkgs/container/skills-for-all-ai\`

GitHub may create a new container package as private. To make anonymous pulls possible, open the package page, choose **Package settings**, and change visibility to **Public**. Public GHCR images can then be pulled without authentication.

## Install

Python:

\`\`\`bash
python -m pip install sfaa
\`\`\`

Container:

\`\`\`bash
docker pull ghcr.io/ammar49-cyber/skills-for-all-ai:latest
docker run --rm ghcr.io/ammar49-cyber/skills-for-all-ai:latest --version
\`\`\`

## Release integrity

- Actions are pinned to immutable commit SHAs.
- Build and publish jobs are separated.
- PyPI uses OIDC Trusted Publishing.
- The GHCR job receives only repository read and package write permissions.
- The published container runs as an unprivileged user.
- No package is published from pull-request or validation branches.
