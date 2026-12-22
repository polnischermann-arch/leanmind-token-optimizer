
# LeanMind Benchmarking

## Objective
Measure real token savings without reducing task quality.

## Metrics
- Input tokens
- Output tokens
- Total tokens
- Tool calls
- Accuracy
- Task completion

## Testing procedure
1. Select representative tasks.
2. Run each task without LeanMind.
3. Record token consumption.
4. Repeat with LeanMind.
5. Record token consumption.
6. Compare equivalent results.
7. Check accuracy and completeness.

## Calculation

Savings (%) = 100 * (1 - optimised / baseline)

## Target
Aim for 85% savings in suitable repetitive workflows.

## Acceptance criteria
- Correct results.
- No missing requirements.
- No lost essential context.
- Measurable token reduction.

Never report estimated savings as measured results.
