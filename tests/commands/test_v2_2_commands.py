"""Ensure the commands added for firmware 2.2.0 build properly."""


from stepseries import commands, responses


def test_save_config() -> None:
    builder = commands.SaveConfig()
    assert isinstance(builder, commands.OSCGetCommand)
    assert builder.build().address == "/saveConfig"
    assert builder.stringify() == "/saveConfig"
    assert builder.response_cls == (responses.SaveConfig, responses.ErrorSaveConfig)


def test_set_config_name() -> None:
    builder = commands.SetConfigName("my config")
    assert builder.build().params == ["my config"]
    assert builder.stringify() == "/setConfigName my config"


def test_get_brake_status() -> None:
    builder = commands.GetBrakeStatus(2)
    assert isinstance(builder, commands.OSCGetCommand)
    assert builder.build().params == [2]
    assert builder.stringify() == "/getBrakeStatus 2"
    assert builder.response_cls is responses.BrakeStatus


def test_get_status_list() -> None:
    builder = commands.GetStatusList()
    assert isinstance(builder, commands.OSCGetCommand)
    assert builder.stringify() == "/getStatusList"
    assert builder.response_cls is responses.StatusList


def test_get_speed_profile_raw() -> None:
    builder = commands.GetSpeedProfileRaw(255)
    assert builder.stringify() == "/getSpeedProfileRaw 255"
    assert builder.response_cls is responses.SpeedProfileRaw


def test_raw_speed_commands() -> None:
    assert commands.SetSpeedProfileRaw(1, 100, 200, 300).stringify() == "/setSpeedProfileRaw 1 100 200 300"
    assert commands.SetAccRaw(1, 100).stringify() == "/setAccRaw 1 100"
    assert commands.SetDecRaw(1, 100).stringify() == "/setDecRaw 1 100"
    assert commands.SetMaxSpeedRaw(1, 100).stringify() == "/setMaxSpeedRaw 1 100"
    assert commands.SetMinSpeedRaw(1, 100).stringify() == "/setMinSpeedRaw 1 100"
    assert commands.SetFullstepSpeedRaw(1, 100).stringify() == "/setFullstepSpeedRaw 1 100"
    assert commands.RunRaw(1, -100).stringify() == "/runRaw 1 -100"


def test_kval_and_tval_single_commands() -> None:
    assert commands.SetHoldKval(1, 10).stringify() == "/setHoldKval 1 10"
    assert commands.SetRunKval(1, 10).stringify() == "/setRunKval 1 10"
    assert commands.SetAccKval(1, 10).stringify() == "/setAccKval 1 10"
    assert commands.SetDecKval(1, 10).stringify() == "/setDecKval 1 10"
    assert commands.SetHoldTval(1, 10).stringify() == "/setHoldTval 1 10"
    assert commands.SetDecTval(1, 10).stringify() == "/setDecTval 1 10"


def test_combine_commands() -> None:
    assert commands.CombineRun(1, 2, 500.5).build().params == [1, 2, 500.5]
    assert commands.CombineGoTo(1, 2, -100).stringify() == "/combine/goTo 1 2 -100"
    assert commands.CombineSoftStop(1, 2).stringify() == "/combine/softStop 1 2"
    assert commands.CombineHardStop(1, 2).stringify() == "/combine/hardStop 1 2"
    assert commands.CombineSoftHiZ(1, 2).stringify() == "/combine/softHiZ 1 2"
    assert commands.CombineHardHiZ(1, 2).stringify() == "/combine/hardHiZ 1 2"


def test_target_position_list_skips_missing_positions() -> None:
    builder = commands.SetTargetPositionList(1, 2, 3, 4)
    assert builder.build().params == [1, 2, 3, 4]
    assert builder.stringify() == "/setTargetPositionList 1 2 3 4"
    assert commands.SetTargetPositionList(1, 2, 3, 4, 5, 6, 7, 8).build().params == list(range(1, 9))


def test_existing_names_still_work() -> None:
    # SetTval names its last field setDecTVAL since v1.0.0
    assert commands.SetTval(1, 1, 2, 3, 4).stringify() == "/setTval 1 1 2 3 4"
    assert commands.SetTval(1, 1, 2, 3, setDecTVAL=4).setDecTVAL == 4
