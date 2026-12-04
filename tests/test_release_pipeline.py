from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_release_workflow_uses_oidc_and_least_privilege() -> None:
    workflow = (ROOT / ".github" / "workflows" / "publish.yml").read_text(encoding="utf-8")
    assert "pypa/gh-action-pypi-publish@7245906fb61fa33a13554f9d5fb856fe61758086" in workflow
    assert "id-token: write" in workflow
    assert "packages: write" in workflow
    assert "PYPI_API_TOKEN" not in workflow
    assert "\\${{" not in workflow
    assert "\\${" not in workflow
    assert "startsWith(github.ref, 'refs/tags/v')" in workflow
    assert "git merge-base --is-ancestor" in workflow
    assert "docker build --pull --tag sfaa-release-check ." in workflow


def test_container_image_uses_unprivileged_cli_runtime() -> None:
    dockerfile = (ROOT / "Dockerfile").read_text(encoding="utf-8")
    assert "FROM python:3.12-slim" in dockerfile
    assert 'LABEL org.opencontainers.image.source="https://github.com/SneppX/SFAA"' in dockerfile
    assert "USER sfaa" in dockerfile
    assert "WORKDIR /workspace" in dockerfile
    assert "chown -R sfaa:sfaa /opt/sfaa" not in dockerfile
    assert 'ENTRYPOINT ["sfaa"]' in dockerfile


def test_tagged_release_creates_github_release_with_validated_assets() -> None:
    workflow = (ROOT / ".github" / "workflows" / "publish.yml").read_text(encoding="utf-8")
    assert "create-github-release:" in workflow
    assert "needs.publish-ghcr.result == 'success'" in workflow
    assert "needs.publish-pypi.result == 'success' || needs.publish-pypi.result == 'skipped'" in workflow
    assert "contents: write" in workflow
    assert "gh release create" in workflow
    assert "dist/*" in workflow


def test_release_page_uses_only_canonical_sneppx_urls() -> None:
    page = (ROOT / "website" / "releases.html").read_text(encoding="utf-8")
    assert "https://sneppx.github.io/SFAA/releases.html" in page
    assert "https://github.com/SneppX/SFAA/releases" in page
    assert "https://github.com/orgs/SneppX/packages/container/sfaa" in page
    assert "ammar49-cyber" not in page
