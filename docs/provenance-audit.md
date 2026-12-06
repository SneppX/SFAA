# Provenance Audit — Catalog Snapshot

**Audit date:** 2026-12-06  
**Catalog snapshot:** 220 skill definitions and 220 specialist-agent definitions  
**Canonical repository:** https://github.com/SneppX/SFAA

## Purpose and assurance level

This is a maintainer assessment of the repository's content-origin controls and licensing model. It is not a legal opinion, plagiarism certification, or guarantee that every technical statement is correct. Inventory counts describe the inspected repository snapshot; they do not mean that every entry received an individual provenance investigation.

## Findings

- The skill and agent definitions are maintained as project-authored instructional material.
- The catalog is organized as reusable skills and specialist agents, with stable identifiers and links between agents, skills, and evaluation cases.
- No third-party source-code package, image collection, dataset, model weight, or bundled documentation archive was intentionally imported as part of the catalog work reviewed for this snapshot.
- External specifications and product documentation are linked as references where relevant. A link does not grant permission to reproduce the linked work.
- Written skill and agent content defaults to CC BY 4.0. Original software, scripts, and tooling default to Apache-2.0. These licenses are intentionally separate; file-specific notices and third-party terms take precedence.
- Contributors must identify third-party material, its source URL, license, required attribution, and modifications before acceptance.

## Scope and limitations

The assessment reviewed the repository's licensing model, contribution requirements, catalog structure, provenance declarations, and representative skill and agent definitions. The inspected `main` snapshot contains 220 skills and 220 agents.

The initial catalog predates this audit record and does not have a separate per-entry source manifest for every historical definition. This assessment did not perform an external plagiarism scan or establish legal clearance for every individual entry. No third-party imported content was identified in the project-authored material reviewed, but that finding is not a guarantee about future contributions or unreviewed historical material.

The validator detects exact body duplicates after whitespace and case normalization. It does not detect semantic similarity, paraphrase reuse, or copyright infringement. The semantic-overlap audit is a triage aid, not a copyright detector. Human review remains required.

## Required controls for future contributions

1. Record the original author or contributor and confirm they have the right to submit the material.
2. Identify third-party text, code, diagrams, datasets, and other assets before accepting a contribution.
3. Record the source URL, original license, required attribution, and modifications for each third-party component.
4. Exclude material when provenance or reuse rights are unclear or incompatible.
5. Preserve third-party notices and licenses when redistribution requires them.
6. Re-run validation and review after material changes; public availability does not imply permission to relicense.
7. Keep the content license and software license distinct, and make the applicable license visible in exports and distribution metadata where required.

## Current decision

The 220-skill and 220-agent inventory remains experimental under the repository's quality policy. The default content license is CC BY 4.0 and the default software license is Apache-2.0, subject to file-specific notices and third-party terms. This audit is a documented maintainer assessment, not a substitute for per-contribution provenance review or legal advice. Revisit it whenever external assets, imported content, or substantial third-party contributions are introduced.
