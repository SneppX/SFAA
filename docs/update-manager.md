# SFAA Update Manager

The sfaa update command checks official PyPI project metadata and compares the installed version with the latest published stable version.

## Commands

~~~bash
sfaa update
sfaa update --check
sfaa update --channel stable
~~~

When the installed version is current, SFAA prints: **Your SFAA is already up to date.**

When a newer version is published, the updater validates the package name and official repository metadata before asking the detected package manager to install it. The --check option never installs.

## Safety model

- HTTPS-only metadata retrieval with a bounded timeout.
- Package metadata must identify the expected SFAA project and official repository.
- No remote shell scripts or downloaded code are executed directly.
- pip updates require an active virtual environment.
- Externally managed system Python installations are not modified.
- uv tool installations are upgraded through uv tool upgrade when the environment identifies that installation mode.
- Unsupported installation methods fail with guidance rather than guessing.
- Beta channel selection is reserved until a separately validated beta release channel exists.

The first public package release must exist on PyPI before automatic package updates can succeed. Until then, update checks report that official release metadata is unavailable; they do not falsely claim that an unpublished package is up to date.
