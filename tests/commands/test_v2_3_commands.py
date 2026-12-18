"""Ensure the commands and messages changed for firmware 2.3.0 are handled."""

import dataclasses

import pytest

from stepseries import commands, responses


def test_set_low_speed_optimize_threshold_has_a_reply() -> None:
    builder = commands.SetLowSpeedOptimizeThreshold(2, 500.5)
    assert isinstance(builder, commands.OSCSetCommand)
    assert builder.stringify() == "/setLowSpeedOptimizeThreshold 2 500.5"
    assert builder.response_cls is responses.LowSpeedOptimizeThreshold


def test_set_low_speed_optimize_threshold_keeps_the_field_order() -> None:
    names = [f.name for f in dataclasses.fields(commands.SetLowSpeedOptimizeThreshold)]
    assert names[:3] == ["address", "motorID", "lowSpeedOptimizationThreshold"]
    assert names[3] == "response_cls"
    # the arguments are still positional: (motorID, threshold)
    builder = commands.SetLowSpeedOptimizeThreshold(1, 10.0)
    assert builder.build().params == [1, 10.0]


def test_low_speed_optimize_threshold_reply_is_parsed() -> None:
    message = responses.LowSpeedOptimizeThreshold("/lowSpeedOptimizeThreshold 2 500.5 1")
    assert message.motorID == 2
    assert message.lowSpeedOptimizeThreshold == 500.5
    assert message.optimizationEnabled == 1


@pytest.mark.parametrize("motor_id", [1, 255])
def test_argument_out_of_range_is_parsed(motor_id: int) -> None:
    text = f"/error/command ArgumentOutOfRange {motor_id}"
    message = responses.ErrorCommand(text)
    assert message.errorText == "ArgumentOutOfRange"
    assert message.motorID == motor_id
    assert responses.ErrorCommand(*text.split()) == message


def test_argument_out_of_range_without_motor_id() -> None:
    message = responses.ErrorCommand("/error/command ArgumentOutOfRange")
    assert message.errorText == "ArgumentOutOfRange"
    assert message.motorID is None


def test_argument_out_of_range_can_be_raised() -> None:
    with pytest.raises(responses.ErrorCommand) as info:
        raise responses.ErrorCommand("/error/command ArgumentOutOfRange 3")
    assert info.value.errorText == "ArgumentOutOfRange"


def test_wrong_data_type_is_parsed() -> None:
    message = responses.ErrorOSC("/error/osc WrongDataType")
    assert message.errorText == "WrongDataType"


def test_docstrings_describe_the_2_3_0_behavior() -> None:
    assert "ArgumentOutOfRange" in responses.ErrorCommand.__doc__
    assert "WrongDataType" in responses.ErrorOSC.__doc__
    assert "ArgumentOutOfRange" in commands.SetMicrostepMode.__doc__
    assert "wraps around" not in commands.SetOverCurrentThreshold.__doc__
    assert "No reply is sent" not in commands.SetLowSpeedOptimizeThreshold.__doc__
