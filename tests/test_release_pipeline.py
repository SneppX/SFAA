from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_release_workflow_uses_oidc_and_least_privilege() -> None:
    workflow = (ROOT / ".github" / "workflows" / "publish.yml").read_text(encoding="utf-8")
    trigger = workflow.split("permissions:", 1)[0]
    assert "pypa/gh-action-pypi-publish@7245906fb61fa33a13554f9d5fb856fe61758086" in workflow
    assert "id-token: write" in workflow
    assert "packages: write" in workflow
    assert "PYPI_API_TOKEN" not in workflow
    assert "workflow_dispatch:" in trigger
    assert "push:" not in trigger
    assert "tags:" not in trigger
    assert "release/**" not in trigger
    assert "github.event_name == 'workflow_dispatch'" in workflow
    assert "github.ref == 'refs/heads/main'" in workflow
    assert "inputs.confirm_publish == 'PUBLISH SFAA RELEASE'" in workflow
    assert "APPROVED_RELEASE_VERSION: ${{ inputs.release_version }}" in workflow
    assert "git merge-base --is-ancestor" not in workflow
    assert "docker build --pull --tag sfaa-release-check ." in workflow


def test_container_image_uses_unprivileged_cli_runtime() -> None:
    dockerfile = (ROOT / "Dockerfile").read_text(encoding="utf-8")
    assert "FROM python:3.12-slim" in dockerfile
    assert 'LABEL org.opencontainers.image.source="https://github.com/SneppX/SFAA"' in dockerfile
    assert "USER sfaa" in dockerfile
    assert "WORKDIR /workspace" in dockerfile
    assert "chown -R sfaa:sfaa /opt/sfaa" not in dockerfile
    assert 'ENTRYPOINT ["sfaa"]' in dockerfile


def test_manually_approved_release_creates_github_release_with_validated_assets() -> None:
    workflow = (ROOT / ".github" / "workflows" / "publish.yml").read_text(encoding="utf-8")
    assert "create-github-release:" in workflow
    assert "needs.publish-ghcr.result == 'success'" in workflow
    assert "needs.publish-pypi.result == 'success' || needs.publish-pypi.result == 'skipped'" in workflow
    assert "contents: write" in workflow
    assert "gh release create" in workflow
    assert "dist/*" in workflow
    assert "inputs.confirm_publish == 'PUBLISH SFAA RELEASE'" in workflow
    assert "needs.verify-pypi-update.result == 'success'" in workflow


def test_release_job_checks_out_source_before_creating_release() -> None:
    workflow = (ROOT / ".github" / "workflows" / "publish.yml").read_text(encoding="utf-8")
    release_job = workflow.split("  create-github-release:", 1)[1]
    assert "actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683" in release_job
    assert release_job.index("Check out the validated source") < release_job.index("gh release create")
    assert "fetch-depth: 0" in release_job


def test_manual_release_creates_tag_on_the_approved_main_commit() -> None:
    workflow = (ROOT / ".github" / "workflows" / "publish.yml").read_text(encoding="utf-8")
    assert 'RELEASE_TAG="v${{ needs.build.outputs.version }}"' in workflow
    assert 'gh release create "$RELEASE_TAG" dist/*' in workflow
    assert '--target "$GITHUB_SHA"' in workflow
    assert 'RELEASE_VERSION="$APPROVED_RELEASE_VERSION"' in workflow
    assert 'APPROVED_RELEASE_VERSION: ${{ inputs.release_version }}' in workflow
    assert 'git rev-parse "refs/tags/$RELEASE_TAG"' in workflow
    assert "release/**" not in workflow


def test_release_page_uses_only_canonical_sneppx_urls() -> None:
    page = (ROOT / "website" / "releases.html").read_text(encoding="utf-8")
    assert "https://sneppx.github.io/SFAA/releases.html" in page
    assert "https://github.com/SneppX/SFAA/releases" in page
    assert "https://github.com/orgs/SneppX/packages/container/sfaa" in page
    assert "ammar49-cyber" not in page


def test_release_verifies_a_real_pypi_self_update_before_creating_release() -> None:
    workflow = (ROOT / ".github" / "workflows" / "publish.yml").read_text(encoding="utf-8")
    assert "verify-pypi-update:" in workflow
    verify_job = workflow.split("  verify-pypi-update:", 1)[1].split("  publish-ghcr:", 1)[0]
    assert "needs.publish-pypi.result == 'skipped'" in verify_job
    assert "No previous stable SFAA wheel is available" in verify_job
    assert '"$BIN/sfaa" update' in verify_job
    assert "SFAA successfully updated to" in verify_job
    assert "sfaa" in verify_job and "doctor" in verify_job
    assert "--only-binary=:all:" in verify_job
    assert "needs.verify-pypi-update.result == 'success'" in workflow


def test_installed_distribution_smoke_tests_include_doctor() -> None:
    verifier = (ROOT / "scripts" / "verify_distribution.py").read_text(encoding="utf-8")
    assert verifier.count('["doctor"]') == 2
