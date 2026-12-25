import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
import chart


def test_committed_chart_matches_the_results():
    drawn = (chart.RESULTS / "changes.svg").read_text(encoding="utf-8")
    assert drawn == chart.chart(chart.load()), "run python scripts/chart.py"
