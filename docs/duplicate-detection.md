# Duplicate and Overlap Review

The local validator computes SHA-256 hashes of entry bodies after whitespace normalization and case folding. Exact normalized matches produce warnings; they do not prove semantic duplication.

Reviewers must also compare purpose, activation conditions, workflow, expected output, and safety boundaries. Merge near-duplicates when one entry can cover the use cases without becoming vague. Keep separate entries only when they have a genuinely distinct scope, technical method, or operational contract.

Do not automatically delete entries based on similarity scores. Similarity tools can produce false positives and miss conceptual overlap. Record the reason when two closely related entries are intentionally retained.
