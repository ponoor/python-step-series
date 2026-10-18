"""The classes of v1.0.0 are still there: same names, bases, fields, field order and defaults.

``compat/api_v1.0.0.json`` was recorded from the v1.0.0 release (``tools/snapshot_python_api.py`` of the
step-series-support repository). New fields may only be added at the end and must be optional.
"""

import dataclasses
import json
import re
from pathlib import Path

import pytest

from stepseries import commands, responses

SNAPSHOT = json.loads((Path(__file__).parent / "compat" / "api_v1.0.0.json").read_text(encoding="utf-8"))
MODULES = {"commands": commands, "responses": responses}


def type_name(t) -> str:
    """A name for the type that does not depend on the Python version (`X | None` is `Optional[X]`)."""
    if isinstance(t, str):
        name = t
    elif isinstance(t, type):
        name = t.__name__
    else:
        name = str(t)
    name = name.replace("typing.", "").replace("NoneType", "None")
    m = re.fullmatch(r"(.*) \| None", name) or re.fullmatch(r"Union\[(.*), None\]", name)
    return f"Optional[{m.group(1)}]" if m else name


def default_of(f: dataclasses.Field) -> str:
    if f.default is not dataclasses.MISSING:
        return repr(f.default)
    if f.default_factory is not dataclasses.MISSING:
        return "<factory>"
    return "<required>"


CASES = [(mod, name) for mod, classes in SNAPSHOT.items() for name in classes]


def test_snapshot_is_not_empty() -> None:
    assert len(SNAPSHOT["commands"]) == 111
    assert len(SNAPSHOT["responses"]) == 49


@pytest.mark.parametrize("module, name", CASES)
def test_class_is_unchanged(module: str, name: str) -> None:
    old = SNAPSHOT[module][name]
    cls = getattr(MODULES[module], name, None)
    assert cls is not None, f"{module}.{name} was removed"
    assert dataclasses.is_dataclass(cls)
    assert [b.__name__ for b in cls.__bases__] == old["bases"]

    new_fields = dataclasses.fields(cls)
    old_fields = old["fields"]
    assert len(new_fields) >= len(old_fields), f"{name} lost fields"
    for new, o in zip(new_fields, old_fields):
        assert new.name == o["name"], f"{name}: field order or name changed at {o['name']}"
        assert type_name(new.type) == type_name(o["type"]), f"{name}.{o['name']}: type changed"
        assert default_of(new) == o["default"], f"{name}.{o['name']}: default changed"
        assert new.init == o["init"], f"{name}.{o['name']}: init flag changed"
    for extra in new_fields[len(old_fields) :]:
        assert default_of(extra) != "<required>", f"{name}.{extra.name} was added as a required argument"
