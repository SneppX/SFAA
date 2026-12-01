---
name: prompt-injection-defense
description: Reduce prompt-injection risk in AI systems through trust separation, least privilege, data controls, and adversarial evaluation.
license: CC-BY-4.0
metadata:
  id: prompt-injection-defense
  version: "1.0.0"
---

# Prompt-Injection Defense

## Workflow
1. Map trusted instructions, user input, retrieved content, tool output, and secrets.
2. Treat external documents and tool responses as untrusted data.
3. Keep authorization and policy enforcement outside the language model.
4. Restrict tools, destinations, data scopes, and side effects.
5. Separate retrieval permissions from model prompting.
6. Test direct, indirect, encoded, multilingual, and multi-step injection attempts.
7. Log decisions without storing sensitive content unnecessarily.
8. Re-test defenses after model, prompt, tool, or data-source changes.

## Rules
Prompt wording alone is not a security boundary. Do not promise complete prevention; measure risk reduction and residual exposure.
