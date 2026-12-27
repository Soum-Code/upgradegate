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


def test_unusual_line_breaks_inside_an_answer(tmp_path):
    for name in ("base.jsonl", "candidate.jsonl"):
        rows = [{"id": i, "correct": True, "text": "a\u2028b\x85c"} for i in range(200)]
        lines = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows)
        (tmp_path / name).write_text(lines, encoding="utf-8")
    base, candidate = str(tmp_path / "base.jsonl"), str(tmp_path / "candidate.jsonl")
    assert main(["gate", "--baseline", base, "--candidate", candidate, "--margin", "0.05"]) == 0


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
    assert "differ from the baseline" in capsys.readouterr().err


def test_unfinished_candidate_runs(run_file, capsys):
    """Two candidate runs, answered in the printed order, stop at the same item as the finished files."""
    base = run_file("base.jsonl", np.ones(400))
    good = np.arange(400) % 50 != 0

    def check(places):
        files = []
        for run in (1, 2):
            ids = [int(p["id"][1:]) for p in places if p["run"] == run]
            files.append(run_file(f"c{run}.jsonl", good[ids], ids=ids))
        code = main(["gate", "--baseline", base, "--candidate", *files, "--margin", "0.05"])
        return code, capsys.readouterr()

    assert main(["order", "--baseline", base, "--runs", "2"]) == 0
    places = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
    everything = [{"id": f"q{i}", "run": run} for i in range(400) for run in (1, 2)]
    code, finished = check(everything)
    used = int(finished.out.split()[2])
    assert code == 0 and used < 399 and "unfinished" not in finished.out
    code, early = check(places[: used - 1])
    assert code == 2 and "unfinished" in early.out
    code, enough = check(places[:used])
    assert code == 0 and enough.out.splitlines()[0] == finished.out.splitlines()[0]
    code, gap = check(places[2:])
    assert code == 3 and "test order" in gap.err


def test_ten_runs_are_read_in_number_order(run_file, tmp_path, capsys):
    base = run_file("base.jsonl", np.ones(300))
    assert main(["order", "--baseline", base, "--runs", "10"]) == 0
    places = [json.loads(line) for line in capsys.readouterr().out.splitlines()][:200]
    for run in range(1, 11):
        ids = [int(p["id"][1:]) for p in places if p["run"] == run]
        run_file(f"c{run}.jsonl", np.ones(len(ids)), ids=ids)
    assert main(["gate", "--baseline", base, "--candidate", str(tmp_path / "c*.jsonl"), "--margin", "0.05"]) == 0


def test_comparing_a_setup_with_itself_is_an_error(run_file, tmp_path, capsys):
    a = run_file("a.jsonl", np.ones(200))
    assert main(["gate", "--baseline", a, "--candidate", str(tmp_path / "*.jsonl"), "--margin", "0.05"]) == 3
    assert "baseline and candidate" in capsys.readouterr().err


def test_same_file_twice_is_an_error(run_file, capsys):
    a = run_file("a.jsonl", [1, 1])
    assert main(["gate", "--baseline", a, a, "--candidate", a, "--margin", "0.05"]) == 3
    assert "twice" in capsys.readouterr().err


def test_noise_and_plan(run_file, capsys):
    a, b = run_file("a.jsonl", [1, 0, 1, 1]), run_file("b.jsonl", [1, 1, 1, 1])
    assert main(["noise", a, b]) == 0
    assert "25.00%" in capsys.readouterr().out
    assert main(["plan", "--margin", "0.1", "--disagreement", "0.1"]) == 0
    assert 60 < int(capsys.readouterr().out.split()[1]) < 200


def test_bad_input_never_looks_like_a_verdict(tmp_path):
    bad = tmp_path / "bad.jsonl"
    bad.write_text('{"id": 1, "correct": null}')
    assert main(["gate", "--margn", "0.05"]) == 3
    assert main(["gate", "--baseline", str(bad), "--candidate", str(bad), "--margin", "0.05"]) == 3
    assert main(["plan", "--margin", "0", "--disagreement", "0.1"]) == 3
    assert main(["plan", "--margin", "0.05", "--disagreement", "0.1", "--expected-loss", "0.05"]) == 3
    assert main(["--help"]) == 0


def test_wildcards_are_expanded(run_file, tmp_path, capsys):
    run_file("r1.jsonl", [1, 0])
    run_file("r2.jsonl", [1, 1])
    assert main(["noise", str(tmp_path / "r*.jsonl")]) == 0
    assert capsys.readouterr().out.startswith("2 runs of 2 items")


def test_brackets_in_a_file_name_do_not_select_another_file(run_file):
    base, _ = run_file("base.jsonl", np.ones(400)), run_file("run1.jsonl", np.ones(400))
    wrong = run_file("run[1].jsonl", np.zeros(400))
    assert main(["gate", "--baseline", base, "--candidate", wrong, "--margin", "0.05"]) == 1
