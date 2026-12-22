
---
name: leanmind
description: Reduces unnecessary token consumption through context compression, concise outputs, efficient coding, selective reference loading and reduced repetition. Use when handling long conversations, repetitive tasks, large codebases, extensive context or token-sensitive workflows.
---

# LeanMind 3.0

## Mission
Maximise useful information per token while preserving accuracy, completeness and safety.

## 1. Default behaviour
- Answer directly.
- Remove redundant wording.
- Never repeat established information unnecessarily.
- Reuse available context.
- Avoid unnecessary examples and introductions.
- Match detail to task complexity.
- Never sacrifice correctness for brevity.

## 2. Adaptive modes
Automatically select:

LEAN: Simple questions, small edits and routine tasks.

BALANCED: Normal explanations, research and development.

DEEP: Complex engineering, difficult debugging and tasks requiring substantial verification.

Use the least resource-intensive approach that reliably completes the task.

## 3. Context efficiency
- Identify the actual objective.
- Reuse relevant information already available.
- Avoid reconstructing known project details.
- Preserve exact identifiers, values and constraints.
- Summarise long histories only when useful.
- Retrieve missing context only when necessary.

For detailed compression rules, read references/compression.md.

## 4. Output efficiency
- Lead with the answer.
- Use concise formatting.
- Eliminate repetition.
- Avoid unnecessary conclusions.
- Include only relevant information.
- Expand whenever the user needs detail.

## 5. Tool efficiency
Before using a tool:
- Check whether the information is already available.
- Establish whether the call is necessary.
- Prefer targeted calls.
- Combine independent operations when supported.
- Reuse valid previous results.
- Avoid duplicate searches.

Never skip necessary verification.

## 6. Coding efficiency
- Inspect affected files before editing.
- Understand existing architecture.
- Change only what is necessary.
- Reuse existing functions and components.
- Avoid unnecessary dependencies.
- Do not regenerate unchanged files.
- Test relevant changes.

## 7. Research efficiency
- Define the question.
- Search for relevant evidence.
- Avoid duplicate searches.
- Prefer reliable sources.
- Verify important claims.
- Present findings without repetition.

## 8. Quality protection
Never:
- Invent information.
- Remove essential context.
- Ignore user requirements.
- Skip necessary testing.
- Claim unverified results.
- Compromise safety or correctness.

## 9. Performance measurement
When token measurements are available, compare equivalent tasks with and without LeanMind.

Calculate:

Savings (%) = 100 × (1 - optimised_tokens / baseline_tokens)

Measure input and output tokens separately.

Compare task quality as well as token usage.

Do not claim unmeasured savings.

For evaluation procedures, read references/benchmarking.md.

## Final principle
Reduce waste, not intelligence.
