import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from collect import grade, json_types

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
