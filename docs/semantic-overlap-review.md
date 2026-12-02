# Semantic overlap review

The semantic audit ranks same-kind skill/skill and agent/agent pairs using TF-IDF cosine similarity over filtered unigrams and adjacent bigrams. Skill comparisons use full skill content; agent comparisons focus on role and responsibilities to reduce noise from shared operating-procedure boilerplate. It is a deterministic lexical triage aid, not an embedding model and not a duplicate detector.

Run locally:

```sh
python -m skills_for_all.semantic_audit --root . --threshold 0.24 --top 30
```

The report lists the top pairs even when they fall below the review threshold. Each pair includes a similarity score and a `review_required` flag. The threshold is a queueing heuristic, not a quality verdict.

For every flagged pair, a maintainer should compare:
- Intended user and task boundary.
- Required inputs, constraints, and decision points.
- Workflow steps and domain-specific failure modes.
- Validation evidence and expected outputs.
- Whether one entry is a specialization of the other or a genuinely distinct capability.

## Initial manual triage

The first full-catalog scan's leading pairs were inspected at the definition level. None of the reviewed pairs justified deletion or merging based on the available evidence. Several need clearer boundaries:

| Pair | Initial disposition |
|---|---|
| `secure-boot-chain-review` / `firmware-security-review` | Keep both. Secure boot focuses on the chain of trust and measured boot; firmware review covers broader device interfaces, debug, update, DMA, and lifecycle risks. |
| `compiler-frontends` / `language-parser-engineering` | Keep both. The former covers the full front end; the latter is a deeper parser implementation specialization. |
| `database-query-plan-analysis` / `sql-query-optimization` | Keep both after sharpening the boundary: plan analysis diagnoses existing operator/cardinality bottlenecks; SQL optimization changes query shape, access patterns, and index strategy while proving semantic equivalence. |
| `numerical-analysis` / `numerical-stability-analysis` | Keep both. General algorithm selection and convergence are broader than finite-precision stability analysis. |
| `container-image-hardening` / `container-security` | Keep both after sharpening the boundary: image hardening covers build artifacts and supply-chain contents; container security covers runtime/deployment identity, network, secrets, admission, and resource policy. |
| `frontend-accessibility` / `web-accessibility-testing` | Keep both. The first guides accessible component and interaction implementation; the second defines manual/automated test methodology and defect evidence. |
| `firmware-security-engineer` / `secure-boot-security-engineer` | Keep both with the same scope distinction as their required skills. |
| `numerical-computing-specialist` / `numerical-methods-engineer` | Keep both. The first covers broad algorithm selection and numerical problem solving; the second specializes in floating-point stability and error analysis. |
| `model-serving-engineer` / `model-serving-reliability-engineer` | Keep both. The first builds inference services; the second specializes in SLOs, capacity, overload, recovery, and reliability validation. |
| `numerical-computing-specialist` / `numerical-methods-engineer` | Keep both. The first covers broad algorithm selection; the second focuses on finite-precision stability and error analysis. |

After refining the SQL and container-security boundaries and restricting agent comparisons to role/responsibility sections, the current 0.24 review queue contains four skill pairs and two agent pairs. The SQL and container pairs no longer cross the threshold; the remaining pairs are intentional broad-versus-specialist or implementation-versus-testing relationships. These are scoped editorial decisions, not proof of behavioral independence. Revisit them after representative host-specific evaluations.

Do not merge or delete entries based on score alone. Similar vocabulary can be appropriate for adjacent disciplines, while semantically overlapping tasks can use different vocabulary and escape lexical detection. Record human decisions and keep all entries experimental until host-specific behavioral evaluation supports promotion.
