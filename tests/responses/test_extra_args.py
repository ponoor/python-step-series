#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Responses made from the OSC arguments as received, and arguments after the last field.

The device hands the arguments of a message to ``OSCResponse._from_osc_args`` as python-osc gives
them (``int``, ``float``, ``str``, ``True`` / ``False``). These tests check that:

- every example message of the tests gives the same fields as the string ``cls("/address a b")``
  (what the device did before 1.2.0);
- arguments after the last field are kept in ``extra_args`` and do not change the fields;
- with fewer arguments the defaults are used, and a missing field without one is a ``ParseError``;
- a string argument with spaces stays in its field.
"""

import ast
import copy
import dataclasses
import pickle
import re
from pathlib import Path
from typing import Any, List, Tuple, Type

import pytest

from stepseries import responses
from stepseries.exceptions import ParseError
from stepseries.step400 import STEP400

RESPONSE_CLASSES = {c.address: c for c in responses.OSCResponse.__subclasses__()}

VERSION_STRING = "STEP400 2.3.0 Dec  9 2026 12:34:56"


def _has_re(cls: Type[responses.OSCResponse]) -> bool:
    return any(f.name.endswith("_re") for f in dataclasses.fields(cls))


def _arg_fields(cls: Type[responses.OSCResponse]) -> List[dataclasses.Field]:
    return [f for f in dataclasses.fields(cls) if f.init and f.name != "address"]


def _value_fields(cls: Type[responses.OSCResponse]) -> List[str]:
    return [
        f.name
        for f in dataclasses.fields(cls)
        if f.name != "address" and not f.name.endswith("_re")
    ]


def _is_str(f: dataclasses.Field) -> bool:
    return f.type in (str, "str")


def _example_messages() -> List[str]:
    """The messages the other tests use, and one with every field for each class."""
    found = set()
    here = Path(__file__).resolve()
    for path in Path(__file__).resolve().parents[1].rglob("*.py"):
        if path == here:
            continue
        for literal in re.findall(r'"(/[A-Za-z_/]+(?: [^"{}]*)?)"', path.read_text("utf-8")):
            if literal.split(" ")[0] in RESPONSE_CLASSES and " " in literal:
                found.add(literal)
    # The values of T / F as python-osc gives them, as in test_v2_2_responses.py
    for tag in ("True", "False"):
        found.update(
            {
                f"/uvlo 2 {tag}",
                f"/busy 1 {tag}",
                f"/lowSpeedOptimizeThreshold 1 20.5 {tag}",
                f"/prohibitMotionOnHomeSw 1 {tag}",
            }
        )
    found.update(_full_message(cls) for cls in RESPONSE_CLASSES.values())
    return sorted(found)


def _full_value(f: dataclasses.Field, i: int) -> str:
    if _is_str(f):
        return f"Text{i}"
    if f.type in (float, "float"):
        return f"{i}.5"
    return str(i)


def _full_message(cls: Type[responses.OSCResponse]) -> str:
    """A message with every field, as the string the device made before 1.2.0."""
    if _has_re(cls):
        return f"{cls.address} {VERSION_STRING}"
    values = [_full_value(f, i + 1) for i, f in enumerate(_arg_fields(cls))]
    return " ".join([cls.address] + values)


def _osc_args(cls: Type[responses.OSCResponse], message: str) -> Tuple[Any, ...]:
    """The arguments the firmware sends for a message, with their OSC types."""
    rest = message[len(cls.address) + 1 :]
    if _has_re(cls):
        # The firmware sends /version as one string
        return (rest,)
    words = rest.split()
    arg_fields = _arg_fields(cls)
    if len(words) > len(arg_fields) and _is_str(arg_fields[-1]):
        keep = len(arg_fields) - 1
        words = words[:keep] + [" ".join(words[keep:])]
    args = []
    for f, word in zip(arg_fields, words):
        if _is_str(f):
            args.append(word)
        else:
            args.append(ast.literal_eval(word))
    return tuple(args)


def _values(resp: responses.OSCResponse) -> List[Tuple[str, type, Any]]:
    # The type too: True == 1, but they are not the same result
    return [(n, type(getattr(resp, n)), getattr(resp, n)) for n in _value_fields(type(resp))]


class _Received:
    """A STEP400 that is not connected: what its callbacks receive."""

    def __init__(self) -> None:
        self.device = object.__new__(STEP400)
        self.device._boards_to_n_motors = {"STEP400": 4, "STEP800": 8}
        self.device._get_request = None
        self.device._get_with_callback = True
        self.device._is_closed = True
        self.device._is_multiple_response = False
        self.device._multiple_responses = list()
        self.received: List[Any] = []
        self.device._registered_callbacks = {None: [self.received.append]}

    def __call__(self, address: str, *osc_args: Any) -> Any:
        self.received.clear()
        self.device._handle_incoming_message(address, *osc_args)
        assert len(self.received) == 1
        return self.received[0]


EXAMPLES = _example_messages()
FULL_EXAMPLES = sorted(_full_message(cls) for cls in RESPONSE_CLASSES.values())


def test_every_class_has_an_example() -> None:
    addresses = {m.split(" ")[0] for m in EXAMPLES}
    assert addresses == set(RESPONSE_CLASSES)


@pytest.mark.parametrize("message", EXAMPLES)
def test_same_fields_as_the_string(message: str) -> None:
    cls = RESPONSE_CLASSES[message.split(" ")[0]]
    from_string = cls(message)
    osc_args = _osc_args(cls, message)

    from_args = cls._from_osc_args(osc_args)
    assert from_args == from_string
    assert _values(from_args) == _values(from_string)
    assert from_args.extra_args == () == from_string.extra_args

    received = _Received()(cls.address, *osc_args)
    assert type(received) is cls
    assert _values(received) == _values(from_string)
    assert received.extra_args == ()


@pytest.mark.parametrize("message", FULL_EXAMPLES)
@pytest.mark.parametrize("added", [(7,), (7, "newText"), (1.5, True)])
def test_arguments_after_the_last_field(message: str, added: Tuple[Any, ...]) -> None:
    cls = RESPONSE_CLASSES[message.split(" ")[0]]
    osc_args = _osc_args(cls, message)
    without = cls._from_osc_args(osc_args)

    with_extra = cls._from_osc_args(osc_args + added)
    assert _values(with_extra) == _values(without)
    assert with_extra.extra_args == added

    received = _Received()(cls.address, *(osc_args + added))
    assert type(received) is cls
    assert _values(received) == _values(without)
    assert received.extra_args == added


@pytest.mark.parametrize("message", FULL_EXAMPLES)
def test_arguments_after_the_last_field_in_a_string(message: str) -> None:
    cls = RESPONSE_CLASSES[message.split(" ")[0]]
    without = cls(message)
    with_extra = cls(message + " 7 newText")
    last = _arg_fields(cls)[-1] if _arg_fields(cls) else None
    if _has_re(cls) or (last is not None and _is_str(last)):
        # A string cannot tell the arguments from the spaces of a string argument:
        # the words are joined to the last string field
        assert with_extra.extra_args == ()
        changed = [v for v, w in zip(_values(with_extra), _values(without)) if v != w]
        assert len(changed) == 1
        assert changed[0][2].endswith(" 7 newText")
    else:
        assert _values(with_extra) == _values(without)
        assert with_extra.extra_args == (7, "newText")
        # The same with the words given separately
        assert cls(*(message + " 7 newText").split()).extra_args == (7, "newText")


def test_positional_arguments_after_the_last_field() -> None:
    message = responses.Booted("/booted", 3, 5, 7)
    assert (message.deviceID, message.resetCause, message.extra_args) == (3, 5, (7,))


def test_optional_fields_are_filled_before_extra_args() -> None:
    # Firmware 2.1.0 sent /booted with the device ID only; the next argument is resetCause
    message = responses.Booted._from_osc_args((3, 5))
    assert (message.resetCause, message.extra_args) == (5, ())
    message = responses.PositionList._from_osc_args((1, 2, 3, 4, 5, 6, 7, 8, 9))
    assert (message.position8, message.extra_args) == (8, (9,))


@pytest.mark.parametrize("message", FULL_EXAMPLES)
def test_fewer_arguments(message: str) -> None:
    cls = RESPONSE_CLASSES[message.split(" ")[0]]
    osc_args = _osc_args(cls, message)
    arg_fields = _arg_fields(cls)
    for n in range(len(osc_args)):
        missing = arg_fields[n:] if not _has_re(cls) else []
        received = _Received()(cls.address, *osc_args[:n])
        if all(f.default is not dataclasses.MISSING for f in missing) and not _has_re(cls):
            assert type(received) is cls
            for f in missing:
                assert getattr(received, f.name) == f.default
        else:
            assert type(received) is ParseError
            assert str(received) == "parsing failed to deconstruct response"
            with pytest.raises(TypeError):
                cls._from_osc_args(osc_args[:n])


@pytest.mark.parametrize(
    "address, osc_args, field, value",
    [
        ("/error/saveConfig", ("SD open failed",), "errorText", "SD open failed"),
        (
            "/saveConfig",
            ("Saved to SD. Reboot to apply.",),
            "message",
            "Saved to SD. Reboot to apply.",
        ),
        ("/configName", ("my config", 1, 1, 1, "MY CONFIG.JSN"), "configName", "my config"),
        ("/configName", ("my config", 1, 1, 1, "MY CONFIG.JSN"), "configFilename", "MY CONFIG.JSN"),
        ("/configName", ("my config", 1, 1, 1, "MY CONFIG.JSN"), "configFileParseSucceeded", 1),
        ("/error/command", ("Some error", 3), "errorText", "Some error"),
        ("/error/command", ("Some error", 3), "motorID", 3),
        ("/version", (VERSION_STRING,), "compile_date", "Dec  9 2026 12:34:56"),
    ],
)
def test_string_argument_with_spaces(
    address: str, osc_args: Tuple[Any, ...], field: str, value: Any
) -> None:
    received = _Received()(address, *osc_args)
    assert type(received) is RESPONSE_CLASSES[address]
    assert getattr(received, field) == value
    assert received.extra_args == ()


def test_unknown_address_is_still_a_parse_error() -> None:
    received = _Received()("/notAResponse", 1, 2)
    assert type(received) is ParseError
    assert str(received) == "no response object matched this message"
    assert received.response == "/notAResponse 1 2"


def test_extra_args_is_not_a_field() -> None:
    for cls in RESPONSE_CLASSES.values():
        assert "extra_args" not in [f.name for f in dataclasses.fields(cls)]
    assert responses.Busy("/busy 1 0") == responses.Busy._from_osc_args((1, 0, 9))


@pytest.mark.parametrize(
    "address, osc_args",
    [
        ("/error/command", ("ArgumentOutOfRange", 255)),
        ("/error/command", ("HomeSwActivating",)),
        ("/error/osc", ("WrongDataType",)),
        ("/error/saveConfig", ("No SD card",)),
        ("/error/command", ("ArgumentOutOfRange", 1, 7)),
    ],
)
def test_received_errors_keep_their_message(address: str, osc_args: Tuple[Any, ...]) -> None:
    # The exception's message is the message as a string, as before 1.2.0
    raw = address + " " + " ".join(str(x) for x in osc_args)
    received = _Received()(address, *osc_args)
    assert received.args == (raw,)
    assert str(received) == raw
    for copied in (
        pickle.loads(pickle.dumps(received)),
        copy.copy(received),
        copy.deepcopy(received),
    ):
        assert type(copied) is type(received)
        assert _values(copied) == _values(received)
        assert str(copied) == raw
