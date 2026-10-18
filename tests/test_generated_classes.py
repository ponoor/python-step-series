"""Every command and message class builds / parses from its own fields (commands.py and responses.py are generated)."""

import dataclasses
import inspect

import pytest

from stepseries import commands, responses

COMMANDS = [
    c
    for _, c in inspect.getmembers(commands, inspect.isclass)
    if issubclass(c, (commands.OSCSetCommand, commands.OSCGetCommand))
    and c not in (commands.OSCSetCommand, commands.OSCGetCommand)
]
RESPONSES = [
    c
    for _, c in inspect.getmembers(responses, inspect.isclass)
    if issubclass(c, responses.OSCResponse) and c is not responses.OSCResponse
]


def required(cls):
    return [f for f in dataclasses.fields(cls) if f.init and f.default is dataclasses.MISSING]


def test_counts() -> None:
    assert len(COMMANDS) == 138
    assert len(RESPONSES) == 53


@pytest.mark.parametrize("cls", COMMANDS, ids=lambda c: c.__name__)
def test_command_builds(cls) -> None:
    args = []
    for f in required(cls):
        args.append(True if f.type is bool else 2.5 if f.type is float else "abc" if f.type is str else 1)
    builder = cls(*args)
    message = builder.build()
    text = builder.stringify()

    assert message.address == cls.address if hasattr(cls, "address") else True
    assert message.address == builder.address
    assert len(message.params) == len(args)
    assert text.split()[0] == builder.address
    assert len(text.split()) == len(args) + 1


@pytest.mark.parametrize("cls", COMMANDS, ids=lambda c: c.__name__)
def test_command_response_class_is_a_response(cls) -> None:
    response_cls = getattr(cls(*[1] * len(required(cls))), "response_cls", None)
    if response_cls is None:
        assert issubclass(cls, commands.OSCSetCommand)
        return
    for r in response_cls if isinstance(response_cls, tuple) else (response_cls,):
        assert issubclass(r, responses.OSCResponse)


@pytest.mark.parametrize("cls", RESPONSES, ids=lambda c: c.__name__)
def test_response_parses(cls) -> None:
    if cls is responses.Version:
        pytest.skip("parsed with a regex, see test_system_settings")
    fields = [f for f in dataclasses.fields(cls) if f.name != "address" and f.init]
    values = []
    for f in fields:
        values.append("2.5" if f.type is float else "abc" if f.type is str else "1")
    address = dataclasses.fields(cls)[0].default
    text = address + " " + " ".join(values)
    message = cls(text)

    assert message.address == address
    for f, raw in zip(fields, values):
        got = getattr(message, f.name)
        assert got == (2.5 if f.type is float else "abc" if f.type is str else 1)
    assert message == cls(*text.split())


def test_error_responses_can_be_raised() -> None:
    for cls in (responses.ErrorCommand, responses.ErrorOSC, responses.ErrorSaveConfig):
        with pytest.raises(cls):
            raise cls(dataclasses.fields(cls)[0].default + " text")


def test_step400_only_commands() -> None:
    assert commands.SetTval in commands.STEP400_ONLY
    assert commands.SetHoldTval in commands.STEP400_ONLY
    assert commands.SetMicrostepMode not in commands.STEP400_ONLY
    assert all(issubclass(c, commands.OSCCommand) for c in commands.STEP400_ONLY)
