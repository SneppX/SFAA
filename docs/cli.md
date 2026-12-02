# SFAA CLI Reference

## Catalog discovery

~~~bash
sfaa catalog
sfaa list skills
sfaa list agents --category cybersecurity
sfaa search skills "reverse engineering"
sfaa search agents "incident response" --limit 10
sfaa show skill binary-static-analysis
sfaa show agent reverse-engineering-specialist
~~~

Search is local and deterministic. It searches IDs, names, descriptions, and catalog paths. Listing and retrieval do not execute the returned instructions.

## Validation

In a source checkout, run the existing repository validator:

~~~bash
sfaa validate
skills-for-all validate --strict
~~~

The legacy skills-for-all command remains available for existing repository workflows.

## Updates

~~~bash
sfaa update
sfaa update --check
sfaa update --channel stable
~~~

See the [update manager security model](update-manager.md). Automatic package installation requires a supported installation environment and a published official release.

## Exit behavior

- 0: command completed successfully.
- 2: invalid request, unavailable official update metadata, or unsupported update mode.
- Other non-zero values: package-manager or validation failure.
