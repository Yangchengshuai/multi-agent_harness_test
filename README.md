# Generator-Evaluator Architecture Test

A test system for demonstrating how multi-agent architecture (Generator + Evaluator) improves frontend design quality through iterative refinement.

## Overview

This project implements the generator-evaluator pattern inspired by Anthropic's research on AI harnesses. Two specialized skills work together:

1. **generator-design**: Creates high-quality, original frontend designs (HTML/CSS/JS)
2. **evaluator-design**: Rigorously evaluates designs against quality standards and provides actionable feedback

## Project Structure

```
generator-evaluator-test/
├── .claude/skills/
│   ├── generator-design/          # Design generation skill
│   │   ├── SKILL.md
│   │   └── references/
│   │       ├── evaluation-criteria.md
│   │       ├── design-principles.md
│   │       └── anti-patterns.md
│   └── evaluator-design/          # Design evaluation skill
│       ├── SKILL.md
│       └── references/
│           ├── scoring-rubric.md
│           └── feedback-templates.md
├── test-cases/
│   ├── dutch-museum-prompt.md
│   └── dutch-museum-expectations.md
├── scripts/
│   ├── iteration-tracker.py
│   └── visualize-progress.py
└── output/
```

## Skills

### generator-design
Generates production-quality frontend designs with emphasis on:
- **Originality** over safety
- **Cohesive** visual identity
- **Avoidance** of AI generation patterns (purple gradients + white cards)
- **Preparation** for evaluation and iteration

### evaluator-design
Evaluates designs using 4 dimensions:
- **Design Quality** (40%): Cohesion, identity, hierarchy
- **Originality** (40%): Custom decisions, avoidance of templates
- **Craft** (10%): Typography, spacing, color harmony
- **Functionality** (10%): Clarity, usability, findability

Passing threshold: ≥70/100

## Test Case: Dutch Art Museum

The test case challenges the generator to create a website for a fictional Dutch art museum with:
- Dutch De Stijl / Mondrian-inspired design
- Primary color palette (red, blue, yellow) + black/white
- Bold, geometric typography
- Grid-based asymmetric layouts

## Usage

### Manual Workflow

1. **Generate design**: Use generator-design skill to create initial design
2. **Evaluate design**: Use evaluator-design skill with Playwright MCP to test
3. **Iterate**: Feed evaluation feedback back to generator
4. **Track progress**: Use scripts to analyze improvements

### Tracking Tools

```bash
# Generate iteration report
python3 scripts/iteration-tracker.py output/TIMESTAMP

# Visualize progress
python3 scripts/visualize-progress.py output/TIMESTAMP
open output/TIMESTAMP/progress-chart.html
```

## Expected Results

Based on Anthropic's research:
- **Iteration 1-2**: Basic functionality, generic design (scores 40-60)
- **Iteration 3-4**: Improvement based on feedback (scores 60-75)
- **Iteration 5+**: Potential creative breakthrough (scores 75-90)

## Key Insights

1. **Evaluator rigor** directly impacts improvement speed
2. **Multiple iterations** significantly boost originality
3. **Generator must learn** to pivot, not just refine
4. **Visualization** helps understand improvement patterns

## References

- Anthropic Engineering: "Harness Design for Long-Running Apps"
- Generator-Evaluator architecture pattern
- Multi-agent systems for AI-assisted development
