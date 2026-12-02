# Catalog Coverage Snapshot

<text>Snapshot date: 2026-12-02. The repository contains 150 skills and 150 agents. Percentages measure inventory against long-term allocation targets; they do not measure quality, behavioral capability, compatibility, or stability.</text>

## Skills by category

| Category | Current | Target | Coverage |
|---|---:|---:|---:|
| Productivity | 0 | 30 | 0.0% |
| Programming languages | 4 | 50 | 8.0% |
| Machine learning | 6 | 60 | 10.0% |
| Mathematics | 3 | 30 | 10.0% |
| Artificial intelligence | 10 | 90 | 11.1% |
| Compiler engineering | 6 | 50 | 12.0% |
| Cybersecurity | 11 | 90 | 12.2% |
| Business | 5 | 40 | 12.5% |
| Research | 4 | 30 | 13.3% |
| Web development | 8 | 50 | 16.0% |
| Systems programming | 12 | 70 | 17.1% |
| Data science | 6 | 35 | 17.1% |
| Networking | 7 | 40 | 17.5% |
| Cloud computing | 7 | 40 | 17.5% |
| Software engineering | 16 | 90 | 17.8% |
| Operating systems | 9 | 50 | 18.0% |
| Databases | 11 | 60 | 18.3% |
| Mobile development | 7 | 30 | 23.3% |
| DevOps | 11 | 40 | 27.5% |
| Game development | 7 | 25 | 28.0% |

## Agents by family

| Family | Current | Target | Coverage |
|---|---:|---:|---:|
| Automation | 0 | 20 | 0.0% |
| QA and testing | 2 | 45 | 4.4% |
| Documentation | 1 | 20 | 5.0% |
| Cybersecurity | 12 | 120 | 10.0% |
| Cloud and infrastructure | 7 | 70 | 10.0% |
| Business | 5 | 40 | 12.5% |
| Web | 8 | 60 | 13.3% |
| Compiler and language | 10 | 70 | 14.3% |
| Software engineering | 18 | 120 | 15.0% |
| AI and ML | 17 | 100 | 17.0% |
| Research | 6 | 35 | 17.1% |
| Architecture and technical leadership | 9 | 50 | 18.0% |
| DevOps | 11 | 60 | 18.3% |
| Database | 12 | 60 | 20.0% |
| Mobile | 7 | 35 | 20.0% |
| Game | 7 | 35 | 20.0% |
| Systems and kernel | 18 | 80 | 22.5% |

Agent family counts are derived using the explicit directory-to-family mapping in `catalog/agent-directory-map.json`. This avoids assuming that folder names and long-term family names are interchangeable.

## Priorities for the next milestone

The largest justified gaps are:

1. Productivity skills and automation agents, which currently have no entries.
2. Programming-language design and implementation, where the skill category has only four entries.
3. QA/testing and documentation agents, which are also severely underrepresented.
4. Mathematics, research, and machine-learning skills, where specialist coverage is still thin.
5. Cybersecurity, cloud/infrastructure, business, and web specialists.

The next 200/200 milestone should draw from these gaps while preserving independent task boundaries. Do not allocate additions solely to categories with the lowest percentage; confirm that each proposed workflow is useful, non-duplicative, testable, and safe.

## Keeping this report current

Run:

```sh
python -m skills_for_all coverage --root .
```

The command checks the repository inventory, category targets, agent-directory mappings, and the current milestone counts. CI runs it on Python 3.10, 3.12, and 3.13.
