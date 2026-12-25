"""Draw results/changes.svg, the README chart, from the two benchmark files: python scripts/chart.py"""

import json
from pathlib import Path

RESULTS = Path(__file__).parent.parent / "results"
MODELS = {"1.5B": "benchmark.json", "7B": "benchmark-7b.json"}
TASKS = {"gsm8k": "GSM8K (maths)", "squad": "SQuAD (reading)", "tools": "Tool calls"}
# setup: (name, row label for each model)
CHANGES = {
    "vllm-int8": ("8-bit weights (GPTQ)", {"1.5B": "1.5B", "7B": "7B"}),
    "vllm-awq4": ("4-bit weights (AWQ)", {"1.5B": "1.5B", "7B": "7B"}),
    "vllm-penalty": ("Repetition penalty on", {"1.5B": "1.5B (penalty 1.1)", "7B": "7B (penalty 1.05)"}),
}
LOW, HIGH = -9, 2  # points shown on every panel
WIDTH, LEFT, PANEL, GAP = 830, 172, 206, 14
TOP, ROW, HEADING = 104, 38, 24
# The card has its own background, so the text stays readable even if the page and the system theme differ.
STYLE = """
svg { --card: #ffffff; --ink: #191919; --soft: #666666; --zero: #c2c2c2; --pass: #257de0; --fail: #ec4647 }
@media (prefers-color-scheme: dark) {
  svg { --card: #191919; --ink: #efefef; --soft: #9c9c9c; --zero: #5a5a5a; --pass: #338ced; --fail: #eb6263 }
}
text { font: 12px system-ui, -apple-system, "Segoe UI", sans-serif; fill: var(--ink) }
.title { font-size: 16px; font-weight: 600 } .bold { font-weight: 600 } .soft { fill: var(--soft) }
.mid { text-anchor: middle } .value { paint-order: stroke; stroke: var(--card); stroke-width: 5px }
.card { fill: var(--card) } .zero { stroke: var(--zero) }
.limit { stroke: var(--ink); stroke-width: 1.5; stroke-dasharray: 5 3 }
.PASS { --mark: var(--pass) } .FAIL { --mark: var(--fail) } .UNDECIDED { --mark: var(--soft) }
.range { stroke: var(--mark); stroke-width: 2 }
.dot { fill: var(--mark) }
.UNDECIDED .dot { fill: var(--card); stroke: var(--mark); stroke-width: 2 }
"""


def load() -> dict[str, dict]:
    return {model: json.loads((RESULTS / name).read_text(encoding="utf-8")) for model, name in MODELS.items()}


def points(value: float) -> str:
    text = f"{value:+.1f}".replace("-", "\N{MINUS SIGN}")
    return "0.0" if text[1:] == "0.0" else text


def text(x: float, y: float, words: str, style: str = "") -> str:
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{style}">{words}</text>'


def line(x1: float, y1: float, x2: float, y2: float, style: str) -> str:
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{style}"/>'


def dot(x: float, y: float, verdict: str) -> str:
    """Filled circle for PASS, filled square for FAIL, hollow circle for UNDECIDED."""
    if verdict == "FAIL":
        return f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" class="dot"/>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" class="dot"/>'


def chart(results: dict[str, dict]) -> str:
    """The SVG for the parsed benchmark file of each model."""
    margins = {result["settings"]["margin"] for result in results.values()}
    if len(margins) != 1:
        raise ValueError(f"the benchmark files use different limits: {margins}")
    limit = -100 * margins.pop()
    found = {(model, c["setup"], c["task"]): c for model, result in results.items() for c in result["comparisons"]}
    bottom = TOP + len(CHANGES) * (HEADING + len(results) * ROW)
    height = bottom + 62

    def x_of(panel: int, value: float) -> float:
        if not LOW <= value <= HIGH:
            raise ValueError(f"{value:.1f} points is outside the axis, {LOW} to {HIGH}")
        return LEFT + panel * (PANEL + GAP) + (value - LOW) / (HIGH - LOW) * PANEL

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}">',
        "<title>Accuracy change in points, with 95% intervals, for each serving change</title>",
        f"<style>{STYLE}</style>",
        f'<rect width="{WIDTH}" height="{height}" rx="6" class="card"/>',
        text(16, 28, "Accuracy change against 16-bit weights, in points", "title"),
    ]
    legend = {"PASS": "loss is below the limit", "FAIL": "loss is above the limit", "UNDECIDED": "not shown either way"}
    for x, (verdict, meaning) in zip((16, 218, 420), legend.items(), strict=True):
        mark = line(x, 48, x + 24, 48, "range") + dot(x + 12, 48, verdict)
        out.append(f'<g class="{verdict}">{mark}</g>')
        out.append(text(x + 31, 52, f'<tspan class="bold">{verdict}</tspan> {meaning}'))
    for panel, task in enumerate(TASKS.values()):
        out.append(text(x_of(panel, LOW), 84, task, "bold"))
        out.append(line(x_of(panel, 0), TOP - 8, x_of(panel, 0), bottom, "zero"))
        out.append(text(x_of(panel, 0), bottom + 16, "0", "soft mid"))
        out.append(line(x_of(panel, limit), TOP - 8, x_of(panel, limit), bottom, "limit"))
        out.append(text(x_of(panel, limit), bottom + 16, f"\N{MINUS SIGN}{-limit:g} limit", "bold mid"))
    y = TOP
    for setup, (name, rows) in CHANGES.items():
        out.append(text(16, y + 10, name, "bold"))
        y += HEADING
        for model in results:
            out.append(text(28, y + 20, rows[model], "soft"))
            for panel, task in enumerate(TASKS):
                c = found[model, setup, task]
                change, low, high = (100 * v for v in (c["change"], *c["change_95"]))
                verdict, x = c["gate"]["verdict"], x_of(panel, change)
                out.append(f'<g class="{verdict}">')
                out.append(line(x_of(panel, low), y + 16, x_of(panel, high), y + 16, "range"))
                out.append(f"{dot(x, y + 16, verdict)}</g>")
                out.append(text(x, y + 4, f"{points(change)} {verdict}", "value mid"))
            y += ROW
    note = "Lines are 95% intervals; the shortest barely show past the dot. Verdicts come from the gate, not the lines."
    out += [text(16, bottom + 44, note, "soft"), "</svg>"]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (RESULTS / "changes.svg").write_text(chart(load()), encoding="utf-8", newline="\n")
