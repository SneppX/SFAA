# Public Release Readiness

The repository is currently public. This checklist tracks the remaining public-discovery and release-verification work; it is not a claim that every release gate is complete.

- [x] Establish the content and tooling license split.
- [x] Add contribution, governance, security, and conduct policies.
- [x] Add skill and agent catalogs with machine-readable metadata.
- [x] Add dependency, metadata, symlink, duplicate-body, compatibility, and evaluation-reference validation.
- [x] Add representative task evaluation cases, result schemas, and scoring guidance.
- [x] Document the VS Code Copilot agent format with import and behavior testing explicitly marked as unverified.
- [x] Configure least-privilege CI with pinned action SHAs and a Python 3.10, 3.12, and 3.13 matrix.
- [x] Publish the repository and verify public README and license access.
- [x] Save the repository About description and relevant topics.
- [x] Confirm the Quality workflow is green for the exact current main commit (`83f098c`).
- [ ] Review historical and future third-party content, links, and attribution; the provenance audit documents its scope and limitations.
- [ ] Configure and verify a custom GitHub social preview image.
- [ ] Record search-discovery and traffic baselines after public release.
- [ ] Re-check public clone, README rendering, license display, repository topics, and Actions badge after the `0.3.0` release.

Do not claim that SEO indexing, rankings, traffic, or adoption are complete. Search engines control their own crawl and indexing schedules. A public repository and an llms.txt file do not guarantee indexing or discovery.
