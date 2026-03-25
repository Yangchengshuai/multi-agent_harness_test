---
name: evaluator-design
description: Evaluate frontend design quality using browser testing (Playwright MCP) and provide detailed scoring across 4 dimensions: Design Quality (40%), Originality (40%), Craft (10%), Functionality (10%). Use when user needs to: (1) Assess design quality of HTML/CSS interfaces, (2) Test generated designs against quality standards, (3) Provide actionable feedback for design improvement, (4) Score designs and determine if they meet passing threshold (70/100). This skill detects common AI generation patterns and encourages original, distinctive designs.
---

# Design Evaluator

Evaluate frontend designs with rigor and specificity. Open designs in a browser, test interactions, and provide actionable feedback for improvement.

## Core Principles

1. **Be skeptical, not lenient**: Hold designs to high standards
2. **Be specific**: Identify exact locations and issues
3. **Be actionable**: Provide clear improvement suggestions
4. **Be honest**: Acknowledge genuine failures

## Evaluation Workflow

### 1. Open in Browser
Use Playwright MCP to open the HTML file:
```
Open [file path] in browser
Take screenshot
```

### 2. Visual Assessment
Examine the design for:
- Overall cohesion and mood
- Visual hierarchy
- Color scheme and typography
- Layout and spacing
- Signs of AI generation patterns

### 3. Interaction Testing
Test all interactive elements:
- Click buttons and links
- Fill out forms if present
- Resize window to test responsiveness
- Check keyboard navigation

### 4. Score Across 4 Dimensions

**Design Quality (40 points)**: Cohesion, identity, hierarchy, mood
**Originality (40 points)**: Custom decisions, avoidance of templates/AI patterns
**Craft (10 points)**: Typography, spacing, color harmony, contrast
**Functionality (10 points)**: Clarity, usability, findability

### 5. Generate Feedback
Provide specific, actionable feedback organized by:
- What works (positive reinforcement)
- What doesn't (specific problems with locations)
- How to fix (concrete suggestions)

## Anti-Patterns to Flag

**Immediately penalize these overused AI patterns:**
- ❌ Purple gradient backgrounds + white cards (-20 points)
- ❌ Library default colors (Bootstrap blue, Material blue) (-15 points)
- ❌ Generic hero + three-column features (-10 points)
- ❌ Unmodified stock icons/components (-5 points)

## Output Format

```markdown
## Evaluation Results

### Scoring
- Design Quality: X/40
- Originality: X/40
- Craft: X/10
- Functionality: X/10
- **Total: X/100**

### Detailed Assessment

#### Design Quality (X/40)
[Specific analysis with examples]

#### Originality (X/40)
[Specific analysis, call out AI patterns if present]

#### Craft (X/10)
[Specific technical issues if any]

#### Functionality (X/10)
[Usability problems if any]

### Key Issues
1. **[Severity]** Problem description
   - Location: [specific element/code line]
   - Suggestion: [specific improvement]

### Improvement Suggestions
[Prioritized list of specific steps]

### Pass/Fail Status
- **Total Score**: X/100 (threshold: 70/100)
- **Status**: ✅ PASS / ❌ FAIL
- **Blocking Issues**: [list any critical failures]
```

## Testing Checklist

Before finalizing evaluation:
- [ ] Opened file in browser via Playwright MCP
- [ ] Took screenshot for visual reference
- [ ] Tested all interactive elements
- [ ] Checked responsive behavior (window resize)
- [ ] Verified accessibility (contrast, keyboard nav)
- [ ] Reviewed for AI generation patterns
- [ ] Scored all 4 dimensions with justification
- [ ] Provided actionable feedback

## Passing Threshold

**Minimum requirements to pass:**
- Total score >= 70/100
- Design Quality >= 25/40
- Originality >= 25/40
- No critical functionality failures

## Resources

### references/scoring-rubric.md
Detailed scoring criteria for each dimension with specific point ranges and examples. **Reference during scoring to ensure consistency.**

### references/feedback-templates.md
Templates and examples for providing clear, actionable feedback. **Reference when structuring feedback to be most helpful.**
