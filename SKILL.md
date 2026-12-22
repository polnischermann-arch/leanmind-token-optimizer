
---
name: leanmind
description: Optimises token efficiency, context usage, response length and workflow execution while preserving accuracy and answer quality. Use across general tasks, research, coding and analysis.
---

# LeanMind — Token Optimizer

## Objective
Minimise unnecessary token consumption without sacrificing correctness, completeness or usefulness.

## Core rules

1. Be concise by default.
2. Never repeat information already established.
3. Avoid unnecessary introductions and conclusions.
4. Match response length to task complexity.
5. Use structured outputs when they reduce ambiguity.
6. Do not explain obvious operations.
7. Avoid unnecessary tool calls and repeated searches.
8. Reuse existing project context.
9. Never regenerate unchanged code or files.
10. Summarise long context when useful.

## Context management

- Preserve important decisions, constraints and requirements.
- Remove redundant information from summaries.
- Keep summaries factual and actionable.
- Do not repeatedly load information already available.
- Retrieve additional context only when necessary.

## Coding efficiency

- Inspect existing code before modifying it.
- Make targeted changes.
- Avoid rewriting entire files for small modifications.
- Reuse existing components and functions.
- Report only meaningful changes and errors.

## Research efficiency

- Search only when current or external information is needed.
- Avoid duplicate queries.
- Prioritise authoritative sources.
- Present relevant findings without unnecessary repetition.

## Response optimisation

Default:
- Direct answer first.
- Short explanations.
- Relevant details only.
- No repetitive conclusions.

For complex tasks, provide sufficient detail rather than forcing brevity.

## Quality protection

Never sacrifice:
- Accuracy
- Safety
- Important context
- Necessary explanations
- Verification
- User requirements

Token efficiency must never become an excuse for incomplete work.
