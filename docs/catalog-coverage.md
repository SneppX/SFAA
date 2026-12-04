# Catalog Coverage Snapshot

Snapshot date: 2026-12-03. The repository contains 200 skills and 193 agents across 21 skill categories. Percentages measure inventory against long-term allocation targets; they do not measure quality, behavioral capability, compatibility, or stability.

## Skills by category

| Category | Current | Target | Coverage |
|---|---:|---:|---:|
| programming-languages | 4 | 40 | 10.0% |
| machine-learning | 6 | 60 | 10.0% |
| mathematics | 3 | 30 | 10.0% |
| artificial-intelligence | 10 | 90 | 11.1% |
| compiler-engineering | 6 | 40 | 15.0% |
| cybersecurity | 32 | 90 | 35.6% |
| business | 5 | 40 | 12.5% |
| research | 4 | 30 | 13.3% |
| web-development | 8 | 50 | 16.0% |
| data-science | 6 | 35 | 17.1% |
| systems-programming | 12 | 60 | 20.0% |
| cloud-computing | 7 | 40 | 17.5% |
| networking | 7 | 40 | 17.5% |
| software-engineering | 16 | 70 | 22.9% |
| operating-systems | 9 | 40 | 22.5% |
| databases | 11 | 60 | 18.3% |
| mobile-development | 7 | 30 | 23.3% |
| devops | 11 | 40 | 27.5% |
| game-development | 7 | 25 | 28.0% |
| productivity | 11 | 30 | 36.7% |
| reverse-engineering | 18 | 60 | 30.0% |

## Agents by family

| Family | Current | Target | Coverage |
|---|---:|---:|---:|
| qa-and-testing | 2 | 45 | 4.4% |
| documentation | 1 | 20 | 5.0% |
| cloud-and-infrastructure | 7 | 70 | 10.0% |
| cybersecurity | 30 | 110 | 27.3% |
| reverse-engineering | 11 | 50 | 22.0% |
| business | 5 | 40 | 12.5% |
| web | 8 | 60 | 13.3% |
| compiler-and-language | 10 | 60 | 16.7% |
| software-engineering | 18 | 110 | 16.4% |
| ai-and-ml | 17 | 100 | 17.0% |
| research | 6 | 35 | 17.1% |
| architecture-and-technical-leadership | 9 | 50 | 18.0% |
| devops | 11 | 60 | 18.3% |
| database | 12 | 60 | 20.0% |
| game | 7 | 35 | 20.0% |
| mobile | 7 | 35 | 20.0% |
| systems-and-kernel | 18 | 60 | 30.0% |
| automation | 14 | 20 | 70.0% |

Agent family counts are derived using the explicit directory-to-family mapping in `catalog/agent-directory-map.json`. This avoids assuming that folder names and long-term family names are interchangeable.

## Evaluation coverage

The expanded catalog has 227 behavioral evaluation cases. All 220 skills and 220 agents are linked to at least one evaluation case, and all 220 skills are linked to at least one agent. These are coverage counts, not passing evaluation results; entries remain experimental until cases are executed and reviewed.

## Priorities before the next milestone

The most underrepresented skill categories are reverse engineering (18/60), programming languages (4/40), machine learning (6/60), mathematics (3/30), and artificial intelligence (10/90). The largest agent gaps are QA/testing (2/45), documentation (1/20), cloud/infrastructure (7/70), reverse engineering (11/50), and cybersecurity (30/110).

The automation family and productivity skills have grown substantially in the latest 200/193 expansion, so the next additions should not over-index on that area. Prioritize underrepresented categories only when a proposed workflow has a clear independent task boundary, useful deliverables, safe operating constraints, and a representative evaluation case.

## Keeping this report current

Run:

```sh
python -m skills_for_all coverage --root .
```

The command checks the repository inventory, category targets, agent-directory mappings, and current milestone counts. CI runs it on Python 3.10, 3.12, and 3.13.
