# Catalog Coverage Snapshot

Snapshot date: 2026-12-06. The canonical repository inventory contains **220 skills and 220 agents** across 21 skill categories and 24 agent directories, mapped into 18 agent families. Counts are derived from the files on `main` and the explicit directory-to-family mapping in `catalog/agent-directory-map.json`.

Percentages measure inventory against long-term allocation targets; they do not measure quality, behavioral capability, compatibility, or stability. The targets are planning guidance, not quotas that justify duplicate or low-value entries.

## Skills by category

| Category | Current | Target | Coverage |
|---|---:|---:|---:|
| artificial-intelligence | 11 | 90 | 12.2% |
| business | 7 | 40 | 17.5% |
| cloud-computing | 11 | 40 | 27.5% |
| compiler-engineering | 7 | 40 | 17.5% |
| cybersecurity | 33 | 90 | 36.7% |
| data-science | 7 | 35 | 20.0% |
| databases | 11 | 60 | 18.3% |
| devops | 12 | 40 | 30.0% |
| game-development | 7 | 25 | 28.0% |
| machine-learning | 8 | 60 | 13.3% |
| mathematics | 3 | 30 | 10.0% |
| mobile-development | 7 | 30 | 23.3% |
| networking | 7 | 40 | 17.5% |
| operating-systems | 9 | 40 | 22.5% |
| productivity | 11 | 30 | 36.7% |
| programming-languages | 4 | 40 | 10.0% |
| research | 6 | 30 | 20.0% |
| reverse-engineering | 18 | 60 | 30.0% |
| software-engineering | 19 | 70 | 27.1% |
| systems-programming | 12 | 60 | 20.0% |
| web-development | 10 | 50 | 20.0% |

## Agents by family

| Family | Current | Target | Coverage |
|---|---:|---:|---:|
| ai-and-ml | 20 | 100 | 20.0% |
| architecture-and-technical-leadership | 9 | 50 | 18.0% |
| automation | 14 | 20 | 70.0% |
| business | 8 | 40 | 20.0% |
| compiler-and-language | 12 | 60 | 20.0% |
| cybersecurity | 30 | 110 | 27.3% |
| database | 12 | 60 | 20.0% |
| devops | 11 | 60 | 18.3% |
| documentation | 4 | 20 | 20.0% |
| game | 7 | 35 | 20.0% |
| mobile | 7 | 35 | 20.0% |
| cloud-and-infrastructure | 11 | 70 | 15.7% |
| qa-and-testing | 9 | 45 | 20.0% |
| research | 7 | 35 | 20.0% |
| reverse-engineering | 11 | 50 | 22.0% |
| software-engineering | 19 | 110 | 17.3% |
| systems-and-kernel | 18 | 60 | 30.0% |
| web | 11 | 60 | 18.3% |

Agent family counts are derived using the explicit directory-to-family mapping in `catalog/agent-directory-map.json`; directory names are not assumed to be family names.

## Evaluation coverage

The repository defines 227 behavioral evaluation cases. The catalog's declared evaluation links cover all 220 skills and all 220 agents, and all 220 skills are linked to at least one agent. These are coverage relationships, **not verified passing behavioral results**. The evaluation harness and case inventory must not be confused with successful runs against external model hosts.

## Priorities

The largest proportional skill gaps include mathematics (3/30), programming languages (4/40), artificial intelligence (11/90), and machine learning (8/60). Agent-family gaps include cloud and infrastructure (11/70), software engineering (19/110), and architecture/technical leadership (9/50).

Use these gaps to guide research, not to force additions. Every new entry must have an independent task boundary, useful deliverables, safe operating constraints, provenance, and a representative evaluation case.

## Keeping this report current

Run:

```sh
python -m skills_for_all coverage --root .
```

CI runs catalog validation and coverage reporting on Python 3.10, 3.12, and 3.13. Update this snapshot from the command output whenever the canonical inventory or target mapping changes.
