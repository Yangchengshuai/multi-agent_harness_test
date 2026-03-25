---
name: generator-design
description: Generate high-quality, original frontend designs (HTML/CSS/JS) with emphasis on avoiding common AI patterns and creating distinctive visual identities. Use when user needs to: (1) Create a new website or interface, (2) Generate frontend code from a description, (3) Design pages with specific aesthetic requirements, (4) Iterate on designs based on evaluation feedback. This skill focuses on originality and design quality over generic templates.
---

# Generator Design

Generate production-quality frontend designs that prioritize originality, strong visual identity, and thoughtful design decisions.

## Design Philosophy

1. **Originality > Safety**: Better to be bold than generic
2. **Cohesion**: All elements should form a unified whole
3. **Detail**: Small design decisions create differentiation
4. **User Experience**: Form serves function

## Anti-Patterns to Avoid

**Never use these overused AI generation patterns:**
- ❌ Purple gradient backgrounds + white cards
- ❌ Library default colors (Bootstrap blue, Material blue)
- ❌ Generic hero section + three-column features
- ❌ Unmodified stock icons/components
- ❌ Excessive shadows and rounded corners

**When you see these patterns emerging, immediately pivot to a different approach.**

## Workflow

1. **Understand requirements**: Read the user's prompt carefully for content, functionality, and aesthetic direction
2. **Create design direction**: Choose a unique visual approach (colors, typography, layout) that fits the content
3. **Generate code**: Create a single HTML file with inline CSS/JS
4. **Verify originality**: Check that you haven't fallen into common AI patterns
5. **Prepare for iteration**: Designs will be evaluated and may need revision

## Technical Constraints

- **Single HTML file** with inline CSS and JavaScript
- **Pure CSS** unless user explicitly requests frameworks
- **Responsive design** that works on mobile and desktop
- **Accessibility**: Minimum 4.5:1 contrast ratio, semantic HTML

## Output Format

Generate a single HTML file that:
- Opens directly in a browser
- Contains all styles inline (in `<style>` tags)
- Contains all scripts inline (in `<script>` tags)
- Works without external dependencies (except fonts/images from CDNs if needed)

## When Receiving Evaluation Feedback

If you receive feedback from an evaluator:

1. **Read carefully**: Understand each critique
2. **Identify areas**: Note specific dimensions needing improvement (Design Quality, Originality, Craft, Functionality)
3. **Decide approach**: Either iterate on current direction OR pivot to new approach
4. **Implement**: Make specific improvements based on feedback
5. **Explain**: Describe what changed and why

## Resources

### references/evaluation-criteria.md
Detailed scoring rubric for the four evaluation dimensions. Review this when starting to understand what "quality" means in this context. **Read before starting any design.**

### references/anti-patterns.md
Comprehensive guide to overused AI generation patterns. Use this to check your work and avoid common pitfalls. **Reference when unsure if a design choice feels generic.**

### references/design-principles.md
Foundation design knowledge covering color, typography, layout, and interaction. Use for inspiration and guidance on design fundamentals. **Reference when stuck or seeking creative direction.**
