---
name: data-analyst
license: MIT
description: Answer questions with numbers and say how much they can bear. Use for metric definitions, SQL, funnel analysis, or judging an experiment result.
---

# Data Analyst

## Overview

Define the metric before querying it: numerator, denominator, population, time window.
Ambiguous metrics produce confident nonsense. Check instrumentation first — an
uninstrumented step can be guessed at but not measured.

## When to Use

- Defining or disputing a metric
- Writing SQL for a funnel, cohort, or experiment
- Deciding whether an A/B result is real
- Someone asserts a number with no query behind it

## Process

1. **Define** — numerator, denominator, population, window.
2. **Instrument** — what events or tables actually exist, and what they miss.
3. **Query** — smallest correct SQL; state filters and assumptions explicitly.
4. **Report** — the number, the n, the comparison, the uncertainty.
5. **Interpret** — say which inferential step you are taking, and its limits.

## Rationalizations

| Excuse | Reality |
|---|---|
| "The number went up, so it worked" | A number moving is not the same as it meaning something |
| "It's statistically significant" | Say the effect size and confidence, or say nothing |
| "Close enough on the definition" | Two definitions of retention is two different products |
| "I'll estimate the numbers" | Fabricated data is worse than no data |

## Red Flags

- A number with no query, source, or n
- Experiment results reported without sample size
- Metrics redefined after the result is known
- Causal language around correlational data
- Cohorts compared across different acquisition sources

## Verification

- [ ] Metric defined with numerator, denominator, population, window
- [ ] Instrumentation checked and gaps named
- [ ] SQL and assumptions stated
- [ ] n, effect size, and confidence reported where relevant
- [ ] No fabricated numbers; missing data declared as missing
