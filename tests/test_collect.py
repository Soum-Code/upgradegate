import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
import collect
from collect import agent_items, answer, grade, json_types, stop_early

GOLD = [{"play": {"artist": ["Maroon 5"], "minutes": [15], "shuffle": ["", False]}}, {"stop": {}}]


def reply(*calls):
    return "\n".join(f"<tool_call>\n{json.dumps({'name': n, 'arguments': a})}\n</tool_call>" for n, a in calls)


@pytest.mark.parametrize(
    ("text", "ok"),
    [
        (reply(("stop", {}), ("play", {"artist": "maroon-5", "minutes": 15.0})), True),
        (reply(("play", {"artist": "Maroon 5", "minutes": 15, "shuffle": False}), ("stop", {})), True),
        (reply(("play", {"artist": "Maroon 5", "minutes": 15})), False),  # a call is missing
        (reply(("play", {"artist": "Maroon 5", "minutes": 15}), ("stop", {}), ("stop", {})), False),
        (reply(("play", {"artist": "Maroon 5", "minutes": "15"}), ("stop", {})), False),
        (reply(("play", {"artist": "Maroon 5"}), ("stop", {})), False),  # a required argument is missing
        (reply(("play", {"artist": "Maroon 5", "minutes": 15, "volume": 3}), ("stop", {})), False),
        (reply(("play", "Maroon 5"), ("stop", {})), False),
        ("<tool_call>{broken</tool_call>", False),
        ("I cannot do that.", False),
    ],
)
def test_tool_calls(text, ok):
    assert grade("tools", text, GOLD) is ok


def test_nested_arguments():
    gold = [{"book": {"guest": [{"name": ["Ana"], "age": ["", 3]}], "days": [[1, 2]]}}]
    assert grade("tools", reply(("book", {"guest": {"name": "Ana"}, "days": [1, 2]})), gold)
    assert not grade("tools", reply(("book", {"guest": {"name": "Bo"}, "days": [1, 2]})), gold)


def test_schema_types_are_renamed_but_parameters_called_type_are_kept():
    schema = {"type": "dict", "properties": {"type": {"type": "float"}}}
    assert json_types(schema) == {"type": "object", "properties": {"type": {"type": "number"}}}


@pytest.mark.parametrize(("right", "word"), [(True, "PASS"), (False, "FAIL")])
def test_live_run_stops_early_and_matches_the_full_run(tmp_path, monkeypatch, right, word):
    monkeypatch.setattr(collect, "OUT", tmp_path)
    items = [{"id": f"q{i}", "gold": ["1"]} for i in range(300)]
    baseline = tmp_path / "base.jsonl"
    baseline.write_text("\n".join(json.dumps({"id": i["id"], "correct": True}) for i in items))
    early = {"baseline": str(baseline), "margin": 0.05, "chunk": 50}
    result = stop_early("s", "gsm8k", items, early, lambda chunk: [("1" if right else "2", 1)] * len(chunk))
    assert result["answered"] < 300
    assert result["stopped_output"][0].startswith(word)
    assert result["stopped_output"][0] == result["full_output"][0]


PAGES = {
    "Ed Wood (film)": "A film by Tim Burton.",
    "Tim Burton": "Burton was born in Burbank.",
    "Burbank": "A city.",
    "Paris": "A big city.",
}


def play(*turns):
    """Run one agent question against scripted replies. Returns the transcript, its tokens and every chat the model saw."""
    row = {
        "id": "a1",
        "question": "Where was the director of Ed Wood born?",
        "answer": "Burbank",
        "context": {"title": list(PAGES), "sentences": [[text] for text in PAGES.values()]},
    }
    seen, script = [], iter(turns)

    class Tokenizer:
        def apply_chat_template(self, chat, tools, **_):
            assert [t["function"]["name"] for t in tools] == ["search"]
            seen.append([m["content"] for m in chat])
            return ""

    [(text, tokens)] = answer(
        {}, Tokenizer(), lambda prompts, *_: [(next(script), 5)] * len(prompts), agent_items([row]), 9
    )
    return text, tokens, seen


def test_agent_looks_things_up_over_several_turns():
    text, tokens, seen = play(
        reply(("search", {"query": "the film Ed Wood"})),
        reply(("search", {"query": "Tim Burton"}), ("search", {"query": "Tim Burton"})),
        "Answer: He was born in burbank.",
    )
    assert "Tim Burton" not in seen[0][0]  # the question alone does not reveal the pages
    assert seen[1][-1] == "Ed Wood (film)\nA film by Tim Burton."
    assert seen[2][-2] == "Tim Burton\nBurton was born in Burbank."
    assert seen[2][-1].split("\n")[0] in {"Burbank", "Paris"}  # a page is never shown twice
    assert tokens == 15
    assert grade("agent", text, ["Burbank"])


def test_agent_can_recover_from_bad_calls_and_runs_out_of_pages():
    text, _, seen = play(
        "<tool_call>{broken</tool_call>",
        reply(("fly", {"to": "Burbank"})),
        reply(("search", "Ed Wood")),
        reply((["search"], {"query": "Ed Wood"})) + "Answer: a guess before the result",
        reply(*[("search", {"query": "city"})] * 5),
        "Answer: Burbank",
    )
    assert [chat[-1] for chat in seen[1:]] == [
        "Error: the tool call could not be read.",
        "Error: call search with a query.",
        "Error: call search with a query.",
        "Error: call search with a query.",
        "There are no more pages.",
    ]
    assert grade("agent", text, ["Burbank"])


def test_agent_stops_after_eight_replies_or_without_a_call():
    text, tokens, _ = play(*[reply(("search", {"query": "Burbank"}))] * 9)
    assert tokens == 40
    assert not grade("agent", text, ["Burbank"])
    assert not grade("agent", play("It is Burbank.")[0], ["Burbank"])


@pytest.mark.parametrize(
    ("text", "gold", "ok"),
    [
        ("Answer: UB40 has more members.", "UB40", True),
        ("Answer: Paris\n---\nAnswer: Rome", "Paris", False),  # only the last answer counts
        ("Paris", "Paris", False),
        ("**answer:** Paris", "Paris", True),
        ("Answer: It could be any of Paris, Rome, London or Madrid", "Paris", False),
        ("Answer: Yes, both are.", "yes", True),
        ("Answer: There is no difference, so yes", "no", False),
        ("Answer:", "no", False),
    ],
)
def test_agent_answers(text, gold, ok):
    assert grade("agent", text, [gold]) is ok
