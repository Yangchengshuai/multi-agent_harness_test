#!/usr/bin/env python3
"""
Track and analyze generator-evaluator iteration progress.
"""

import sys
import os
from pathlib import Path
import json
from datetime import datetime

def parse_scores(csv_path):
    """Parse scores CSV."""
    scores = []
    if not csv_path.exists():
        return scores

    with open(csv_path, 'r') as f:
        for line in f:
            if line.strip():
                parts = line.strip().split(',')
                if len(parts) >= 4:
                    iteration, total, design, originality = parts[:4]
                    scores.append({
                        'iteration': int(iteration),
                        'total': int(total),
                        'design': int(design),
                        'originality': int(originality)
                    })
    return scores

def generate_report(output_dir):
    """Generate iteration report."""

    output_path = Path(output_dir)
    csv_path = output_path / 'scores.csv'

    if not csv_path.exists():
        print("❌ No scores file found")
        return

    scores = parse_scores(csv_path)

    if not scores:
        print("❌ No scores recorded")
        return

    report_path = output_path / 'report.md'

    with open(report_path, 'w') as f:
        f.write("# Generator-Evaluator Iteration Report\n\n")
        f.write(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        # Prompt
        prompt_path = output_path / 'prompt.txt'
        if prompt_path.exists():
            f.write("## Original Prompt\n\n")
            with open(prompt_path, 'r') as pf:
                f.write(f"```\n{pf.read()}\n```\n\n")

        # Score progress
        f.write("## Score Progress\n\n")
        f.write("| Iteration | Total | Design Quality | Originality |\n")
        f.write("|-----------|-------|----------------|-------------|\n")

        for score in scores:
            f.write(f"| {score['iteration']} | {score['total']}/100 | {score['design']}/40 | {score['originality']}/40 |\n")

        f.write("\n")

        # Analysis
        f.write("## Analysis\n\n")

        if len(scores) > 1:
            # Calculate improvements
            first = scores[0]
            last = scores[-1]

            total_improvement = last['total'] - first['total']
            design_improvement = last['design'] - first['design']
            originality_improvement = last['originality'] - first['originality']

            f.write(f"### Improvement Statistics\n\n")
            f.write(f"- **Total improvement**: +{total_improvement} (from {first['total']} to {last['total']})\n")
            f.write(f"- **Design quality improvement**: +{design_improvement} (from {first['design']} to {last['design']})\n")
            f.write(f"- **Originality improvement**: +{originality_improvement} (from {first['originality']} to {last['originality']})\n\n")

            # Trends
            f.write("### Trends\n\n")

            total_trend = "increasing" if scores[-1]['total'] > scores[0]['total'] else "decreasing"
            design_trend = "increasing" if scores[-1]['design'] > scores[0]['design'] else "decreasing"
            originality_trend = "increasing" if scores[-1]['originality'] > scores[0]['originality'] else "decreasing"

            f.write(f"- **Total score**: {total_trend}\n")
            f.write(f"- **Design quality**: {design_trend}\n")
            f.write(f"- **Originality**: {originality_trend}\n\n")

        # Final result
        final_score = scores[-1]
        f.write("### Final Result\n\n")

        if final_score['total'] >= 70:
            f.write("✅ **PASS** (≥ 70/100)\n\n")
        else:
            f.write("❌ **FAIL** (< 70/100)\n\n")

        f.write(f"- Total: {final_score['total']}/100\n")
        f.write(f"- Design Quality: {final_score['design']}/40\n")
        f.write(f"- Originality: {final_score['originality']}/40\n\n")

        # Iteration details
        f.write("## Iteration Details\n\n")

        for i in range(1, len(scores) + 1):
            iteration_path = output_path / 'iterations' / f'iteration-{i}-evaluation.md'
            if iteration_path.exists():
                f.write(f"### Iteration {i}\n\n")
                with open(iteration_path, 'r') as ef:
                    content = ef.read()
                    # Extract key sections
                    if '### Key Issues' in content:
                        f.write("#### Key Issues\n\n")
                        issue_start = content.find('### Key Issues')
                        issue_end = content.find('### Improvement Suggestions', issue_start)
                        if issue_end == -1:
                            issue_end = len(content)
                        f.write(content[issue_start:issue_end] + "\n\n")

    print(f"✅ Report generated: {report_path}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python iteration-tracker.py <output_dir>")
        sys.exit(1)

    generate_report(sys.argv[1])
