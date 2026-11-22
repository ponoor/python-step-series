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
            "``Deprecated``",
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
                ":py:class:`stepseries.responses.DestIP` is received."
            ),
        ],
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
