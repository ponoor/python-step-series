"""Ensure the messages added or changed for firmware 2.2.0 are parsed."""


import pytest

from stepseries import responses


def test_booted_with_and_without_reset_cause() -> None:
    old = responses.Booted("/booted 3")
    assert old.deviceID == 3
    assert old.resetCause is None

    new = responses.Booted("/booted 3 5")
    assert (new.deviceID, new.resetCause) == (3, 5)
    assert responses.Booted(*"/booted 3 5".split()) == new
    assert responses.Booted("/booted", 3, 5) == new
    assert responses.Booted("/booted", 3) == old


def test_brake_status() -> None:
    message = responses.BrakeStatus("/brakeStatus 2 1")
    assert (message.motorID, message.state) == (2, 1)
    assert responses.BrakeStatus(*"/brakeStatus 2 1".split()) == message


def test_status_list() -> None:
    message = responses.StatusList("/statusList 1 2 3 4 5 6 7 8")
    assert [getattr(message, f"status{i}") for i in range(1, 9)] == list(range(1, 9))
    four = responses.StatusList("/statusList 1 2 3 4")
    assert four.status4 == 4
    assert four.status5 is None


def test_speed_profile_raw() -> None:
    message = responses.SpeedProfileRaw("/speedProfileRaw 1 100 200 300")
    assert (message.motorID, message.acc, message.dec, message.maxSpeed) == (1, 100, 200, 300)


def test_save_config_messages_with_spaces() -> None:
    ok = responses.SaveConfig("/saveConfig Saved to SD. Reboot to apply.")
    assert ok.message == "Saved to SD. Reboot to apply."
    failed = responses.ErrorSaveConfig("/error/saveConfig SD open failed")
    assert failed.errorText == "SD open failed"
    with pytest.raises(responses.ErrorSaveConfig):
        raise failed
    assert responses.ErrorSaveConfig("/error/saveConfig No SD card").errorText == "No SD card"


def test_config_name_with_file_name() -> None:
    old = responses.ConfigName("/configName name 1 1 1")
    assert old.configFilename is None
    new = responses.ConfigName("/configName name 1 1 1 CONFIG.JSN")
    assert new.configFilename == "CONFIG.JSN"


@pytest.mark.parametrize("tag, expected", [("1", 1), ("0", 0), ("True", 1), ("False", 0)])
def test_boolean_messages_accept_integers_and_booleans(tag: str, expected: int) -> None:
    # Firmware before 2.2.0 sent the type tags T / F (python-osc gives True / False); 2.2.0 sends 0 / 1
    assert responses.Uvlo(f"/uvlo 2 {tag}").state == expected
    message = responses.LowSpeedOptimizeThreshold(f"/lowSpeedOptimizeThreshold 1 20.5 {tag}")
    assert message.optimizationEnabled == expected
    assert message.lowSpeedOptimizeThreshold == 20.5
    assert responses.Busy(f"/busy 1 {tag}").state == expected
    assert responses.ProhibitMotionOnHomeSw(f"/prohibitMotionOnHomeSw 1 {tag}").enable == expected


@pytest.mark.parametrize(
    "text",
    [
        "MissingArgument",
        "WrongDataType",
        "oscSyntaxError",
        "messageNotMatch",
    ],
)
def test_error_osc_texts(text: str) -> None:
    message = responses.ErrorOSC(f"/error/osc {text}")
    assert message.errorText == text
    assert message.motorID is None


@pytest.mark.parametrize(
    "text",
    [
        "BrakeReleaseFailed",
        "BrakeEngagedOnHiZ",
        "ServoModeCancelledOnHiZ",
        "MotorNotHiZ",
        "MotorNotStopped",
        "BrakeEngaged",
        "HomeSwActivating",
    ],
)
def test_error_command_texts(text: str) -> None:
    message = responses.ErrorCommand(f"/error/command {text} 3")
    assert (message.errorText, message.motorID) == (text, 3)
    assert responses.ErrorCommand(f"/error/command {text}").motorID is None
