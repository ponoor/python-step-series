"""Prose of the docstrings of v1.0.0 that spec/osc-commands.yaml does not say.

tools/gen_python.py (step-series-support) appends these paragraphs to the text it takes from the YAML.
Edit this file by hand; commands.py and responses.py are generated.
"""

DOCSTRINGS = {
    "commands.Activate": {
        "class": [
            "Enables or disables the electromagnetic brake.",
            (
                ":py:class:`stepseries.commands.EnableElectromagnetBrake` must be\n"
                "enabled for this command to have an effect."
            ),
        ],
    },
    "commands.EnableBusyReport": {
        "class": [
            "Enable or disable the automatic reporting of busy status changes.",
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.EnableDirReport": {
        "class": [
            "Enable or disable the automatic reporting of direction changes.",
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.EnableElectromagnetBrake": {
        "class": [
            "Enable or disable electromagnetic brake operation.",
            (
                "Not to be confused with :py:class:`stepseries.commands.Activate`\n"
                "which activates or deactivates the brake."
            ),
            (
                "While enabled, the controller will reply with\n"
                "``ERROR_BRAKE_ENGAGED`` if a movement command is sent without\n"
                "releasing the brake."
            ),
        ],
        "fields": {
            "enable": [
                "If True, enable the brake.",
            ],
        },
    },
    "commands.EnableHiZReport": {
        "class": [
            "Enable or disable the automatic reporting of HiZ status changes.",
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.EnableHomeSwReport": {
        "class": [
            "Enable or disable the automatic reporting of home switch changes.",
            "Also see :py:class:`stepseries.commands.EnableSwEventReport`.",
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.EnableLimitSwReport": {
        "class": [
            "Enable or disable automatic reporting of limit switch changes.",
            "``STEP400 Only``",
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.EnableLowSpeedOptimize": {
        "class": [
            "Enable or disable low speed optimization.",
            (
                "At very low speeds with minimal drive voltage, motors tend to have\n"
                "difficulty maintaining smooth operation due to phase current\n"
                "distortion. This optimizer attempts to compensate for that. When\n"
                "enabled, the minimum speed of the speed profile is forced to zero."
            ),
            "See the datasheet for more details.",
        ],
        "fields": {
            "enable": [
                "If True, enable the optimizer.",
            ],
        },
    },
    "commands.EnableMotorStatusReport": {
        "class": [
            "Enable or disable the automatic reporting of motor op changes.",
            (
                "The reports are sent when the motor changes its current op like\n"
                "acceleration, constant speed, deceleration or stopping."
            ),
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.EnableOverCurrentReport": {
        "class": [
            "Enable or disable the automatic reporting of overcurrent events.",
            (
                "Overcurrent events are sent whenever the motor driver exceeds the\n"
                "configured threshold. This threshold can be set using\n"
                ":py:class:`stepseries.commands.SetOverCurrentThreshold`."
            ),
            (
                "When overcurrent draw is detected, the device automatically enters a\n"
                "HiZ state with or without notification."
            ),
            "This report is enabled by default.",
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.EnableServoMode": {
        "class": [
            "Enable or disable servo mode (position tracking mode).",
            (
                "It is not possible to send other control commands such as\n"
                ":py:class:`stepseries.commands.Run` or\n"
                ":py:class:`stepseries.commands.GoTo` when in this mode."
            ),
        ],
        "fields": {
            "enable": [
                "If True, enable servo mode.",
            ],
        },
    },
    "commands.EnableStallReport": {
        "class": [
            "Enable or disable the automatic reporting of stall events.",
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.EnableSwEventReport": {
        "class": [
            "Enable or disable the automatic reporting of home switch changes.",
            (
                "While very similar to\n"
                ":py:class:`stepseries.commands.EnableHomeSwReport` which polls the\n"
                "motor driver for the status of the home switch, this report\n"
                "essentially \"listens\" for a notification from the motor driver chip.\n"
                "This report is able to detect the closure of the home switch in\n"
                "under 1ms."
            ),
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.EnableThermalStatusReport": {
        "class": [
            "Enable or disable the automatic reporting of thermal statuses.",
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
            "This report is enabled by default.",
            "**STEP400:**",
            "**STEP800:**",
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.EnableUvloReport": {
        "class": [
            "Enable or disable the automatic reporting of undervoltage events.",
            "This report is enabled by default.",
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.Free": {
        "class": [
            "Releases both the motor and brake.",
            (
                ".. warning:: If **any** load is attached to the motor, it will no\n"
                "    longer be held when this command is sent."
            ),
            (
                ":py:class:`stepseries.commands.EnableElectromagnetBrake` must be\n"
                "enabled for this command to have an effect."
            ),
        ],
    },
    "commands.GetAdcVal": {
        "class": [
            "Retrieves ``ADC_OUT`` register values for a motor.",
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
    "commands.GetBemfParam": {
        "class": [
            "Retrieves the BEMF compensation register.",
        ],
    },
    "commands.GetBrakeTransitionDuration": {
        "class": [
            "Retrieve the brake transition duration.",
            (
                "Due to the physical transition time of the brake, the motor needs to\n"
                "be engaged to cover this period which this command retrieves."
            ),
        ],
    },
    "commands.GetBusy": {
        "class": [
            "Retrieve the busy status of a motor.",
        ],
    },
    "commands.GetConfigName": {
        "class": [
            "Retrieve the name of the microSD config file on the controller.",
        ],
    },
    "commands.GetConfigRegister": {
        "class": [
            "Retrieves the CONFIG register values for a motor.",
            (
                "This register stores information about motor, alaram, and switch\n"
                "statuses."
            ),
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
    "commands.GetDir": {
        "class": [
            "Retrieve the current direction of a motor.",
        ],
    },
    "commands.GetElPos": {
        "class": [
            "Retrieve the current electrical position of the motor.",
        ],
    },
    "commands.GetFullstepSpeed": {
        "class": [
            "Retrieves the switch threshold of microstepping to fullstepping.",
        ],
    },
    "commands.GetGoUntilTimeout": {
        "class": [
            "Retrieve the timeout for :py:class:`stepseries.commands.GoUntil`.",
        ],
    },
    "commands.GetHiZ": {
        "class": [
            "Retrieve the HiZ status of a motor.",
        ],
    },
    "commands.GetHomeSw": {
        "class": [
            "Retrieve the status of the home switch.",
        ],
    },
    "commands.GetHomeSwMode": {
        "class": [
            "Retrieve the configured mode for the home switch.",
        ],
    },
    "commands.GetHomingDirection": {
        "class": [
            "Retrieve the homing direction for a motor.",
        ],
    },
    "commands.GetHomingSpeed": {
        "class": [
            "Retrieve the homing speed for a motor.",
        ],
    },
    "commands.GetHomingStatus": {
        "class": [
            "Retrieve the homing status of a motor.",
        ],
    },
    "commands.GetKval": {
        "class": [
            "Retrieves the four KVAL parameters for a specified motor.",
        ],
    },
    "commands.GetLimitSw": {
        "class": [
            "Retrieve the status of the limit switch.",
            "``STEP400 Only``",
        ],
    },
    "commands.GetLimitSwMode": {
        "class": [
            "Retrieve the configured mode for the limit switch.",
            "``STEP400 Only``",
        ],
    },
    "commands.GetLowSpeedOptimizeThreshold": {
        "class": [
            "Retrieve the low speed optimization threshold.",
        ],
    },
    "commands.GetMark": {
        "class": [
            "Retrieve the MARK position.",
        ],
    },
    "commands.GetMicrostepMode": {
        "class": [
            "Retrieves the configured microstepping mode for a motor.",
        ],
    },
    "commands.GetMinSpeed": {
        "class": [
            "Retrieve the minimum speed of the speed profile.",
        ],
    },
    "commands.GetMotorStatus": {
        "class": [
            "Retrieve the current op status of a motor.",
        ],
    },
    "commands.GetOverCurrentThreshold": {
        "class": [
            "Retrieve the overcurrent threshold for a motor.",
        ],
    },
    "commands.GetPosition": {
        "class": [
            "Retrieve the current position of the motor.",
            (
                "Alternatively,\n"
                ":py:class:`stepseries.commands.SetPositionReportInterval` can be\n"
                "configured to periodically send the current position."
            ),
        ],
    },
    "commands.GetPositionList": {
        "class": [
            "Retrieve the current positions for ALL motors.",
            (
                "Alternatively,\n"
                ":py:class:`stepseries.commands.SetPositionListReportInterval` can\n"
                "be configured to periodically send the current position."
            ),
        ],
    },
    "commands.GetProhibitMotionOnHomeSw": {
        "class": [
            (
                "Retrieve if motion towards the homing direction is disabled when the\n"
                "home switch is activated."
            ),
        ],
    },
    "commands.GetProhibitMotionOnLimitSw": {
        "class": [
            (
                "Retrieve if motion in the opposite of the homing direction is\n"
                "disabled when the limit switch is activated."
            ),
            "``STEP400 Only``",
        ],
    },
    "commands.GetReleaseSwTimeout": {
        "class": [
            "Retrieve the timeout for :py:class:`stepseries.commands.ReleaseSw`.",
        ],
    },
    "commands.GetServoParam": {
        "class": [
            "Retrieve the servo PID control parameters.",
        ],
    },
    "commands.GetSpeed": {
        "class": [
            "Retrieve the current motor speed.",
        ],
    },
    "commands.GetSpeedProfile": {
        "class": [
            "Retrieves all three speed profile settings.",
        ],
    },
    "commands.GetStallThreshold": {
        "class": [
            "Retrieve the stall threshold for a motor.",
        ],
    },
    "commands.GetStatus": {
        "class": [
            "Retrieves the status of the motor driver chip on the device.",
            (
                "This status includes the op status of the motor, alarms and,\n"
                "switches."
            ),
            (
                ".. note:: This command is only meant for debugging purposes. Most\n"
                "    users should avoid this command."
            ),
        ],
    },
    "commands.GetThermalStatus": {
        "class": [
            "Retrieves the thermal status of motor.",
            (
                "Note that these thresholds are different between the STEP400 and\n"
                "STEP800."
            ),
        ],
    },
    "commands.GetTval": {
        "class": [
            "Retrieves the configuration for all four TVAL parameters.",
            "``STEP400 Only``",
        ],
    },
    "commands.GetTval_mA": {
        "class": [
            "Retrieves the configuration for all four TVAL parameters.",
            (
                "Unlike :py:class:`stepseries.commands.GetTval`, this returns the\n"
                "actual current values (in mA), not the register values."
            ),
            "``STEP400 Only``",
        ],
    },
    "commands.GetUvlo": {
        "class": [
            "Retrieves the current state of UVLO.",
        ],
    },
    "commands.GetVersion": {
        "class": [
            "Retrieve the current firmware version of the controller.",
        ],
    },
    "commands.GoHome": {
        "class": [
            "Send this motor to its origin (zero) point.",
        ],
    },
    "commands.GoMark": {
        "class": [
            "Send this motor to its MARK positon.",
        ],
    },
    "commands.GoTo": {
        "class": [
            "Moves to the specified position in the shortest route possible.",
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
            (
                "Keeps the motor in the 'BUSY' state until the specified position has\n"
                "been reached."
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
            (
                "Keeps the motor in the 'BUSY' state until the specified position has\n"
                "been reached."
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
            "Run a motor until the HOME switch activates or times out.",
            (
                "The motor will run at the speed and direction according to the\n"
                "``speed`` parameter."
            ),
            (
                "By default, the motor will soft stop unless if\n"
                ":py:class:`stepseries.commands.SetSwMode` is set to 0."
            ),
            (
                "The timeout for this command can be set using\n"
                ":py:class:`stepseries.commands.SetGoUntilTimeout`."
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
                "The action to take when the HOME switch activates.",
                (
                    "+-------+----------------------------------------------+\n"
                    "|0      |Set the origin (home) position here           |\n"
                    "+-------+----------------------------------------------+\n"
                    "|1      |Copy the current position to the MARK register|\n"
                    "+-------+----------------------------------------------+"
                ),
            ],
            "speed": [
                "The direction and speed to run.",
                "Direction can be set by specifying a positive or negative value.",
            ],
        },
    },
    "commands.HardHiZ": {
        "class": [
            (
                "When stopped, the motor's excitation is released. If the\n"
                "electromagnetic brake is enabled, then the brake is put into a hold\n"
                "state before excitation is released. Transitions to HiZ after\n"
                "excitation is released. Remains in the BUSY state until the motor\n"
                "stops."
            ),
        ],
    },
    "commands.HardStop": {
        "class": [
            (
                "After stopping, the motor is kept in an excited state if it was\n"
                "originally in a HiZ state."
            ),
            "If it was in servo mode, then the mode will be released.",
        ],
    },
    "commands.Homing": {
        "class": [
            (
                "The motor will start moving towards the origin point and then stop\n"
                "when the HOME switch activates. The motor will then slowly reverse\n"
                "until the HOME switch releases. The home point will be set to this\n"
                "point."
            ),
            (
                "This command is essentially the combined functionality of\n"
                ":py:class:`stepseries.commands.GoUntil` and\n"
                ":py:class:`stepseries.commands.ReleaseSw`."
            ),
            (
                "Homing direction and speed can be set with\n"
                ":py:class:`stepseries.commands.SetHomingDirection` and\n"
                ":py:class:`stepseries.commands.SetHomingSpeed`, respectively; or\n"
                "configured with the `Config Tool`_."
            ),
            (
                "If the motor does not reach the HOME switch before\n"
                ":py:class:`stepseries.commands.SetGoUntilTimeout` or release the\n"
                "HOME switch before\n"
                ":py:class:`stepseries.commands.SetReleaseSwTimeout`, then the\n"
                "controller will halt the motor's movements."
            ),
            ".. _Config Tool: http://ponoor.com/tools/step400-config/",
        ],
    },
    "commands.Move": {
        "class": [
            (
                "Keeps the motor in the 'BUSY' state until the specified steps has\n"
                "been reached."
            ),
        ],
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
            "Move at a minimum speed until the HOME switch releases.",
            (
                "On release, the controller will hard stop the motor and then process\n"
                "the motor's position according to ``ACT``."
            ),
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
                "The action to take when the HOME switch releases.",
                (
                    "+-------+----------------------------------------------+\n"
                    "|0      |Set the origin (home) position here           |\n"
                    "+-------+----------------------------------------------+\n"
                    "|1      |Copy the current position to the MARK register|\n"
                    "+-------+----------------------------------------------+"
                ),
            ],
            "DIR": [
                "True or False, depending on your environment.",
            ],
        },
    },
    "commands.ReportError": {
        "class": [
            "Enable or disable automatic reports for command errors.",
        ],
        "fields": {
            "enable": [
                "If True, enable the reporting.",
            ],
        },
    },
    "commands.ResetMotorDriver": {
        "class": [
            "Resets the specified motor driver chip and resets defaults.",
            (
                ".. note:: This command is only meant for debugging purposes. Most\n"
                "    users should avoid this command."
            ),
            "``Deprecated``",
        ],
    },
    "commands.ResetPos": {
        "class": [
            "Resets the motor's position to 0.",
        ],
    },
    "commands.Run": {
        "class": [
            "Run the motor at a constant speed.",
            (
                "The motor follows the configured speed profile set with\n"
                ":py:class:`stepseries.commands.SetSpeedProfile`."
            ),
            (
                "Keeps the motor in the 'BUSY' state until ``speed`` has been\n"
                "reached."
            ),
        ],
        "fields": {
            "speed": [
                "Speed to run the motor at.",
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
    "commands.SetBrakeTransitionDuration": {
        "class": [
            "Duration to keep the motor activated while the brake transitions.",
            (
                "Due to the physical transition time of the brake, the motor needs to\n"
                "be engaged to cover this period."
            ),
        ],
    },
    "commands.SetCurrentMode": {
        "class": [
            "Switch a specific motor into current mode.",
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
            "Set the destination IP address for the device's responses.",
            (
                "Query replies, internal state reports, or command errors are sent to\n"
                "this destination IP. Typically this is the IP address of your\n"
                "computer. Upon receipt, the device will reply with a\n"
                ":py:class:`stepseries.responses.DestIP`. object."
            ),
            (
                "Until this command is sent, no OSC messages will be sent from the\n"
                "device with the exception being ``responses.Booted``. The\n"
                "`Config Tool`_ allows you to configure whether the device should\n"
                "wait for this command."
            ),
            (
                "Note: The library will return before\n"
                ":py:class:`stepseries.responses.DestIP` is received. This behavior\n"
                "will be changed in a future update."
            ),
            ".. _Config Tool: http://ponoor.com/tools/step400-config/",
        ],
    },
    "commands.SetElPos": {
        "class": [
            (
                "Microstepping is expressed as step/128 and the value must match the\n"
                "current microstep mode."
            ),
        ],
    },
    "commands.SetFullstepSpeed": {
        "class": [
            "Sets the threshold when microstepping switches to full stepping.",
        ],
        "fields": {
            "fullstepSpeed": [
                "Full-step speed.",
            ],
        },
    },
    "commands.SetGoUntilTimeout": {
        "class": [
            (
                "If the HOME switch is not activated before this timeout, then the\n"
                "controller stops the motor's movements. Specify 0 to disable the\n"
                "timeout."
            ),
            "Can also be configured with the `Config Tool`_.",
            ".. _Config Tool: http://ponoor.com/tools/step400-config/",
        ],
        "fields": {
            "timeOut": [
                "How long to wait for the HOME switch to activate.",
            ],
        },
    },
    "commands.SetHomeSwMode": {
        "class": [
            "Configure whether to stop immediately on home switch release.",
        ],
        "fields": {
            "SW_MODE": [
                "If True, do not stop.",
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
        "class": [
            "Sets the homing direction for homing.",
            "Can also be configured with the `Config Tool`_.",
            ".. _Config Tool: http://ponoor.com/tools/step400-config/",
        ],
        "fields": {
            "direction": [
                "True or False, depending on your environment.",
            ],
        },
    },
    "commands.SetHomingSpeed": {
        "class": [
            "Set the homing speed for a motor.",
            "Can also be configured with the `Config Tool`_.",
            ".. _Config Tool: http://ponoor.com/tools/step400-config/",
        ],
        "fields": {
            "speed": [
                "Speed to run at.",
            ],
        },
    },
    "commands.SetKval": {
        "class": [
            "Sets the configuration for all four KVAL parameters.",
            (
                "KVAL only applies when the motor controller is in voltage mode. This\n"
                "goes without saying KVAL always applies on the STEP800."
            ),
        ],
        "fields": {
            "holdKVAL": [
                "KVAL for holding the motor's position.",
            ],
            "runKVAL": [
                "KVAL for maintaining the motor's speed.",
            ],
            "accKVAL": [
                "KVAL for accelerating the motor's speed.",
            ],
            "decKVAL": [
                "KVAL for decelerating the motor's speed.",
            ],
        },
    },
    "commands.SetLimitSwMode": {
        "class": [
            "Configure whether to stop immediately on limit switch activated.",
            "``STEP400 Only``",
        ],
        "fields": {
            "SW_MODE": [
                "If True, do not stop.",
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
                "At very low speeds with minimal drive voltage, motors tend to have\n"
                "difficulty maintaining smooth operation due to phase current\n"
                "distortion. This optimizer attempts to compensate for that."
            ),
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
        "fields": {
            "MARK": [
                "Point to be set.",
            ],
        },
    },
    "commands.SetMicrostepMode": {
        "class": [
            (
                "Voltage mode allows microstepping up to 1/128 which is also the\n"
                "default. Current mode only allows microstepping up to 1/16."
            ),
        ],
        "fields": {
            "STEP_SEL": [
                "The microstep mode to run the motor at.",
            ],
        },
    },
    "commands.SetMinSpeed": {
        "class": [
            (
                "If :py:class:`stepseries.commands.EnableLowSpeedOptimize` is\n"
                "enabled, the this is automatically set to zero."
            ),
        ],
    },
    "commands.SetOverCurrentThreshold": {
        "class": [
            "Sets the overcurrent detection threshold.",
            (
                "Note that these thresholds are different between the STEP400 and\n"
                "STEP800."
            ),
        ],
        "fields": {
            "OCD_TH": [
                "**STEP400:**",
                "**STEP800:**",
            ],
        },
    },
    "commands.SetPosition": {
        "class": [
            "Overwrites the motor's current position.",
        ],
        "fields": {
            "newPosition": [
                "Position to override with.",
            ],
        },
    },
    "commands.SetPositionListReportInterval": {
        "class": [
            "Periodically send the current positions of all motors.",
            (
                "When enabled,\n"
                ":py:class:`stepseries.commands.SetPositionReportInterval` will\n"
                "be disabled."
            ),
        ],
        "fields": {
            "interval": [
                "Time interval between reports.",
                "When set to 0, this reporting is disabled.",
            ],
        },
    },
    "commands.SetPositionReportInterval": {
        "class": [
            "Periodically send the current position of a motor.",
            (
                "When enabled,\n"
                ":py:class:`stepseries.commands.SetPositionListReportInterval` will\n"
                "be disabled."
            ),
        ],
        "fields": {
            "interval": [
                "Time interval between reports.",
                "When set to 0, this reporting is disabled.",
            ],
        },
    },
    "commands.SetProhibitMotionOnHomeSw": {
        "class": [
            (
                "Prohibit motion towards the homing direction when the home sensor is\n"
                "activated."
            ),
            (
                "The direction to the origin point can be configured using the\n"
                "`Config Tool`_ or with\n"
                ":py:class:`stepseries.commands.SetHomingDirection`."
            ),
            ".. _Config Tool: http://ponoor.com/tools/step400-config/",
        ],
        "fields": {
            "enable": [
                "If True, disable motion in the origin direction.",
            ],
        },
    },
    "commands.SetProhibitMotionOnLimitSw": {
        "class": [
            (
                "Prohibit motion in the opposite direction of the homing direction\n"
                "when the limit sensor is activated."
            ),
            (
                "The direction to the origin point can be configured using the\n"
                "`Config Tool`_ or with\n"
                ":py:class:`stepseries.commands.SetHomingDirection`."
            ),
            "``STEP400 Only``",
            ".. _Config Tool: http://ponoor.com/tools/step400-config/",
        ],
        "fields": {
            "enable": [
                "If True, disable motion in the LIMIT switch direction.",
            ],
        },
    },
    "commands.SetReleaseSwTimeout": {
        "class": [
            (
                "If the HOME switch is not releaseed before this timeout, then the\n"
                "controller stops the motor's movements. Specify 0 to disable the\n"
                "timeout."
            ),
            "Can also be configured with the `Config Tool`_.",
            ".. _Config Tool: http://ponoor.com/tools/step400-config/",
        ],
        "fields": {
            "timeOut": [
                "How long to wait for the HOME switch to activate.",
            ],
        },
    },
    "commands.SetServoParam": {
        "class": [
            "Configure the servo PID control parameters.",
        ],
        "fields": {
            "kD": [
                "Derivative gain.",
            ],
        },
    },
    "commands.SetSpeedProfile": {
        "class": [
            "Sets multiple speed profile settings at once.",
            (
                "Acceleration, deceleration and max speed can all be set at once\n"
                "using this command."
            ),
        ],
    },
    "commands.SetStallThreshold": {
        "class": [
            (
                "Note that these thresholds are different between the STEP400 and\n"
                "STEP800."
            ),
        ],
        "fields": {
            "STALL_TH": [
                "**STEP400:**",
                "**STEP800:**",
            ],
        },
    },
    "commands.SetTargetPosition": {
        "class": [
            "Set the target position to go to when in servo mode.",
            (
                ":py:class:`stepseries.commands.EnableServoMode` must be enabled for\n"
                "this command to have an effect."
            ),
        ],
    },
    "commands.SetTargetPositionList": {
        "class": [
            "Set the target positions of all motors at once.",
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
            "Sets the configuration for all four TVAL parameters.",
            (
                "TVAL only applies when the motor controller is in current mode. This\n"
                "goes without saying TVAL never applies on the STEP800."
            ),
        ],
        "fields": {
            "holdTVAL": [
                "TVAL for holding the motor's position.",
            ],
            "runTVAL": [
                "TVAL for maintaining the motor's speed.",
            ],
            "accTVAL": [
                "TVAL for accelerating the motor's speed.",
            ],
            "setDecTVAL": [
                "TVAL for decelerating the motor's speed.",
            ],
        },
    },
    "commands.SetVoltageMode": {
        "class": [
            "Switch a specific motor into voltage mode.",
            (
                ".. note:: The STEP800 is always in voltage mode and cannot be\n"
                "    switched."
            ),
        ],
    },
    "commands.SoftHiZ": {
        "class": [
            (
                "When stopped, the motor's excitation is released. If the\n"
                "electromagnetic brake is enabled, then the brake is put into a hold\n"
                "state before excitation is released. Transitions to HiZ after\n"
                "excitation is released. Remains in the BUSY state until the motor\n"
                "stops."
            ),
        ],
    },
    "commands.SoftStop": {
        "class": [
            "If it was in servo mode, then the mode will be released.",
        ],
    },
    "responses.AdcVal": {
        "class": [
            "The ADC_OUT register value from the motor driver chip.",
        ],
        "fields": {
            "ADC_OUT": [
                (
                    "===== ======================================\n"
                    "Range Description\n"
                    "===== ======================================\n"
                    "0-31  5-bit read out of the ADC_OUT register\n"
                    "===== ======================================"
                ),
            ],
        },
    },
    "responses.BemfParam": {
        "class": [
            "Register values for the BEMF parameter.",
        ],
    },
    "responses.Booted": {
        "class": [
            "Sent when the device (re)starts.",
            (
                "This message is sent regardless if\n"
                ":py:class:`stepseries.commands.SetDestIP` has been recieved. By\n"
                "watching for this message, you can determine when the device\n"
                "restarts even if unexpectedly."
            ),
            (
                "When the firmware has started and an ethernet uplink is confirmed,\n"
                "this message will be sent."
            ),
            (
                "This is a broadcast message meaning it is sent to all devices on the\n"
                "subnet (address ``255.255.255.255``). If this is unacceptable for\n"
                "your network, you can disable it via the `Config Tool`_."
            ),
            ".. _Config Tool: http://ponoor.com/tools/step400-config/",
        ],
    },
    "responses.BrakeTransitionDuration": {
        "class": [
            "The transitional duration when switching the brake mode.",
        ],
        "fields": {
            "duration": [
                "0.0-10000.0 ms",
            ],
        },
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
        "fields": {
            "sdInitializeSucceeded": [
                "If the microSD card was successfully read.",
            ],
            "configFileParseSucceeded": [
                "If the configuration was successfully parsed.",
            ],
        },
    },
    "responses.ConfigRegister": {
        "class": [
            "The 16-bit CONFIG register value from the motor driver.",
        ],
        "fields": {
            "CONFIG": [
                "0-65535 (0xFFFF)",
            ],
        },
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
        "fields": {
            "destIp0": [
                "The first octet of the IP address set.",
            ],
            "destIp1": [
                "The second octet of the IP address set.",
            ],
            "destIp2": [
                "The third octet of the IP address set.",
            ],
            "destIp3": [
                "The fourth octet of the IP address set.",
            ],
            "isNewDestIp": [
                "Indicates if the IP address has changed from what is already set.",
            ],
        },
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
    "responses.FullstepSpeed": {
        "class": [
            "The threshold when microstepping switches to full-step mode.",
        ],
        "fields": {
            "fullstepSpeed": [
                "7.63-15625.0 steps/s",
            ],
        },
    },
    "responses.GoUntilTimeout": {
        "class": [
            (
                "The timeout duration for the :py:class:`stepseries.commands.GoUntil`\n"
                "command."
            ),
        ],
        "fields": {
            "timeout": [
                "0.0-65535.0 ms",
            ],
        },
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
                ":py:class:`stepseries.commands.SetHomeSwMode.`"
            ),
        ],
        "fields": {
            "swMode": [
                (
                    "===== ================================================\n"
                    "Range Description\n"
                    "===== ================================================\n"
                    "0-1   1: HardStop interrupt, 0: Notification (no stop)\n"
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
        "fields": {
            "homingSpeed": [
                "0.0-15625.0 steps/s",
            ],
        },
    },
    "responses.HomingStatus": {
        "class": [
            "Documentation: https://ponoor.com/en/docs/step-series/osc-command-reference/automatically-sent-messages-from-step-400/#homingstatus",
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
                ":py:class:`stepseries.commands.SetHomeSwMode.`"
            ),
        ],
        "fields": {
            "swMode": [
                (
                    "===== ================================================\n"
                    "Range Description\n"
                    "===== ================================================\n"
                    "0-1   1: HardStop interrupt, 0: Notification (no stop)\n"
                    "===== ================================================"
                ),
            ],
        },
    },
    "responses.LowSpeedOptimizeThreshold": {
        "class": [
            "The threshold to enable low speed optimization.",
        ],
        "fields": {
            "lowSpeedOptimizeThreshold": [
                "0.0 - 976.3 steps/s",
            ],
        },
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
        "fields": {
            "minSpeed": [
                "0.0-976.3 steps/s",
            ],
        },
    },
    "responses.MotorStatus": {
        "class": [
            "The operating status of a motor.",
        ],
    },
    "responses.OSCResponse": {
        "class": [
            "An abstract class meant to be implemented by OSC resp objects.",
        ],
    },
    "responses.OverCurrent": {
        "class": [
            "Documentation: https://ponoor.com/en/docs/step-series/osc-command-reference/automatically-sent-messages-from-step-400/#overcurrent",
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
        "fields": {
            "ABS_POS": [
                "-2,097,152-2,097,151 steps",
            ],
        },
    },
    "responses.PositionList": {
        "class": [
            "The current position of all motors at once.",
            (
                "STEP400 users: ``position5-8`` will be None since there are only\n"
                "four drivers on the board."
            ),
        ],
        "fields": {
            "position1": [
                "-2,097,152-2,097,151 steps",
            ],
            "position2": [
                "-2,097,152-2,097,151 steps",
            ],
            "position3": [
                "-2,097,152-2,097,151 steps",
            ],
            "position4": [
                "-2,097,152-2,097,151 steps",
            ],
            "position5": [
                "-2,097,152-2,097,151 steps",
            ],
            "position6": [
                "-2,097,152-2,097,151 steps",
            ],
            "position7": [
                "-2,097,152-2,097,151 steps",
            ],
            "position8": [
                "-2,097,152-2,097,151 steps",
            ],
        },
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
        "fields": {
            "timeout": [
                "0.0-10000.0 ms",
            ],
        },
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
        "fields": {
            "speed": [
                "-15625.0-15625.0 steps/s",
            ],
        },
    },
    "responses.SpeedProfile": {
        "class": [
            "The acc, dec, and maxSpeed of the speed profile.",
        ],
        "fields": {
            "acc": [
                "14.55-59590.0 steps/s/s",
            ],
            "dec": [
                "14.55-59590.0 stesp/s/s",
            ],
            "maxSpeed": [
                "15.25-15610.0 steps/s",
            ],
        },
    },
    "responses.Stall": {
        "class": [
            "Documentation: https://ponoor.com/en/docs/step-series/osc-command-reference/automatically-sent-messages-from-step-400/#stall",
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
                "CMD_ERROR        WRONG_CMD, NOTPREF_CMD   :py:class:`stepseries.commands.EnableCommandErrorReport`\n"
                "TH_STATUS        TH_WRN, TH_SD            :py:class:`stepseries.commands.EnableThermalStatusReport`\n"
                "SW_EVN           SW_EVN                   :py:class:`stepseries.commands.EnableHomeSwReport`\n"
                "MOT_STATUS       MOT_STATUS               :py:class:`stepseries.commands.EnableMotorStatusReport`\n"
                "SW_F             SW_F                     :py:class:`stepseries.commands.EnableHomeSwReport`\n"
                "BUSY             BUSY                     :py:class:`stepseries.commands.EnableBusyReport`\n"
                "HIZ              HIZ                      :py:class:`stepseries.commands.EnableHiZReport`\n"
                "================ ======================== ========================================================="
            ),
        ],
        "fields": {
            "status": [
                (
                    "======= =====================\n"
                    "Range   Description\n"
                    "======= =====================\n"
                    "0-65535 STATUS register value\n"
                    "======= ====================="
                ),
            ],
        },
    },
    "responses.SwEvent": {
        "class": [
            "Sent when the specified motor's HomeSw drops from HIGH to LOW.",
        ],
    },
    "responses.ThermalStatus": {
        "class": [
            "The thermal status of a motor driver chip.",
            "The thresholds between the STEP400 and STEP800 do vary.",
        ],
        "fields": {
            "thermalStatus": [
                "**STEP400**:",
                "**STEP800**:",
            ],
        },
    },
    "responses.Tval": {
        "class": [
            "All four TVALs together.",
        ],
        "fields": {
            "runTVAL": [
                (
                    "===== ===========================\n"
                    "Range Description\n"
                    "===== ===========================\n"
                    "0-127 TVAL in constant speed mode\n"
                    "===== ==========================="
                ),
            ],
        },
    },
    "responses.Tval_mA": {
        "class": [
            "All four TVALs together but in mA, not register values.",
        ],
        "fields": {
            "runTVAL_mA": [
                (
                    "=============== ===========================\n"
                    "Range           Description\n"
                    "=============== ===========================\n"
                    "78.125 - 5000.0 TVAL in constant speed mode\n"
                    "=============== ==========================="
                ),
            ],
        },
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
