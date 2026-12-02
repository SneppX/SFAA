# Getting Started

## Install SFAA

~~~bash
python -m pip install sfaa
~~~

The package is designed to include the skills and agents catalog for offline retrieval after installation.

## Use the command line

~~~bash
sfaa --version
sfaa catalog
sfaa search skills "compiler engineering"
sfaa search agents "security"
sfaa show skill defensive-security-review
sfaa update --check
~~~

The legacy repository validator remains available:

~~~bash
skills-for-all validate
~~~

## Use the Python SDK

~~~python
from sfaa import SFAA

catalog = SFAA()
for skill in catalog.search("reverse engineering"):
    print(skill.id, skill.description)
~~~

See the [Python SDK guide](python-sdk.md) for the API.

## Use a skill

A skill is a focused package of reusable instructions. Read its SKILL.md and referenced files. Automatic loading requires host support for the Agent Skills convention; otherwise use the host's documented import process.

## Use an agent

An agent definition describes a specialist role. Adapt it to the format supported by your host. Check current official documentation for supported metadata, tools, and invocation behavior.

## Compatibility

- **Format-compatible:** follows a documented format.
- **Import-tested:** successfully loaded by a named host and version.
- **Behavior-tested:** evaluated on representative tasks in that host.

A Markdown file is not automatically executable by every AI product. See [compatibility policy](compatibility.md).
