#!/usr/bin/env python3
"""
Generate visualization charts for iteration progress.
"""

import sys
import json
from pathlib import Path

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

def generate_chart(scores, output_path):
    """Generate HTML chart."""

    if not scores:
        print("❌ No scores to visualize")
        return

    html = f"""<!DOCTYPE html>
<html>
<head>
    <title>Iteration Progress Visualization</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        .chart-container {{
            background: white;
            border-radius: 8px;
            padding: 20px;
            margin: 20px 0;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        .stat-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .stat-value {{
            font-size: 2em;
            font-weight: bold;
            color: #667eea;
        }}
        .stat-label {{
            color: #666;
            margin-top: 5px;
        }}
    </style>
</head>
<body>
    <h1>🎨 Generator-Evaluator Iteration Progress</h1>

    <div class="stats">
        <div class="stat-card">
            <div class="stat-value">{len(scores)}</div>
            <div class="stat-label">Total Iterations</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{scores[-1]['total']}/100</div>
            <div class="stat-label">Final Score</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{scores[-1]['total'] - scores[0]['total']:+d}</div>
            <div class="stat-label">Total Improvement</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{'✅' if scores[-1]['total'] >= 70 else '❌'}</div>
            <div class="stat-label">Passed</div>
        </div>
    </div>

    <div class="chart-container">
        <h2>Total Score Progress</h2>
        <canvas id="totalChart"></canvas>
    </div>

    <div class="chart-container">
        <h2>Dimension Progress</h2>
        <canvas id="dimensionsChart"></canvas>
    </div>

    <script>
        // Data
        const iterations = {json.dumps([s['iteration'] for s in scores])};
        const totalScores = {json.dumps([s['total'] for s in scores])};
        const designScores = {json.dumps([s['design'] for s in scores])};
        const originalityScores = {json.dumps([s['originality'] for s in scores])};

        // Total score chart
        new Chart(document.getElementById('totalChart'), {{
            type: 'line',
            data: {{
                labels: iterations,
                datasets: [{{
                    label: 'Total Score',
                    data: totalScores,
                    borderColor: '#667eea',
                    backgroundColor: 'rgba(102, 126, 234, 0.1)',
                    fill: true,
                    tension: 0.4
                }}, {{
                    label: 'Pass Threshold',
                    data: Array(iterations.length).fill(70),
                    borderColor: '#48bb78',
                    borderDash: [5, 5],
                    fill: false
                }}]
            }},
            options: {{
                responsive: true,
                scales: {{
                    y: {{
                        beginAtZero: true,
                        max: 100
                    }}
                }}
            }}
        }});

        // Dimensions chart
        new Chart(document.getElementById('dimensionsChart'), {{
            type: 'line',
            data: {{
                labels: iterations,
                datasets: [{{
                    label: 'Design Quality (max 40)',
                    data: designScores,
                    borderColor: '#f093fb',
                    backgroundColor: 'rgba(240, 147, 251, 0.1)',
                    fill: true,
                    tension: 0.4
                }}, {{
                    label: 'Originality (max 40)',
                    data: originalityScores,
                    borderColor: '#4facfe',
                    backgroundColor: 'rgba(79, 172, 254, 0.1)',
                    fill: true,
                    tension: 0.4
                }}]
            }},
            options: {{
                responsive: true,
                scales: {{
                    y: {{
                        beginAtZero: true,
                        max: 40
                    }}
                }}
            }}
        }});
    </script>
</body>
</html>"""

    with open(output_path, 'w') as f:
        f.write(html)

    print(f"✅ Visualization chart: {output_path}")
    print(f"🌐 Open in browser: open {output_path}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python visualize-progress.py <output_dir>")
        sys.exit(1)

    output_dir = Path(sys.argv[1])
    csv_path = output_dir / 'scores.csv'

    if not csv_path.exists():
        print("❌ No scores file found")
        sys.exit(1)

    scores = parse_scores(csv_path)
    chart_path = output_dir / 'progress-chart.html'
    generate_chart(scores, chart_path)
