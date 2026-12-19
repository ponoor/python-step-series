"""Prose of the docstrings of v1.0.0 that spec/osc-commands.yaml does not say.

tools/gen_python.py (step-series-support) appends these paragraphs to the text it takes from the YAML.
Edit this file by hand; commands.py and responses.py are generated.
"""

DOCSTRINGS = {
    "commands.EnableElectromagnetBrake": {
        "class": [
            (
                "Not to be confused with :py:class:`stepseries.commands.Activate`\n"
                "which activates or deactivates the brake."
            ),
        ],
    },
    "commands.EnableHomeSwReport": {
        "class": [
            "Also see :py:class:`stepseries.commands.EnableSwEventReport`.",
        ],
    },
    "commands.EnableLimitSwReport": {
        "class": [
            "``STEP400 Only``",
        ],
    },
    "commands.EnableMotorStatusReport": {
        "class": [
            (
                "The reports are sent when the motor changes its current op like\n"
                "acceleration, constant speed, deceleration or stopping."
            ),
        ],
    },
    "commands.EnableThermalStatusReport": {
        "class": [
            (
                "Thermal status events are sent whenever the motor driver exceeds\n"
                "certain temperature thresholds. Note that these thresholds are\n"
                "different between the STEP400 and STEP800."
            ),
            (
                "Two thresholds will automatically shut down the driver or device\n"
                "when crossed and the corresponding motor(s) will be placed into a\n"
                "HiZ state with or without notification. It is HIGHLY recommended to\n"
                "put the included heatsinks on each motor driver chip to avoid\n"
                "hitting these thermal thresholds."
            ),
        ],
    },
    "commands.GetAdcVal": {
        "class": [
            (
                "``ADC_OUT`` stores the 5-bit AD-converted voltage reading from the\n"
                "ADC pin on the motor driver chip. In the STEP400, this pin is pulled\n"
                "up with a 10kΩ resistor wired directly to the LIMITSW connector. In\n"
                "the STEP800, this pin is tied to GND and will always be 0V."
            ),
            (
                ".. note:: This command is only meant for debugging purposes. Most\n"
                "    users should avoid this command."
            ),
        ],
    },
    "commands.GetConfigRegister": {
        "class": [
            (
                ".. note:: This command is only meant for debugging purposes. Most\n"
                "    users should avoid this command."
            ),
        ],
    },
    "commands.GetDecayModeParam": {
        "class": [
            "``STEP400 Only``",
        ],
    },
    "commands.GetLimitSw": {
        "class": [
            "``STEP400 Only``",
        ],
    },
    "commands.GetLimitSwMode": {
        "class": [
            "``STEP400 Only``",
        ],
    },
    "commands.GetProhibitMotionOnLimitSw": {
        "class": [
            "``STEP400 Only``",
        ],
    },
    "commands.GetStatus": {
        "class": [
            (
                ".. note:: This command is only meant for debugging purposes. Most\n"
                "    users should avoid this command."
            ),
        ],
    },
    "commands.GetTval": {
        "class": [
            "``STEP400 Only``",
        ],
    },
    "commands.GetTval_mA": {
        "class": [
            "``STEP400 Only``",
        ],
    },
    "commands.GoTo": {
        "class": [
            (
                "-2097152 and 2097151 are next to each other in the driver chip, like\n"
                "how 0 and 360 are on a circle. This means if you specify 2097000 and\n"
                "the motor is currently at -2097000, then the motor will move to\n"
                "-2097152, then 2097151, and finally 2097000."
            ),
            (
                "Alternatively, :py:class:`stepseries.commands.GoToDir` can be used\n"
                "to specific the direction in addition to the position."
            ),
        ],
    },
    "commands.GoToDir": {
        "class": [
            (
                "-2097152 and 2097151 are next to each other in the driver chip, like\n"
                "how 0 and 360 are on a circle. As an example, if you specify\n"
                "2097000, True (forward) and the motor is currently at -2097000, then\n"
                "the motor will move to -2000000, then 0, and finally 2097000."
            ),
            (
                "Alternatively, :py:class:`stepseries.commands.GoTo` will\n"
                "automatically determine the shortest route (around that 'circle')."
            ),
        ],
        "fields": {
            "DIR": [
                "True for forward, False for backward.",
            ],
        },
    },
    "commands.GoUntil": {
        "class": [
            (
                "The timeout for this command can be set using\n"
                ":py:class:`stepseries.commands.SetGoUntilTimeout`."
            ),
            (
                "This command is not influenced by\n"
                ":py:class:`stepseries.commands.SetHomingSpeed` or\n"
                ":py:class:`stepseries.commands.SetHomingDirection`."
            ),
        ],
        "fields": {
            "ACT": [
                (
                    "+-------+-----------------------------------------------------------+\n"
                    "|0      |Reset the ABS_POS register                                 |\n"
                    "+-------+-----------------------------------------------------------+\n"
                    "|1      |Copy the value of the ABS_POS register to the MARK register|\n"
                    "+-------+-----------------------------------------------------------+"
                ),
            ],
        },
    },
    "commands.OSCCommand": {
        "class": [
            "An abstract class meant to be implemented by OSC command objects.",
            "If implementing your own command, it must inherit this class.",
        ],
    },
    "commands.OSCGetCommand": {
        "class": [
            "A command that only performs get functions on the device.",
        ],
    },
    "commands.OSCSetCommand": {
        "class": [
            "A command that only performs set functions on the device.",
        ],
    },
    "commands.ReleaseSw": {
        "class": [
            (
                "The timeout for this command can be set using\n"
                ":py:class:`stepseries.commands.SetReleaseSwTimeout`."
            ),
            (
                "This command is not influenced by\n"
                ":py:class:`stepseries.commands.SetHomingSpeed` or\n"
                ":py:class:`stepseries.commands.SetHomingDirection`."
            ),
            "The motor is kept in a BUSY state until this command finishes.",
        ],
        "fields": {
            "ACT": [
                (
                    "+-------+-----------------------------------------------------------+\n"
                    "|0      |Reset the ABS_POS register                                 |\n"
                    "+-------+-----------------------------------------------------------+\n"
                    "|1      |Copy the value of the ABS_POS register to the MARK register|\n"
                    "+-------+-----------------------------------------------------------+"
                ),
            ],
            "DIR": [
                "True or False, depending on your environment.",
            ],
        },
    },
    "commands.ResetMotorDriver": {
        "class": [
            (
                ".. note:: This command is only meant for debugging purposes. Most\n"
                "    users should avoid this command."
            ),
        ],
    },
    "commands.Run": {
        "fields": {
            "speed": [
                (
                    "Negative values run the motor in reverse. Limited by the maximum\n"
                    "and minimum speed set in the speed profile."
                ),
            ],
        },
    },
    "commands.SetBemfParam": {
        "class": [
            (
                "BEMF only applies when the motor controller is in voltage mode. This\n"
                "goes without saying BEMF always applies on the STEP800."
            ),
        ],
    },
    "commands.SetCurrentMode": {
        "class": [
            "``STEP400 Only``",
            (
                ".. note:: The STEP800 is always in voltage mode and cannot be\n"
                "    switched."
            ),
        ],
    },
    "commands.SetDecayModeParam": {
        "class": [
            "``STEP400 Only``",
            (
                "Decay mode only applies when the motor controller is in current\n"
                "mode. This goes without saying decay mode never applies on the\n"
                "STEP800."
            ),
        ],
    },
    "commands.SetDestIP": {
        "class": [
            (
                "Note: The library waits until\n"
                ":py:class:`stepseries.responses.DestIP` is received. It waits up\n"
                "to 2 s and raises ``TimeoutError`` (the built-in exception) if it\n"
                "does not arrive; on Wi-Fi the reply can take longer, so send it\n"
                "again."
            ),
        ],
    },
    "commands.SetHomeSwMode": {
        "fields": {
            "SW_MODE": [
                (
                    "+-------+-------------------+\n"
                    "|False  |Hard stop the motor|\n"
                    "+-------+-------------------+\n"
                    "|True   |Do not stop        |\n"
                    "+-------+-------------------+\n"
                    "|Default|True               |\n"
                    "+-------+-------------------+"
                ),
            ],
        },
    },
    "commands.SetHomingDirection": {
        "fields": {
            "direction": [
                "True or False, depending on your environment.",
            ],
        },
    },
    "commands.SetKval": {
        "class": [
            (
                "KVAL only applies when the motor controller is in voltage mode. This\n"
                "goes without saying KVAL always applies on the STEP800."
            ),
        ],
    },
    "commands.SetLimitSwMode": {
        "class": [
            "``STEP400 Only``",
        ],
        "fields": {
            "SW_MODE": [
                (
                    "+-------+-------------------+\n"
                    "|False  |Hard stop the motor|\n"
                    "+-------+-------------------+\n"
                    "|True   |Do not stop        |\n"
                    "+-------+-------------------+\n"
                    "|Default|True               |\n"
                    "+-------+-------------------+"
                ),
            ],
        },
    },
    "commands.SetLowSpeedOptimizeThreshold": {
        "class": [
            (
                ".. note:: Make sure to enable this optimizer with\n"
                "    :py:class:`stepseries.commands.EnableLowSpeedOptimize`."
            ),
        ],
    },
    "commands.SetMark": {
        "class": [
            (
                "This register allows you store one position. Each write overwrites\n"
                "the last position set to this register."
            ),
        ],
    },
    "commands.SetProhibitMotionOnLimitSw": {
        "class": [
            "``STEP400 Only``",
        ],
    },
    "commands.SetTargetPositionList": {
        "class": [
            (
                ".. note:: If using the STEP400, positions 5-8 do not need to be\n"
                "    configured."
            ),
        ],
        "fields": {
            "position5": [
                "``STEP800 only``",
            ],
            "position6": [
                "``STEP800 only``",
            ],
            "position7": [
                "``STEP800 only``",
            ],
            "position8": [
                "``STEP800 only``",
            ],
        },
    },
    "commands.SetTval": {
        "class": [
            (
                "TVAL only applies when the motor controller is in current mode. This\n"
                "goes without saying TVAL never applies on the STEP800."
            ),
        ],
    },
    "responses.AdcVal": {
        "class": [
            "The ADC_OUT register value from the motor driver chip.",
        ],
    },
    "responses.BemfParam": {
        "class": [
            "Register values for the BEMF parameter.",
        ],
    },
    "responses.Booted": {
        "class": [
            (
                "This message is sent regardless if\n"
                ":py:class:`stepseries.commands.SetDestIP` has been recieved. By\n"
                "watching for this message, you can determine when the device\n"
                "restarts even if unexpectedly."
            ),
        ],
    },
    "responses.BrakeTransitionDuration": {
        "class": [
            "The transitional duration when switching the brake mode.",
        ],
    },
    "responses.Busy": {
        "class": [
            "The BUSY state of a motor.",
        ],
    },
    "responses.ConfigName": {
        "class": [
            "Metadata about the configuration file.",
        ],
    },
    "responses.ConfigRegister": {
        "class": [
            "The 16-bit CONFIG register value from the motor driver.",
        ],
    },
    "responses.DecayModeParam": {
        "class": [
            "Register values (parameters) for the current control algorithm.",
        ],
    },
    "responses.DestIP": {
        "class": [
            (
                "Confirmation :py:class:`stepseries.commands.SetDestIP` has been\n"
                "recieved."
            ),
        ],
    },
    "responses.Dir": {
        "class": [
            "The direction of a motor.",
        ],
    },
    "responses.ElPos": {
        "class": [
            "The electrical position of the motor.",
        ],
    },
    "responses.ErrorCommand": {
        "class": [
            (
                "``errorText`` is the name of the error, for example\n"
                "``CommandIgnored`` (the state of the motor or the driver refuses the\n"
                "command), ``MotorNotHiZ``, ``MotorNotStopped`` or\n"
                "``ArgumentOutOfRange`` (a value is outside the range of the command;\n"
                "nothing is applied). With the motor ID 255 (all motors),\n"
                "``ArgumentOutOfRange`` is sent once for each motor; for\n"
                "``/setPositionListReportInterval`` it is sent once, with the motor ID 255."
            ),
        ],
    },
    "responses.ErrorOSC": {
        "class": [
            (
                "``WrongDataType`` is also sent for an integer argument given as a\n"
                "float outside the range of a 32-bit integer."
            ),
        ],
    },
    "responses.FullstepSpeed": {
        "class": [
            "The threshold when microstepping switches to full-step mode.",
        ],
    },
    "responses.GoUntilTimeout": {
        "class": [
            (
                "The timeout duration for the :py:class:`stepseries.commands.GoUntil`\n"
                "command."
            ),
        ],
    },
    "responses.HiZ": {
        "class": [
            "The high-impedance (HiZ) state of a motor.",
        ],
    },
    "responses.HomeSw": {
        "class": [
            "The status of the HomeSw, whether open or closed.",
        ],
    },
    "responses.HomeSwMode": {
        "class": [
            (
                "The switch mode as described in\n"
                ":py:class:`stepseries.commands.SetHomeSwMode`."
            ),
        ],
        "fields": {
            "swMode": [
                (
                    "===== ================================================\n"
                    "Range Description\n"
                    "===== ================================================\n"
                    "0-1   0: HardStop interrupt, 1: Notification (no stop)\n"
                    "===== ================================================"
                ),
            ],
        },
    },
    "responses.HomingDirection": {
        "class": [
            "The motor rotating direction when homing.",
        ],
    },
    "responses.HomingSpeed": {
        "class": [
            "The speed the motor will run when homing.",
        ],
    },
    "responses.HomingStatus": {
        "class": [
            "The current state of homing movements.",
            "Documentation: https://ponoor.com/docs/step-series/en/reference/automatically-sent-messages/#homingstatus",
        ],
    },
    "responses.Kval": {
        "class": [
            "All four KVALs together.",
        ],
    },
    "responses.LimitSw": {
        "class": [
            "The status of the LimitSw, whether open or closed.",
        ],
    },
    "responses.LimitSwMode": {
        "class": [
            (
                "The switch mode as described in\n"
                ":py:class:`stepseries.commands.SetLimitSwMode`."
            ),
        ],
        "fields": {
            "swMode": [
                (
                    "===== ================================================\n"
                    "Range Description\n"
                    "===== ================================================\n"
                    "0-1   0: HardStop interrupt, 1: Notification (no stop)\n"
                    "===== ================================================"
                ),
            ],
        },
    },
    "responses.LowSpeedOptimizeThreshold": {
        "class": [
            "The threshold to enable low speed optimization.",
        ],
    },
    "responses.Mark": {
        "class": [
            "The latest MARK position.",
        ],
        "fields": {
            "MARK": [
                "-2,097,152-2,097,151 steps",
            ],
        },
    },
    "responses.MicrostepMode": {
        "class": [
            "The microstep mode of the motor.",
        ],
    },
    "responses.MinSpeed": {
        "class": [
            "Minimum speed of the profile.",
        ],
    },
    "responses.MotorStatus": {
        "class": [
            "The operating status of a motor.",
        ],
    },
    "responses.OSCResponse": {
        # OSCResponse is written in tools/python_templates/responses_header.py
        # (step-series-support), not generated: its docstring there is the one shown.
        # Keep this text the same.
        "class": [
            "An abstract class meant to be implemented by OSC resp objects.",
            (
                "A response is made from the arguments of the OSC"
                " message as they were received: the\n"
                "arguments fill the fields in order. A string"
                " argument with spaces stays in its field\n"
                "(``/configName``, ``/error/saveConfig``). A newer"
                " firmware may add arguments after the\n"
                "last field; they are kept in :py:attr:`extra_args` and"
                " the fields are the same as without\n"
                "them. A field with a default (``Booted.resetCause``)"
                " keeps it when the firmware sends fewer\n"
                "arguments; when a field without a default is missing, the device reports a\n"
                ":py:class:`stepseries.exceptions.ParseError`."
            ),
            (
                "A response can also be made from a string,"
                " ``Busy(\"/busy 1 0\")``. A string cannot tell\n"
                "the arguments apart from the spaces inside a string"
                " argument, so there the words after\n"
                "the last field are joined to it when it is a string"
                " (``SaveConfig``, ``ConfigName``) and\n"
                "go to :py:attr:`extra_args` otherwise."
            ),
        ],
    },
    "responses.OverCurrent": {
        "class": [
            "Documentation: https://ponoor.com/docs/step-series/en/reference/automatically-sent-messages/#overcurrent",
        ],
    },
    "responses.OverCurrentThreshold": {
        "class": [
            "The threshold of over current in mA.",
        ],
    },
    "responses.Position": {
        "class": [
            "The ABS_POS register value aka \"the motor's current position\".",
        ],
    },
    "responses.PositionList": {
        "class": [
            "The current position of all motors at once.",
            (
                "STEP400 users: ``position5-8`` will be None since there are only\n"
                "four drivers on the board."
            ),
        ],
    },
    "responses.ProhibitMotionOnHomeSw": {
        "class": [
            "Whether motion towards the homing direction is permitted when HomeSw is active.",
        ],
    },
    "responses.ProhibitMotionOnLimitSw": {
        "class": [
            "Whether motion to the opposite of the homing direction is permitted when LimitSw is active.",
        ],
    },
    "responses.ReleaseSwTimeout": {
        "class": [
            (
                "The timeout duration for the\n"
                ":py:class:`stepseries.commands.ReleaseSw` command."
            ),
        ],
    },
    "responses.ServoParam": {
        "class": [
            "The PID control gain.",
        ],
        "fields": {
            "kD": [
                (
                    "===== ===============\n"
                    "Range Description\n"
                    "===== ===============\n"
                    "0.0-  Derivative gain\n"
                    "===== ==============="
                ),
            ],
        },
    },
    "responses.Speed": {
        "class": [
            "The current motor speed.",
        ],
    },
    "responses.SpeedProfile": {
        "class": [
            "The acc, dec, and maxSpeed of the speed profile.",
        ],
    },
    "responses.Stall": {
        "class": [
            "Documentation: https://ponoor.com/docs/step-series/en/reference/automatically-sent-messages/#stall",
        ],
    },
    "responses.StallThreshold": {
        "class": [
            "The stall detection threshold in mA.",
        ],
    },
    "responses.Status": {
        "class": [
            "The STATUS of a motor.",
            (
                "Refer to STATUS in the datasheet for the information contained in\n"
                "the registers. Some bits are latched and reset when the STATUS\n"
                "registers are read out. Because the firmware constantly reads these\n"
                "registers, they are immediately reset. It is possible to setup event\n"
                "to be reported depending on the data read, so please use those\n"
                "commands."
            ),
            (
                "================ ======================== =========================================================\n"
                "STEP400 Bits     STEP800 Bits             Configuration Command\n"
                "================ ======================== =========================================================\n"
                "UVLO             UVLO                     :py:class:`stepseries.commands.EnableUvloReport`\n"
                "UVLO_ADC         N/A                      Not implemented\n"
                "OCD              OCD                      :py:class:`stepseries.commands.EnableOverCurrentReport`\n"
                "STALL_A, STALL_B STEP_LOSS_A, STEP_LOSS_B :py:class:`stepseries.commands.EnableStallReport`\n"
                "CMD_ERROR        WRONG_CMD, NOTPERF_CMD   :py:class:`stepseries.commands.ReportError`\n"
                "TH_STATUS        TH_WRN, TH_SD            :py:class:`stepseries.commands.EnableThermalStatusReport`\n"
                "SW_EVN           SW_EVN                   :py:class:`stepseries.commands.EnableSwEventReport`\n"
                "MOT_STATUS       MOT_STATUS               :py:class:`stepseries.commands.EnableMotorStatusReport`\n"
                "SW_F             SW_F                     :py:class:`stepseries.commands.EnableHomeSwReport`\n"
                "BUSY             BUSY                     :py:class:`stepseries.commands.EnableBusyReport`\n"
                "HIZ              HIZ                      :py:class:`stepseries.commands.EnableHiZReport`\n"
                "================ ======================== ========================================================="
            ),
        ],
    },
    "responses.SwEvent": {
        "class": [
            "Sent when the specified motor's HomeSw drops from HIGH to LOW.",
        ],
    },
    "responses.ThermalStatus": {
        "class": [
            "The thermal status of a motor driver chip.",
        ],
    },
    "responses.Tval": {
        "class": [
            "All four TVALs together.",
        ],
    },
    "responses.Tval_mA": {
        "class": [
            "All four TVALs together but in mA, not register values.",
        ],
    },
    "responses.Uvlo": {
        "class": [
            "The current state of undervoltage lockout of a motor.",
        ],
    },
    "responses.Version": {
        "class": [
            "The firmware version burnt onto the chip.",
        ],
    },
}
