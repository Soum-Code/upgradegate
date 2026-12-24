import json

import numpy as np
import pytest

from upgradegate.cli import deal, main


@pytest.fixture
def run_file(tmp_path):
    def write(name, scores, ids=None):
        rows = [{"id": f"q{i}", "correct": bool(s)} for i, s in zip(ids or range(len(scores)), scores, strict=True)]
        path = tmp_path / name
        path.write_text("\n".join(json.dumps(r) for r in rows))
        return str(path)

    return write


@pytest.mark.parametrize(("right", "code", "word"), [(400, 0, "PASS"), (200, 1, "FAIL"), (380, 2, "UNDECIDED")])
def test_exit_code_and_verdict(run_file, capsys, right, code, word):
    base = run_file("base.jsonl", np.ones(400))
    candidate = run_file("candidate.jsonl", np.arange(400) < right)
    assert main(["gate", "--baseline", base, "--candidate", candidate, "--margin", "0.05"]) == code
    out = capsys.readouterr().out
    assert out.startswith(word) and "only one run" in out


def test_row_order_does_not_change_the_result(run_file, capsys):
    base = run_file("base.jsonl", np.ones(100))
    scores = np.arange(100) % 7 != 0
    a = run_file("a.jsonl", scores)
    b = run_file("b.jsonl", scores[::-1], ids=list(range(100))[::-1])
    outputs = []
    for candidate in (a, b):
        main(["gate", "--baseline", base, "--candidate", candidate, "--margin", "0.05"])
        outputs.append(capsys.readouterr().out)
    assert outputs[0] == outputs[1]


def test_items_are_dealt_across_runs():
    runs = np.array([[0, 1, 2, 3], [10, 11, 12, 13]])
    np.testing.assert_array_equal(deal(runs, np.array([3, 1, 0, 2])), [3, 11, 0, 12])


def test_mismatched_items_are_an_error(run_file, capsys):
    base = run_file("base.jsonl", [1, 1])
    other = run_file("other.jsonl", [1, 1], ids=[5, 6])
    assert main(["gate", "--baseline", base, "--candidate", other, "--margin", "0.05"]) == 3
    assert "same item ids" in capsys.readouterr().err


def test_noise_and_plan(run_file, capsys):
    a, b = run_file("a.jsonl", [1, 0, 1, 1]), run_file("b.jsonl", [1, 1, 1, 1])
    assert main(["noise", a, b]) == 0
    assert "25.00%" in capsys.readouterr().out
    assert main(["plan", "--margin", "0.03", "--disagreement", "0.1"]) == 0
    assert capsys.readouterr().out.strip() == "687"


def test_bad_input_never_looks_like_a_verdict(tmp_path):
    bad = tmp_path / "bad.jsonl"
    bad.write_text('{"id": 1, "correct": null}')
    assert main(["gate", "--margn", "0.05"]) == 3
    assert main(["gate", "--baseline", str(bad), "--candidate", str(bad), "--margin", "0.05"]) == 3
    assert main(["plan", "--margin", "0", "--disagreement", "0.1"]) == 3
    assert main(["--help"]) == 0


def test_wildcards_are_expanded(run_file, tmp_path, capsys):
    run_file("r1.jsonl", [1, 0])
    run_file("r2.jsonl", [1, 1])
    assert main(["noise", str(tmp_path / "r*.jsonl")]) == 0
    assert capsys.readouterr().out.startswith("2 runs of 2 items")
