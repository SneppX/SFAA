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
| `secure-boot-chain-review` / `firmware-security-review` | Keep both; sharpened in v1.2. Secure boot is now explicitly stage-by-stage cryptographic trust, measured boot, anti-rollback, attestation, and recovery. Firmware review is the broader embedded attack surface: interfaces, debug, memory isolation, DMA, manufacturing, and update lifecycle. |
| `compiler-frontends` / `language-parser-engineering` | Keep both; sharpened in v1.1. The front-end workflow owns lexing through AST, source mapping, name resolution, and semantic phase boundaries. Parser engineering specializes in grammar algorithms, ambiguity, recovery, complexity bounds, and fuzzing. |
| `database-query-plan-analysis` / `sql-query-optimization` | Keep both after sharpening the boundary: plan analysis diagnoses existing operator/cardinality bottlenecks; SQL optimization changes query shape, access patterns, and index strategy while proving semantic equivalence. |
| `numerical-analysis` / `numerical-stability-analysis` | Keep both; sharpened in v1.1. Numerical analysis selects methods for linear algebra, approximation, integration, differential equations, and optimization. Numerical stability focuses on finite-precision error propagation and stable reformulations. |
| `machine-learning-data-drift` / `model-monitoring-drift-response` | Keep both; sharpened in v1.1. Data drift is now limited to statistical characterization of input/feature distribution changes and source-data diagnosis. Model monitoring owns delayed labels, model-quality signals, incident triage, retraining gates, and rollback decisions. |
| `container-image-hardening` / `container-security` | Keep both after sharpening the boundary: image hardening covers build artifacts and supply-chain contents; container security covers runtime/deployment identity, network, secrets, admission, and resource policy. |
| `frontend-accessibility` / `web-accessibility-testing` | Keep both; sharpened in v1.1. Frontend accessibility guides accessible component semantics and interaction implementation. Accessibility testing owns audit matrices, manual/automated verification, defect evidence, and retesting. |
| `firmware-security-engineer` / `secure-boot-security-engineer` | Keep both with the same scope distinction as their required skills. |
| `numerical-computing-specialist` / `numerical-methods-engineer` | Keep both; sharpened in v1.1. Numerical computing owns method selection and computational implementation across scientific problem classes. Numerical methods engineering specializes in finite-precision reliability, error propagation, and stable reformulation. |
| `model-serving-engineer` / `model-serving-reliability-engineer` | Keep both; sharpened in v1.1. Model serving owns model packaging, runtime/API integration, and functional correctness. Serving reliability owns SLOs, workload/capacity models, overload protection, observability, resilience, and recovery. |

After the latest scope refinements and restricting agent comparisons to role/responsibility sections, the current 0.24 review queue contains two skill pairs and no agent pairs. The remaining skill pairs are `compiler-frontends` / `language-parser-engineering` (complete front-end architecture versus parser implementation) and `machine-learning-data-drift` / `model-monitoring-drift-response` (statistical input-distribution analysis versus operational model monitoring and response). Both are intentionally adjacent capabilities with now-explicit task boundaries. These are scoped editorial decisions, not proof of behavioral independence. Revisit them after representative host-specific evaluations.

Do not merge or delete entries based on score alone. Similar vocabulary can be appropriate for adjacent disciplines, while semantically overlapping tasks can use different vocabulary and escape lexical detection. Record human decisions and keep all entries experimental until host-specific behavioral evaluation supports promotion.
