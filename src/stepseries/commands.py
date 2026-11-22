# This file is generated. Do not edit it directly.
# Source: spec/osc-commands.yaml of the step-series-support repository,
# tools/gen_python.py (run it again to update this file).
# Extra prose of the docstrings: _docstrings.py.
"""Messages to send to the device.

This module provides dataclass objects that act as templates for you to
'fill in' with data. This allows you to focus on WHAT to send, not how.

Some commands will have an extra ``response_cls`` attribute. This
attribute is used internally in the library, but may be useful for you.
It holds the response type, not the actual device response.

All commands that control automatic reporting of the device's internal
state changes have an extra ``callback`` attribute. This attribute is a
shortcut to automatically register a callback to handle incoming
responses from the device.
"""

from dataclasses import asdict, dataclass, field
from typing import Callable, Optional, Tuple, Type

from pythonosc.osc_message import OscMessage
from pythonosc.osc_message_builder import OscMessageBuilder

from stepseries import responses


@dataclass
class OSCCommand(object):
    """An abstract class meant to be implemented by OSC command objects.

    If implementing your own command, it must inherit this class.
    """

    def build(self) -> OscMessage:
        """Converts the builder to a usable OSC message."""
        # Convert the builder to a dictionary
        builder_dict = asdict(self)

        # Extract the values
        # Code is largely copy-paste from pythonosc.UDPClient
        address = builder_dict.pop("address")
        builder_dict.pop("callback", None)
        builder_dict.pop("response_cls", None)

        builder = OscMessageBuilder(address=address)

        # Return as a message string
        for v in builder_dict.values():
            if v is None:
                continue
            if isinstance(v, bool):
                v = int(v)
            builder.add_arg(v)

        return builder.build()

    def stringify(self) -> str:
        """Converts the builder to an OSC message string."""
        # Convert the builder to a dictionary
        builder_dict = asdict(self)
        builder_dict.pop("callback", None)
        builder_dict.pop("response_cls", None)

        # Extract the values
        address: str = builder_dict.pop("address") + " "

        # Return as a message string
        for v in builder_dict.values():
            if isinstance(v, bool):
                v = int(v)
            if v is None:
                continue
            address += str(v) + " "

        return address[:-1]


@dataclass
class OSCSetCommand(OSCCommand):
    """A command that only performs set functions on the device."""


@dataclass
class OSCGetCommand(OSCCommand):
    """A command that only performs get functions on the device."""


# System settings


@dataclass
class SetDestIP(OSCGetCommand):
    """Sets the destination IP address (``destIp``) to where the device should
    send messages to, when it replies to a query or report internal state
    changes, etc. The board sets the ``destIp`` to the sender of this
    message.

    Until the board receives ``/setDestIp``, it sends nothing to the
    destination (except the broadcast
    :py:class:`~stepseries.responses.Booted`), so send this command first.
    When ``network.canSendMsgBeforeDestIp`` is enabled in the configuration,
    it sends to ``network.destIp`` from the start.

    To resolve the MAC address, the board sends one byte of UDP to port 9
    (discard) of the broadcast address and one byte to port 9 (discard) of
    the destination; a Mac answers with ICMP port unreachable, which has no
    effect on the board. To check that the board is alive, use a command
    with a reply such as :py:class:`~stepseries.commands.GetVersion`, not
    ``/setDestIp``.

    Set the destination IP address for the device's responses.

    Query replies, internal state reports, or command errors are sent to
    this destination IP. Typically this is the IP address of your
    computer. Upon receipt, the device will reply with a
    :py:class:`stepseries.responses.DestIP`. object.

    Until this command is sent, no OSC messages will be sent from the
    device with the exception being ``responses.Booted``. The
    `Config Tool`_ allows you to configure whether the device should
    wait for this command.

    Note: The library will return before
    :py:class:`stepseries.responses.DestIP` is received. This behavior
    will be changed in a future update.

    .. _Config Tool: http://ponoor.com/tools/step400-config/

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setDestIp", init=False)
    response_cls: responses.DestIP = field(default=responses.DestIP, init=False)


@dataclass
class GetVersion(OSCGetCommand):
    """Returns the firmware version burnt on the chip.

    Retrieve the current firmware version of the controller.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getVersion", init=False)
    response_cls: responses.Version = field(default=responses.Version, init=False)


@dataclass
class GetConfigName(OSCGetCommand):
    """Returns :py:class:`~stepseries.responses.ConfigName`: the configuration
    name, whether the microSD card could be used, whether a configuration
    file was opened and parsed, and the path of the file.

    Retrieve the name of the microSD config file on the controller.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getConfigName", init=False)
    response_cls: responses.ConfigName = field(default=responses.ConfigName, init=False)


@dataclass
class ReportError(OSCSetCommand):
    """Enables or disables the automatic message notification for
    :py:class:`~stepseries.responses.ErrorCommand` and
    :py:class:`~stepseries.responses.ErrorOSC`.

    Enable or disable automatic reports for command errors.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/reportError", init=False)
    response_cls: Tuple[responses.ErrorCommand, responses.ErrorOSC] = field(
        default_factory=lambda: (responses.ErrorCommand, responses.ErrorOSC),
        init=False,
    )
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class SetConfigName(OSCSetCommand):
    """Sets the configuration name stored in the device. This is a
    user-editable label for identifying configurations and is distinct from
    the on-disk filename.

    The name changes only in the board until it is saved with
    :py:class:`~stepseries.commands.SaveConfig`:
    :py:class:`~stepseries.commands.GetConfigName` returns the new name at
    once, but a restart before the save brings back the name in the
    configuration file.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setConfigName", init=False)
    configName: str
    """Configuration name string"""


@dataclass
class SaveConfig(OSCGetCommand):
    """Saves the current running configuration to the microSD card as a JSON
    file. The file is the one read at start-up, or ``/config.txt`` if no
    file was read. The path can be changed with ``F<path>`` over USB serial.

    The configuration is written to a hidden temporary file ``.<name>.tmp``
    in the same folder first, and the saved file is replaced only after that
    has been written. A save that fails while the temporary file is being
    written leaves the saved file as it was.

    The card is checked only at start-up. With no usable card at start-up (a
    card inserted afterwards, or an exFAT card) the reply is ``No SD card``;
    with a card removed after start-up, a full card or a missing folder it
    is ``SD open failed``. The saved configuration is applied at the next
    start-up.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/saveConfig", init=False)
    response_cls: Tuple[responses.SaveConfig, responses.ErrorSaveConfig] = field(
        default_factory=lambda: (responses.SaveConfig, responses.ErrorSaveConfig),
        init=False,
    )


@dataclass
class ResetDevice(OSCSetCommand):
    """Resets the entire device. A programmatic version of physically pressing
    the RESET button.

    After the restart, :py:class:`~stepseries.responses.Booted` is sent with
    ``resetCause`` 5 (software reset).

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/resetDevice", init=False)
    response_cls: responses.Booted = field(default=responses.Booted, init=False)


# Motor driver settings


@dataclass
class SetMicrostepMode(OSCSetCommand):
    """Sets the microstepping mode. In the constant-current control mode
    (current mode), only full-step to 1/16 microstep is available.

    The motor must be HiZ. A motor holding its position is not HiZ: send
    :py:class:`~stepseries.commands.SoftHiZ` or
    :py:class:`~stepseries.commands.HardHiZ` first, otherwise
    ``MotorNotHiZ`` is replied and nothing is applied. On STEP400 in the
    current mode, a step mode finer than 1/16 replies ``CommandIgnored``.

    A value outside 0-7 is not rejected: it is converted to 8 bits and then
    limited to 0-7 (-1 becomes 7, 256 becomes 0).

    Voltage mode allows microstepping up to 1/128 which is also the
    default. Current mode only allows microstepping up to 1/16.

    +-----------------+------------+
    |Executable Timing|High Z state|
    +-----------------+------------+
    """

    address: str = field(default="/setMicrostepMode", init=False)
    motorID: int
    """Motor ID"""
    STEP_SEL: int
    """Microstepping mode

    The microstep mode to run the motor at.
    """


@dataclass
class GetMicrostepMode(OSCGetCommand):
    """Gets the mode of microstepping. See
    :py:class:`~stepseries.commands.SetMicrostepMode` for STEP_SEL.

    Retrieves the configured microstepping mode for a motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getMicrostepMode", init=False)
    response_cls: responses.MicrostepMode = field(
        default=responses.MicrostepMode, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class EnableLowSpeedOptimize(OSCSetCommand):
    """Enable/disable low speed optimization feature which compensate phase
    current distortion at a very low speed using a small driving voltage.
    When this optimization is enabled, speed profile minimum speed (``Min
    speed``) is force to zero. Only work with voltage mode. See data sheets
    for details.

    Enable or disable low speed optimization.

    At very low speeds with minimal drive voltage, motors tend to have
    difficulty maintaining smooth operation due to phase current
    distortion. This optimizer attempts to compensate for that. When
    enabled, the minimum speed of the speed profile is forced to zero.

    See the datasheet for more details.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/enableLowSpeedOptimize", init=False)
    response_cls: responses.LowSpeedOptimizeThreshold = field(
        default=responses.LowSpeedOptimizeThreshold, init=False
    )
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the optimizer."""


@dataclass
class SetLowSpeedOptimizeThreshold(OSCSetCommand):
    """Set the threshold for phase current distortion compensation at very low
    speed. For details, refer to "Low speed optimization" section in the
    corresponding datasheet.

    No reply is sent. Read the value back with
    :py:class:`~stepseries.commands.GetLowSpeedOptimizeThreshold`.

    While the low speed optimization is enabled, the motor must be stopped
    or HiZ; a turning motor replies ``MotorNotStopped`` and nothing is
    applied.

    At very low speeds with minimal drive voltage, motors tend to have
    difficulty maintaining smooth operation due to phase current
    distortion. This optimizer attempts to compensate for that.

    .. note:: Make sure to enable this optimizer with
        :py:class:`stepseries.commands.EnableLowSpeedOptimize`.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setLowSpeedOptimizeThreshold", init=False)
    motorID: int
    """Motor ID"""
    lowSpeedOptimizationThreshold: float
    """Low speed optimization threshold"""


@dataclass
class GetLowSpeedOptimizeThreshold(OSCGetCommand):
    """Gets the current value of the low speed optimization threshold.

    Retrieve the low speed optimization threshold.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getLowSpeedOptimizeThreshold", init=False)
    response_cls: responses.LowSpeedOptimizeThreshold = field(
        default=responses.LowSpeedOptimizeThreshold, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class EnableBusyReport(OSCSetCommand):
    """Automatically sends out notification if the BUSY status of the specified
    motor has changed. The notification message is same as the response from
    :py:class:`~stepseries.commands.GetBusy` command.

    Enable or disable the automatic reporting of busy status changes.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableBusyReport", init=False)
    response_cls: responses.Busy = field(default=responses.Busy, init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class GetBusy(OSCGetCommand):
    """Returns the BUSY state of the specified motor.

    Retrieve the busy status of a motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getBusy", init=False)
    response_cls: responses.Busy = field(default=responses.Busy, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class EnableHiZReport(OSCSetCommand):
    """Following message is sent automatically when there is a change in the
    High Z (high impedance) state of the specified motor.

    Enable or disable the automatic reporting of HiZ status changes.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableHizReport", init=False)
    response_cls: responses.HiZ = field(default=responses.HiZ, init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class GetHiZ(OSCGetCommand):
    """Requests the High Z (high impedance) state of the specified motor.

    Retrieve the HiZ status of a motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getHiZ", init=False)
    response_cls: responses.HiZ = field(default=responses.HiZ, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class EnableDirReport(OSCSetCommand):
    """Following message is sent automatically when there is a change in the
    direction of the specified motor.

    Enable or disable the automatic reporting of direction changes.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableDirReport", init=False)
    response_cls: responses.Dir = field(default=responses.Dir, init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class GetDir(OSCGetCommand):
    """Requests the direction of the specified motor.

    Retrieve the current direction of a motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getDir", init=False)
    response_cls: responses.Dir = field(default=responses.Dir, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class EnableMotorStatusReport(OSCSetCommand):
    """Following message will be sent automatically when there is conditional
    change in the operating status (MOT_STATUS) of the specified motor. The
    response message is same as the reply from the
    :py:class:`~stepseries.commands.GetMotorStatus` command.

    Enable or disable the automatic reporting of motor op changes.

    The reports are sent when the motor changes its current op like
    acceleration, constant speed, deceleration or stopping.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableMotorStatusReport", init=False)
    response_cls: responses.MotorStatus = field(
        default=responses.MotorStatus, init=False
    )
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class GetMotorStatus(OSCGetCommand):
    """Gets the operating status (MOT_STATUS) of the specified motor.

    Retrieve the current op status of a motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getMotorStatus", init=False)
    response_cls: responses.MotorStatus = field(
        default=responses.MotorStatus, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class SetPositionReportInterval(OSCSetCommand):
    """Send the current position (``ABS_POS``) of the specified motor with the
    specified interval. Disabled with the interval 0.

    When this function enabled, ``/setPositionListReportInterval`` will be
    automatically disabled and stop the transmitting.

    An interval above 65535 replies ``CommandIgnored`` and nothing is
    applied. A negative interval disables the report, as 0.

    Periodically send the current position of a motor.

    When enabled,
    :py:class:`stepseries.commands.SetPositionListReportInterval` will
    be disabled.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setPositionReportInterval", init=False)
    response_cls: responses.Position = field(default=responses.Position, init=False)
    motorID: int
    """Motor ID"""
    interval: int
    """transmit interval

    Time interval between reports.

    When set to 0, this reporting is disabled.
    """
    callback: Optional[Callable[..., None]] = None


@dataclass
class SetPositionListReportInterval(OSCSetCommand):
    """Send a single message with a list of the current position (``ABS_POS``)
    of all motors with the specified interval. Disabled with the interval 0.

    When this function enabled, ``/setPositionReportInterval`` will be
    disabled automatically for all motors and stop the transmitting.

    An interval above 65535 replies ``CommandIgnored`` with the motor ID 255
    and nothing is applied. A negative interval disables the report, as 0.

    Periodically send the current positions of all motors.

    When enabled,
    :py:class:`stepseries.commands.SetPositionReportInterval` will
    be disabled.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setPositionListReportInterval", init=False)
    response_cls: responses.PositionList = field(
        default=responses.PositionList, init=False
    )
    interval: int
    """transmit interval

    Time interval between reports.

    When set to 0, this reporting is disabled.
    """
    callback: Optional[Callable[..., None]] = None


@dataclass
class GetAdcVal(OSCGetCommand):
    """Acquires ADC_OUT register values from the PowerSTEP01 chip. This
    register stores 5-bit AD-converted voltage reading from ADC pin. This
    pin is pull-upped with 10kOhm resistor and wired to LIMITSW connector.

    STEP400 only. The firmware also accepts the command on STEP800, but it
    is not meaningful there.

    Retrieves ``ADC_OUT`` register values for a motor.

    ``ADC_OUT`` stores the 5-bit AD-converted voltage reading from the
    ADC pin on the motor driver chip. In the STEP400, this pin is pulled
    up with a 10kΩ resistor wired directly to the LIMITSW connector. In
    the STEP800, this pin is tied to GND and will always be 0V.

    .. note:: This command is only meant for debugging purposes. Most
        users should avoid this command.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getAdcVal", init=False)
    response_cls: responses.AdcVal = field(default=responses.AdcVal, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class GetStatus(OSCGetCommand):
    """Gets the STATUS of the motor driver (PowerSTEP01 for STEP400/L6470 for
    STEP800). The STATUS includes the status of the motor, alarms and
    switches.

    Refer to "STATUS" in the data sheet for the information contained in the
    registers. Some of bits are latched and reset when STATUS registers are
    read out. Because the device firmware constantly obtains the STATUS
    values, these values are immediately reset. It is possible to set up
    these events to be reported separately, so please use those commands.

    This command does not clear the latched flags; only the status poll of
    the firmware (every 5 ms) does.

    Retrieves the status of the motor driver chip on the device.

    This status includes the op status of the motor, alarms and,
    switches.

    .. note:: This command is only meant for debugging purposes. Most
        users should avoid this command.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getStatus", init=False)
    response_cls: responses.Status = field(default=responses.Status, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class GetConfigRegister(OSCGetCommand):
    """Acquires the CONFIG register value from the motor driver (PowerSTEP01 or
    L6470). The information stored in CONFIG register includes motor, alarm
    and switch status.

    The CONFIG register stores various settings for the motor driver. Please
    refer the datasheet of the PowerSTEP01/L6470 for detail.

    Retrieves the CONFIG register values for a motor.

    This register stores information about motor, alaram, and switch
    statuses.

    .. note:: This command is only meant for debugging purposes. Most
        users should avoid this command.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getConfigRegister", init=False)
    response_cls: responses.ConfigRegister = field(
        default=responses.ConfigRegister, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class ResetMotorDriver(OSCSetCommand):
    """Resets the motor driver (PowerSTEP01/L6470) and rewrites the setting.

    With the electromagnetic brake enabled, the command is accepted only
    while the brake is engaged or after
    :py:class:`~stepseries.commands.Free` (the motor is HiZ); otherwise it
    replies ``CommandIgnored``. When it is accepted (also with the brake
    disabled), it cancels pending motion and the servo mode. A command that
    is refused (``CommandIgnored``) cancels nothing.

    Resets the specified motor driver chip and resets defaults.

    .. note:: This command is only meant for debugging purposes. Most
        users should avoid this command.

    ``Deprecated``

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/resetMotorDriver", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class GetStatusList(OSCGetCommand):
    """Gets the STATUS registers of all motors at once. See
    :py:class:`~stepseries.commands.GetStatus` for the contents of the
    register.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getStatusList", init=False)
    response_cls: responses.StatusList = field(default=responses.StatusList, init=False)


# Alarm settings


@dataclass
class EnableUvloReport(OSCSetCommand):
    """Set the notification message when UVLO (Undervoltage Lockout) occurs in
    the specified motor driver. UVLO occurs when the supplied voltage to the
    motor driver falls below the UVLO turn-off threshold voltage, with or
    without notification. In this state, the motor cannot be operated. It
    will be reset when the supply voltage is above the UVLO turn-on
    threshold.

    These thresholds are different between STEP400(PowerSTEP01) and
    STEP800(L6470). For details, please refer to the corresponding
    datasheets.

    Enable or disable the automatic reporting of undervoltage events.

    This report is enabled by default.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableUvloReport", init=False)
    response_cls: responses.Uvlo = field(default=responses.Uvlo, init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class GetUvlo(OSCGetCommand):
    """Gets the current state of UVLO

    Retrieves the current state of UVLO.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getUvlo", init=False)
    response_cls: responses.Uvlo = field(default=responses.Uvlo, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class EnableThermalStatusReport(OSCSetCommand):
    """Sends a notification message when a change in the temperature status
    (thermalStatus) of the specified motor driver is detected. On bridge
    shutdown or device shutdown, the motor state will automatically enter
    High Z state with or without notification.

    Enable or disable the automatic reporting of thermal statuses.

    Thermal status events are sent whenever the motor driver exceeds
    certain temperature thresholds. Note that these thresholds are
    different between the STEP400 and STEP800.

    Two thresholds will automatically shut down the driver or device
    when crossed and the corresponding motor(s) will be placed into a
    HiZ state with or without notification. It is HIGHLY recommended to
    put the included heatsinks on each motor driver chip to avoid
    hitting these thermal thresholds.

    This report is enabled by default.

    **STEP400:**

    **STEP800:**

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableThermalStatusReport", init=False)
    response_cls: responses.ThermalStatus = field(
        default=responses.ThermalStatus, init=False
    )
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class GetThermalStatus(OSCGetCommand):
    """Gets the current condition of the ThermalStatus. Thermal status
    thresholds are different between STEP400(PowerSTEP01) and
    STEP800(L6470).

    In the bridge shutdown and device shutdown states, the motor goes into
    the High Z state with or without notification.

    Retrieves the thermal status of motor.

    Note that these thresholds are different between the STEP400 and
    STEP800.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getThermalStatus", init=False)
    response_cls: responses.ThermalStatus = field(
        default=responses.ThermalStatus, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class EnableOverCurrentReport(OSCSetCommand):
    """Set to send a notification when the specified motor driver goes into an
    overcurrent state (OCD, Over Current Detection). When overcurrent is
    detected, the device automatically enters High Z state regardless of
    whether a notification being sent. The threshold can be set with
    :py:class:`~stepseries.commands.SetOverCurrentThreshold`.

    Enable or disable the automatic reporting of overcurrent events.

    Overcurrent events are sent whenever the motor driver exceeds the
    configured threshold. This threshold can be set using
    :py:class:`stepseries.commands.SetOverCurrentThreshold`.

    When overcurrent draw is detected, the device automatically enters a
    HiZ state with or without notification.

    This report is enabled by default.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableOverCurrentReport", init=False)
    response_cls: responses.OverCurrent = field(
        default=responses.OverCurrent, init=False
    )
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class SetOverCurrentThreshold(OSCSetCommand):
    """Sets the overcurrent threshold. The setting value range and
    corresponding currents are different between STEP400(PowerSTEP01) and
    STEP800(L6470).

    A value above the range is not rejected; it wraps around: the value
    after the maximum is 0 (on STEP800, 16 becomes 0 and 17 becomes 1).

    Sets the overcurrent detection threshold.

    Note that these thresholds are different between the STEP400 and
    STEP800.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setOverCurrentThreshold", init=False)
    motorID: int
    """Motor ID"""
    OCD_TH: int
    """Overcurrent detection threshold

    **STEP400:**

    **STEP800:**
    """


@dataclass
class GetOverCurrentThreshold(OSCGetCommand):
    """Get the threshold of overcurrent.

    Retrieve the overcurrent threshold for a motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getOverCurrentThreshold", init=False)
    response_cls: responses.OverCurrentThreshold = field(
        default=responses.OverCurrentThreshold, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class EnableStallReport(OSCSetCommand):
    """The threshold can be set by
    :py:class:`~stepseries.commands.SetStallThreshold`. When the stall is
    detected by the specified motor driver, the following message is sent
    automatically.

    Enable or disable the automatic reporting of stall events.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableStallReport", init=False)
    response_cls: responses.Stall = field(default=responses.Stall, init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class SetStallThreshold(OSCSetCommand):
    """Sets the threshold for stall detection. The setting value range and
    corresponding currents are different between STEP400(PowerSTEP01) and
    STEP800(L6470).

    Stall detection lets the driver detect, from the motor current, that the
    motor can no longer turn against the load. Find a threshold
    (``/setStallThreshold``) as close as possible to, and slightly above,
    the current actually flowing. A small loss of steps cannot be detected,
    but a large position error may be.

    A value above the range is not rejected; it wraps around: the value
    after the maximum is 0 (on STEP800, 128 becomes 0 and 129 becomes 1).

    Note that these thresholds are different between the STEP400 and
    STEP800.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setStallThreshold", init=False)
    motorID: int
    """Motor ID"""
    STALL_TH: int
    """Stall detection threshold

    **STEP400:**

    **STEP800:**
    """


@dataclass
class GetStallThreshold(OSCGetCommand):
    """Gets the stall detection threshold.

    Retrieve the stall threshold for a motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getStallThreshold", init=False)
    response_cls: responses.StallThreshold = field(
        default=responses.StallThreshold, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class SetProhibitMotionOnHomeSw(OSCSetCommand):
    """Prohibits any motion commands towards the origin point when the HOME
    switch is activated. The direction to the origin point can be configured
    through the configuration tool or by the ``/setHomingDirection``
    command.

    Prohibit motion towards the homing direction when the home sensor is
    activated.

    The direction to the origin point can be configured using the
    `Config Tool`_ or with
    :py:class:`stepseries.commands.SetHomingDirection`.

    .. _Config Tool: http://ponoor.com/tools/step400-config/

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setProhibitMotionOnHomeSw", init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, disable motion in the origin direction."""


@dataclass
class GetProhibitMotionOnHomeSw(OSCGetCommand):
    """Returns whether the motion command towards the origin point is
    prohibited when the HOME switch is activated.

    Retrieve if motion towards the homing direction is disabled when the
    home switch is activated.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getProhibitMotionOnHomeSw", init=False)
    response_cls: responses.ProhibitMotionOnHomeSw = field(
        default=responses.ProhibitMotionOnHomeSw, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class SetProhibitMotionOnLimitSw(OSCSetCommand):
    """Prohibits any motion commands towards the leaving direction from origin
    point, when the LIMIT switch is activated. The direction to the origin
    point can be configured through the configuration tool or by the
    ``/setHomingDirection`` command.

    Prohibit motion in the opposite direction of the homing direction
    when the limit sensor is activated.

    The direction to the origin point can be configured using the
    `Config Tool`_ or with
    :py:class:`stepseries.commands.SetHomingDirection`.

    ``STEP400 Only``

    .. _Config Tool: http://ponoor.com/tools/step400-config/

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setProhibitMotionOnLimitSw", init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, disable motion in the LIMIT switch direction."""


@dataclass
class GetProhibitMotionOnLimitSw(OSCGetCommand):
    """Returns whether the motion command towards reverse direction to the
    origin point is prohibited when the LIMIT switch is activated.

    Retrieve if motion in the opposite of the homing direction is
    disabled when the limit switch is activated.

    ``STEP400 Only``

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getProhibitMotionOnLimitSw", init=False)
    response_cls: responses.ProhibitMotionOnLimitSw = field(
        default=responses.ProhibitMotionOnLimitSw, init=False
    )
    motorID: int
    """Motor ID"""


# Voltage and current mode settings


@dataclass
class SetVoltageMode(OSCSetCommand):
    """Switches the specified motor to the voltage drive mode.

    Note: This command is only available in STEP400. STEP800 is always in
    this voltage mode and cannot change.

    Switch a specific motor into voltage mode.

    .. note:: The STEP800 is always in voltage mode and cannot be
        switched.

    +-----------------+------------+
    |Executable Timing|High Z state|
    +-----------------+------------+
    """

    address: str = field(default="/setVoltageMode", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetKval(OSCSetCommand):
    """Sets the four KVALs together.

    A value outside 0-255 is not rejected: it is limited to 0-255.

    On STEP400 in the current mode only the stored setting changes;
    :py:class:`~stepseries.commands.SetVoltageMode` writes it to the
    registers.

    Sets the configuration for all four KVAL parameters.

    KVAL only applies when the motor controller is in voltage mode. This
    goes without saying KVAL always applies on the STEP800.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setKval", init=False)
    motorID: int
    """Motor ID"""
    holdKVAL: int
    """KVAL when stopped

    KVAL for holding the motor's position.
    """
    runKVAL: int
    """KVAL in constant speed operation

    KVAL for maintaining the motor's speed.
    """
    accKVAL: int
    """KVAL during acceleration

    KVAL for accelerating the motor's speed.
    """
    decKVAL: int
    """KVAL during deceleration

    KVAL for decelerating the motor's speed.
    """


@dataclass
class GetKval(OSCGetCommand):
    """Get the four KVALs together.

    With the electromagnetic brake enabled and the voltage mode, KVAL_HOLD
    is raised to at least half of KVAL_RUN whenever the motor is energized
    again (from engaged, engaging or after
    :py:class:`~stepseries.commands.Free`), and this command returns the
    raised value. In the current mode TVAL_HOLD is raised instead.

    Retrieves the four KVAL parameters for a specified motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getKval", init=False)
    response_cls: responses.Kval = field(default=responses.Kval, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetBemfParam(OSCSetCommand):
    """Sets BEMF compensation parameter register. For the values for each
    parameter, refer voltage mode and current mode.

    The outputs must be HiZ; otherwise ``MotorNotHiZ`` is replied and
    nothing is applied.

    A value outside the range is not rejected: INT_SPEED is limited to
    0-16383 and the other parameters to 0-255.

    BEMF only applies when the motor controller is in voltage mode. This
    goes without saying BEMF always applies on the STEP800.

    +-----------------+------------+
    |Executable Timing|High Z state|
    +-----------------+------------+
    """

    address: str = field(default="/setBemfParam", init=False)
    motorID: int
    """Motor ID"""
    INT_SPEED: int
    """INT_SPEED register value"""
    ST_SLP: int
    """ST_SLP register value"""
    FN_SLP_ACC: int
    """FN_SLP_ACC register value"""
    FN_SLP_DEC: int
    """FN_SLP_DEC register value"""


@dataclass
class GetBemfParam(OSCGetCommand):
    """Get register values for the BEMF parameter.

    Retrieves the BEMF compensation register.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getBemfParam", init=False)
    response_cls: responses.BemfParam = field(default=responses.BemfParam, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetHoldKval(OSCSetCommand):
    """Sets only the hold KVAL value.

    A value outside 0-255 is not rejected: it is limited to 0-255.

    On STEP400 in the current mode only the stored setting changes;
    :py:class:`~stepseries.commands.SetVoltageMode` writes it to the
    registers.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setHoldKval", init=False)
    motorID: int
    """Motor ID"""
    holdKVAL: int
    """KVAL when stopped"""


@dataclass
class SetRunKval(OSCSetCommand):
    """Sets only the run KVAL value.

    A value outside 0-255 is not rejected: it is limited to 0-255.

    On STEP400 in the current mode only the stored setting changes;
    :py:class:`~stepseries.commands.SetVoltageMode` writes it to the
    registers.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setRunKval", init=False)
    motorID: int
    """Motor ID"""
    runKVAL: int
    """KVAL in constant speed operation"""


@dataclass
class SetAccKval(OSCSetCommand):
    """Sets only the acceleration KVAL value.

    A value outside 0-255 is not rejected: it is limited to 0-255.

    On STEP400 in the current mode only the stored setting changes;
    :py:class:`~stepseries.commands.SetVoltageMode` writes it to the
    registers.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setAccKval", init=False)
    motorID: int
    """Motor ID"""
    accKVAL: int
    """KVAL during acceleration"""


@dataclass
class SetDecKval(OSCSetCommand):
    """Sets only the deceleration KVAL value.

    A value outside 0-255 is not rejected: it is limited to 0-255.

    On STEP400 in the current mode only the stored setting changes;
    :py:class:`~stepseries.commands.SetVoltageMode` writes it to the
    registers.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setDecKval", init=False)
    motorID: int
    """Motor ID"""
    decKVAL: int
    """KVAL during deceleration"""


@dataclass
class SetCurrentMode(OSCSetCommand):
    """Switches the specified motor to the current drive mode.

    The PowerSTEP01 current mode goes up to 1/16 microsteps: a finer
    microstep mode is lowered to 1/16, and the stored setting
    (:py:class:`~stepseries.commands.SetMicrostepMode`,
    ``driverSettings.stepMode``) is changed with it.

    Switch a specific motor into current mode.

    ``STEP400 Only``

    .. note:: The STEP800 is always in voltage mode and cannot be
        switched.

    +-----------------+------------+
    |Executable Timing|High Z state|
    +-----------------+------------+
    """

    address: str = field(default="/setCurrentMode", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetTval(OSCSetCommand):
    """Sets the four TVALs together. In STEP400, the TVAL is as follows.

    A value outside 0-64 is not rejected: it is limited to 0-64. The upper
    limit 64 (about 5 A) is a safety limit of the firmware.

    In the voltage mode only the stored setting changes;
    :py:class:`~stepseries.commands.SetCurrentMode` writes it to the
    registers.

    Sets the configuration for all four TVAL parameters.

    TVAL only applies when the motor controller is in current mode. This
    goes without saying TVAL never applies on the STEP800.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setTval", init=False)
    motorID: int
    """Motor ID"""
    holdTVAL: int
    """TVAL when stopped

    TVAL for holding the motor's position.
    """
    runTVAL: int
    """TVAL in constant speed operation

    TVAL for maintaining the motor's speed.
    """
    accTVAL: int
    """TVAL during acceleration

    TVAL for accelerating the motor's speed.
    """
    setDecTVAL: int
    """TVAL during deceleration

    TVAL for decelerating the motor's speed.
    """


@dataclass
class GetTval(OSCGetCommand):
    """Get the four TVAL types together.

    With the electromagnetic brake enabled and the current mode, TVAL_HOLD
    is raised to at least half of TVAL_RUN whenever the motor is energized
    again (from engaged, engaging or after
    :py:class:`~stepseries.commands.Free`), and this command returns the
    raised value. In the voltage mode KVAL_HOLD is raised instead.

    Retrieves the configuration for all four TVAL parameters.

    ``STEP400 Only``

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getTval", init=False)
    response_cls: responses.Tval = field(default=responses.Tval, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class GetTval_mA(OSCGetCommand):
    """Get the four TVAL types together. Not in register values but in the
    actual current values in [mA].

    Retrieves the configuration for all four TVAL parameters.

    Unlike :py:class:`stepseries.commands.GetTval`, this returns the
    actual current values (in mA), not the register values.

    ``STEP400 Only``

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getTval_mA", init=False)
    response_cls: responses.Tval_mA = field(default=responses.Tval_mA, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetDecayModeParam(OSCSetCommand):
    """Sets registers for the current control algorithm parameters. For the
    each register values, refer the datasheet of the PowerSTEP01.

    The outputs must be HiZ; otherwise ``MotorNotHiZ`` is replied and
    nothing is applied.

    TON_MIN and TOFF_MIN are 7 bit (0-127): a value outside it replies
    ``CommandIgnored`` and nothing is applied. A T_FAST outside 0-255 is
    limited to 0-255.

    ``STEP400 Only``

    Decay mode only applies when the motor controller is in current
    mode. This goes without saying decay mode never applies on the
    STEP800.

    +-----------------+------------+
    |Executable Timing|High Z state|
    +-----------------+------------+
    """

    address: str = field(default="/setDecayModeParam", init=False)
    motorID: int
    """Motor ID"""
    T_FAST: int
    """T_FAST register value"""
    TON_MIN: int
    """TON_MIN register value"""
    TOFF_MIN: int
    """TOFF_MIN register value"""


@dataclass
class GetDecayModeParam(OSCGetCommand):
    """Retrieves the register values for the current control algorithm
    parameters.

    ``STEP400 Only``

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getDecayModeParam", init=False)
    response_cls: responses.DecayModeParam = field(
        default=responses.DecayModeParam, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class SetHoldTval(OSCSetCommand):
    """Sets only the hold TVAL value.

    A value outside 0-64 is not rejected: it is limited to 0-64. The upper
    limit 64 (about 5 A) is a safety limit of the firmware.

    In the voltage mode only the stored setting changes;
    :py:class:`~stepseries.commands.SetCurrentMode` writes it to the
    registers.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setHoldTval", init=False)
    motorID: int
    """Motor ID"""
    holdTVAL: int
    """TVAL when stopped"""


@dataclass
class SetRunTval(OSCSetCommand):
    """Sets only the run TVAL value.

    A value outside 0-64 is not rejected: it is limited to 0-64. The upper
    limit 64 (about 5 A) is a safety limit of the firmware.

    In the voltage mode only the stored setting changes;
    :py:class:`~stepseries.commands.SetCurrentMode` writes it to the
    registers.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setRunTval", init=False)
    motorID: int
    """Motor ID"""
    runTVAL: int
    """TVAL in constant speed operation"""


@dataclass
class SetAccTval(OSCSetCommand):
    """Sets only the acceleration TVAL value.

    A value outside 0-64 is not rejected: it is limited to 0-64. The upper
    limit 64 (about 5 A) is a safety limit of the firmware.

    In the voltage mode only the stored setting changes;
    :py:class:`~stepseries.commands.SetCurrentMode` writes it to the
    registers.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setAccTval", init=False)
    motorID: int
    """Motor ID"""
    accTVAL: int
    """TVAL during acceleration"""


@dataclass
class SetDecTval(OSCSetCommand):
    """Sets only the deceleration TVAL value.

    A value outside 0-64 is not rejected: it is limited to 0-64. The upper
    limit 64 (about 5 A) is a safety limit of the firmware.

    In the voltage mode only the stored setting changes;
    :py:class:`~stepseries.commands.SetCurrentMode` writes it to the
    registers.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setDecTval", init=False)
    motorID: int
    """Motor ID"""
    decTVAL: int
    """TVAL during deceleration"""


# Speed profile


@dataclass
class SetSpeedProfile(OSCSetCommand):
    """Sets the acc, dec, and maxSpeed of the speed profile together.

    The speed profile is the set of acceleration, deceleration and maximum
    speed held in the motor driver. It is not sent with each command: it
    applies to every motion after it is written
    (:py:class:`~stepseries.commands.Run`,
    :py:class:`~stepseries.commands.GoTo` and so on). The minimum speed is
    set separately with :py:class:`~stepseries.commands.SetMinSpeed`.

    ACC and DEC are rounded to the nearest register value, so the written
    value can differ by 1 LSB. MAX_SPEED alone is writable at any time, but
    nothing is written to a motor that replies with ``MotorNotStopped``. A
    value outside the range is limited by the driver library. On STEP400, a
    maximum speed of 0 is written as 1 (the register value 0 is reserved).

    Sets multiple speed profile settings at once.

    Acceleration, deceleration and max speed can all be set at once
    using this command.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/setSpeedProfile", init=False)
    motorID: int
    """Motor ID"""
    acc: float
    """acceleration"""
    dec: float
    """deceleration"""
    maxSpeed: float
    """maximum speed"""


@dataclass
class GetSpeedProfile(OSCGetCommand):
    """Gets the acc, dec, and maxSpeed of the speed profile together.

    Retrieves all three speed profile settings.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getSpeedProfile", init=False)
    response_cls: responses.SpeedProfile = field(
        default=responses.SpeedProfile, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class SetFullstepSpeed(OSCSetCommand):
    """Sets the threshold at which the microstepping mode automatically
    switches to full-step mode.

    A value above the range is limited to 15625 step/s by the driver
    library. A value from 0 up to the lower end of the range is written as
    the lower end (7.63 step/s). A negative value below about -7.6 is not
    limited to the lower end: the driver library converts it to a huge
    unsigned number and limits that to the maximum, so it becomes 15625
    step/s.

    Sets the threshold when microstepping switches to full stepping.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setFullstepSpeed", init=False)
    motorID: int
    """Motor ID"""
    fullstepSpeed: float
    """threshold

    Full-step speed.
    """


@dataclass
class GetFullstepSpeed(OSCGetCommand):
    """Gets the threshold at which the microstepping mode automatically
    switches to full-step mode.

    Retrieves the switch threshold of microstepping to fullstepping.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getFullstepSpeed", init=False)
    response_cls: responses.FullstepSpeed = field(
        default=responses.FullstepSpeed, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class SetMaxSpeed(OSCSetCommand):
    """Set the maximum speed of the speed profile

    A value outside the range is limited by the driver library. On STEP400,
    a maximum speed of 0 is written as 1 (the register value 0 is reserved).

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setMaxSpeed", init=False)
    motorID: int
    """Motor ID"""
    maxSpeed: float
    """maximum speed"""


@dataclass
class SetAcc(OSCSetCommand):
    """Sets the acceleration of the speed profile.

    The value is rounded to the nearest register value, so the written value
    can differ by 1 LSB. A value outside the range is limited by the driver
    library.

    The motor must be stopped or HiZ; a turning motor replies
    ``MotorNotStopped`` and keeps its old value.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/setAcc", init=False)
    motorID: int
    """Motor ID"""
    acc: float
    """acceleration"""


@dataclass
class SetDec(OSCSetCommand):
    """Sets the deceleration of the speed profile.

    The value is rounded to the nearest register value, so the written value
    can differ by 1 LSB. A value outside the range is limited by the driver
    library.

    The motor must be stopped or HiZ; a turning motor replies
    ``MotorNotStopped`` and keeps its old value.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/setDec", init=False)
    motorID: int
    """Motor ID"""
    dec: float
    """deceleration"""


@dataclass
class SetMinSpeed(OSCSetCommand):
    """Set the speed profile minimum speed. This value is also used for the
    motor speed of :py:class:`~stepseries.commands.ReleaseSw`. When Low
    speed optimization
    (:py:class:`~stepseries.commands.EnableLowSpeedOptimize`) is enabled,
    the minimum speed of the speed profile is set to zero.

    While the low speed optimization is disabled, the motor must be stopped
    or HiZ; a turning motor replies ``MotorNotStopped`` and keeps its old
    value. While it is enabled, only the saved value changes and no error is
    sent.

    A value above the range is limited to 976.3 step/s by the driver
    library. A negative value below about -0.24 is not limited to 0: the
    driver library converts it to a huge unsigned number and limits that to
    the maximum, so it becomes 976.3 step/s.

    If :py:class:`stepseries.commands.EnableLowSpeedOptimize` is
    enabled, the this is automatically set to zero.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/setMinSpeed", init=False)
    motorID: int
    """Motor ID"""
    minSpeed: float
    """Minimum speed"""


@dataclass
class GetMinSpeed(OSCGetCommand):
    """Return the speed profile minimum speed.

    Returns 0.0 for a motor with the low speed optimization enabled: the
    MIN_SPEED register then holds the optimization threshold (read it with
    :py:class:`~stepseries.commands.GetLowSpeedOptimizeThreshold`) and the
    actual minimum speed is 0. For a motor with the optimization disabled,
    it returns the MIN_SPEED register value of the driver in step/s.

    Retrieve the minimum speed of the speed profile.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getMinSpeed", init=False)
    response_cls: responses.MinSpeed = field(default=responses.MinSpeed, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class GetSpeed(OSCGetCommand):
    """Returns the current motor speed.

    Retrieve the current motor speed.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getSpeed", init=False)
    response_cls: responses.Speed = field(default=responses.Speed, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetSpeedProfileRaw(OSCSetCommand):
    """Sets the acc, dec, and maxSpeed of the speed profile using raw driver IC
    register values.

    A value outside the range is not rejected: it is converted to 16 bits
    (70000 becomes 4464) and then masked to the width of the register by the
    driver. The motor must be stopped or HiZ; a turning motor replies
    ``MotorNotStopped`` and keeps its old value.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/setSpeedProfileRaw", init=False)
    motorID: int
    """Motor ID"""
    acc: int
    """acceleration (raw register value)"""
    dec: int
    """deceleration (raw register value)"""
    maxSpeed: int
    """maximum speed (raw register value)"""


@dataclass
class GetSpeedProfileRaw(OSCGetCommand):
    """Gets the acc, dec, and maxSpeed of the speed profile as raw driver IC
    register values.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getSpeedProfileRaw", init=False)
    response_cls: responses.SpeedProfileRaw = field(
        default=responses.SpeedProfileRaw, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class SetMaxSpeedRaw(OSCSetCommand):
    """Sets the maximum speed of the speed profile using a raw register value.

    A value outside the range is not rejected: it is converted to 16 bits
    (70000 becomes 4464) and then masked to the width of the register by the
    driver.

    ``/setMaxSpeedRaw 0`` writes 0, also on STEP400.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setMaxSpeedRaw", init=False)
    motorID: int
    """Motor ID"""
    maxSpeed: int
    """maximum speed (raw register value)"""


@dataclass
class SetMinSpeedRaw(OSCSetCommand):
    """Sets the minimum speed of the speed profile using a raw register value.

    A value outside the range is not rejected: it is converted to 16 bits
    (70000 becomes 4464) and then masked to the width of the register by the
    driver. While the low speed optimization is disabled, the motor must be
    stopped or HiZ; a turning motor replies ``MotorNotStopped`` and keeps
    its old value. While it is enabled, only the saved value changes and no
    error is sent.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/setMinSpeedRaw", init=False)
    motorID: int
    """Motor ID"""
    minSpeed: int
    """minimum speed (raw register value)"""


@dataclass
class SetFullstepSpeedRaw(OSCSetCommand):
    """Sets the full-step speed threshold using a raw register value.

    A value outside the range is not rejected: it is converted to 16 bits
    (70000 becomes 4464) and then masked to the width of the register by the
    driver.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setFullstepSpeedRaw", init=False)
    motorID: int
    """Motor ID"""
    fullstepSpeed: int
    """full-step speed threshold (raw register value)"""


@dataclass
class SetAccRaw(OSCSetCommand):
    """Sets the acceleration of the speed profile using a raw register value.

    A value outside the range is not rejected: it is converted to 16 bits
    (70000 becomes 4464) and then masked to the width of the register by the
    driver. The motor must be stopped or HiZ; a turning motor replies
    ``MotorNotStopped`` and keeps its old value.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/setAccRaw", init=False)
    motorID: int
    """Motor ID"""
    acc: int
    """acceleration (raw register value)"""


@dataclass
class SetDecRaw(OSCSetCommand):
    """Sets the deceleration of the speed profile using a raw register value.

    A value outside the range is not rejected: it is converted to 16 bits
    (70000 becomes 4464) and then masked to the width of the register by the
    driver. The motor must be stopped or HiZ; a turning motor replies
    ``MotorNotStopped`` and keeps its old value.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/setDecRaw", init=False)
    motorID: int
    """Motor ID"""
    dec: int
    """deceleration (raw register value)"""


# Homing


@dataclass
class Homing(OSCSetCommand):
    """Start the homing movement. Move towards origin direction, stop when the
    HOME switch is activated. Then the motor reverses the direction and move
    slowly, halts when the HOME switch is not active anymore, then reset
    location to zero at the current point.

    This is equivalent to the following actions of executing
    :py:class:`~stepseries.commands.GoUntil` command, and after the motor
    stops on HOME switch activation, execute
    :py:class:`~stepseries.commands.ReleaseSw` command.

    The ``homingDirection`` and the ``homingSpeed`` can be set by
    :py:class:`~stepseries.commands.SetHomingDirection` and
    :py:class:`~stepseries.commands.SetHomingSpeed` commands, as well as
    configuring from the configuration tool.

    Time-out can be set for each of the ``/goUntil`` and ``/releaseSw``
    commands. The controller halts the motor movement if the sensor state
    has not changed during this time frame. The time-out values can be set
    from :py:class:`~stepseries.commands.SetGoUntilTimeout` and from the
    :py:class:`~stepseries.commands.SetReleaseSwTimeout` command.

    Depending on the state change on the homing movement, following response
    will be sent.

    The motor will start moving towards the origin point and then stop
    when the HOME switch activates. The motor will then slowly reverse
    until the HOME switch releases. The home point will be set to this
    point.

    This command is essentially the combined functionality of
    :py:class:`stepseries.commands.GoUntil` and
    :py:class:`stepseries.commands.ReleaseSw`.

    Homing direction and speed can be set with
    :py:class:`stepseries.commands.SetHomingDirection` and
    :py:class:`stepseries.commands.SetHomingSpeed`, respectively; or
    configured with the `Config Tool`_.

    If the motor does not reach the HOME switch before
    :py:class:`stepseries.commands.SetGoUntilTimeout` or release the
    HOME switch before
    :py:class:`stepseries.commands.SetReleaseSwTimeout`, then the
    controller will halt the motor's movements.

    .. _Config Tool: http://ponoor.com/tools/step400-config/

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/homing", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class GetHomingStatus(OSCGetCommand):
    """Returns current state of homing movement.

    Retrieve the homing status of a motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getHomingStatus", init=False)
    response_cls: responses.HomingStatus = field(
        default=responses.HomingStatus, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class SetHomingDirection(OSCSetCommand):
    """Sets the ``homingDirection`` for the
    :py:class:`~stepseries.commands.Homing` command. It can be also
    configured from the configuration tool.

    Sets the homing direction for homing.

    Can also be configured with the `Config Tool`_.

    .. _Config Tool: http://ponoor.com/tools/step400-config/

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setHomingDirection", init=False)
    motorID: int
    """Motor ID"""
    direction: bool
    """True or False, depending on your environment."""


@dataclass
class GetHomingDirection(OSCGetCommand):
    """Returns ``homingDirection`` parameter.

    Retrieve the homing direction for a motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getHomingDirection", init=False)
    response_cls: responses.HomingDirection = field(
        default=responses.HomingDirection, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class SetHomingSpeed(OSCSetCommand):
    """Sets the ``homingSpeed`` when executing the command
    :py:class:`~stepseries.commands.Homing`. It can be configured from the
    configuration tool.

    A value outside the range is not rejected: it is limited to 0-15610.

    Set the homing speed for a motor.

    Can also be configured with the `Config Tool`_.

    .. _Config Tool: http://ponoor.com/tools/step400-config/

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setHomingSpeed", init=False)
    motorID: int
    """Motor ID"""
    speed: float
    """homing speed

    Speed to run at.
    """


@dataclass
class GetHomingSpeed(OSCGetCommand):
    """Returns ``homingSpeed`` parameter.

    Retrieve the homing speed for a motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getHomingSpeed", init=False)
    response_cls: responses.HomingSpeed = field(
        default=responses.HomingSpeed, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class GoUntil(OSCSetCommand):
    """Move the motor at specified speed and direction. When the HOME switch
    turns on (the HOME switch terminal is closed), process ABS_POS register
    according to the ACT value. The motor will softStop afterwards, but if
    the SW_MODE is set to 0 in the
    :py:class:`~stepseries.commands.SetHomeSwMode` command, it will be a
    hardStop instead. This command will keep the motor to the BUSY state
    until it stops.

    The sign of the speed is the direction. A speed whose absolute value is
    above the range is limited to the largest register value (0xFFFFF, about
    15625 step/s) by the driver library.

    Run a motor until the HOME switch activates or times out.

    The motor will run at the speed and direction according to the
    ``speed`` parameter.

    By default, the motor will soft stop unless if
    :py:class:`stepseries.commands.SetSwMode` is set to 0.

    The timeout for this command can be set using
    :py:class:`stepseries.commands.SetGoUntilTimeout`.

    This command is not influenced by
    :py:class:`stepseries.commands.SetHomingSpeed` or
    :py:class:`stepseries.commands.SetHomingDirection`.

    The motor is kept in a BUSY state until this command finishes.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/goUntil", init=False)
    motorID: int
    """Motor ID"""
    ACT: bool
    """The action to take when the HOME switch activates.

    +-------+----------------------------------------------+
    |0      |Set the origin (home) position here           |
    +-------+----------------------------------------------+
    |1      |Copy the current position to the MARK register|
    +-------+----------------------------------------------+
    """
    speed: float
    """The direction and speed to run.

    Direction can be set by specifying a positive or negative value.
    """


@dataclass
class SetGoUntilTimeout(OSCSetCommand):
    """Sets the time-out duration when executing
    :py:class:`~stepseries.commands.GoUntil` command. If the sensor did not
    detect during this time frame, the controller will regard time-out and
    halts the movement. Specify 0 to disable the timeout. It can also be
    configured from the configuration tool.

    A negative value replies ``CommandIgnored`` and nothing is applied. The
    maximum is 2147483647. The automatic hard stop at the timeout is not
    sent to a motor whose driver is HiZ (the timeout error is still sent).

    If the HOME switch is not activated before this timeout, then the
    controller stops the motor's movements. Specify 0 to disable the
    timeout.

    Can also be configured with the `Config Tool`_.

    .. _Config Tool: http://ponoor.com/tools/step400-config/

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setGoUntilTimeout", init=False)
    motorID: int
    """Motor ID"""
    timeOut: int
    """Time-out duration

    How long to wait for the HOME switch to activate.
    """


@dataclass
class GetGoUntilTimeout(OSCGetCommand):
    """Returns the time-out duration when executing
    :py:class:`~stepseries.commands.GoUntil` command.

    Retrieve the timeout for :py:class:`stepseries.commands.GoUntil`.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getGoUntilTimeout", init=False)
    response_cls: responses.GoUntilTimeout = field(
        default=responses.GoUntilTimeout, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class ReleaseSw(OSCSetCommand):
    """Move at minimum speed (5[step/s] by default) in the specified direction
    until the HOME switch pin becomes open. Then it will process the ABS_POS
    register according to the value of ACT. The process of the ACT is same
    as the :py:class:`~stepseries.commands.GoUntil` command. Then halt the
    motor with hardStop.

    Move at a minimum speed until the HOME switch releases.

    On release, the controller will hard stop the motor and then process
    the motor's position according to ``ACT``.

    The timeout for this command can be set using
    :py:class:`stepseries.commands.SetReleaseSwTimeout`.

    This command is not influenced by
    :py:class:`stepseries.commands.SetHomingSpeed` or
    :py:class:`stepseries.commands.SetHomingDirection`.

    The motor is kept in a BUSY state until this command finishes.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/releaseSw", init=False)
    motorID: int
    """Motor ID"""
    ACT: bool
    """The action to take when the HOME switch releases.

    +-------+----------------------------------------------+
    |0      |Set the origin (home) position here           |
    +-------+----------------------------------------------+
    |1      |Copy the current position to the MARK register|
    +-------+----------------------------------------------+
    """
    DIR: bool
    """True or False, depending on your environment."""


@dataclass
class SetReleaseSwTimeout(OSCSetCommand):
    """Sets the time-out duration when executing
    :py:class:`~stepseries.commands.ReleaseSw` command. If the sensor cannot
    be released during this time frame, halt the movement as time-out.
    Specify 0 to disable the timeout. It can be configured from the
    configuration tool.

    A negative value replies ``CommandIgnored`` and nothing is applied. The
    maximum is 2147483647. The automatic hard stop at the timeout is not
    sent to a motor whose driver is HiZ (the timeout error is still sent).

    If the HOME switch is not releaseed before this timeout, then the
    controller stops the motor's movements. Specify 0 to disable the
    timeout.

    Can also be configured with the `Config Tool`_.

    .. _Config Tool: http://ponoor.com/tools/step400-config/

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setReleaseSwTimeout", init=False)
    motorID: int
    """Motor ID"""
    timeOut: int
    """Time-out duration

    How long to wait for the HOME switch to activate.
    """


@dataclass
class GetReleaseSwTimeout(OSCGetCommand):
    """Returns the time-out duration when executing
    :py:class:`~stepseries.commands.ReleaseSw` command.

    Retrieve the timeout for :py:class:`stepseries.commands.ReleaseSw`.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getReleaseSwTimeout", init=False)
    response_cls: responses.ReleaseSwTimeout = field(
        default=responses.ReleaseSwTimeout, init=False
    )
    motorID: int
    """Motor ID"""


# HOME and LIMIT switches


@dataclass
class EnableHomeSwReport(OSCSetCommand):
    """Sets the following message to be sent automatically when conditional
    change of the HOME switch of the specified motor is detected. The
    response message is same as :py:class:`~stepseries.commands.GetHomeSw`
    command.

    Enable or disable the automatic reporting of home switch changes.

    Also see :py:class:`stepseries.commands.EnableSwEventReport`.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableHomeSwReport", init=False)
    response_cls: responses.HomeSw = field(default=responses.HomeSw, init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class EnableSwEventReport(OSCSetCommand):
    """Sets the following message to be sent automatically when the specified
    motor's HOME switch terminal state drops from HIGH level to LOW (Falling
    Edge). While the :py:class:`~stepseries.commands.EnableHomeSwReport`
    command observes the status by polling the STATUS register of motor
    driver IC from microcomputer's firmware, this ``/enableSwEventReport``
    detects the event by driver IC's hardware, able to pick up the sensor
    detection shorter than 1ms.

    Enable or disable the automatic reporting of home switch changes.

    While very similar to
    :py:class:`stepseries.commands.EnableHomeSwReport` which polls the
    motor driver for the status of the home switch, this report
    essentially "listens" for a notification from the motor driver chip.
    This report is able to detect the closure of the home switch in
    under 1ms.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableSwEventReport", init=False)
    response_cls: responses.SwEvent = field(default=responses.SwEvent, init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class GetHomeSw(OSCGetCommand):
    """Gets the status of the HOME switch, closed or opened.

    Retrieve the status of the home switch.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getHomeSw", init=False)
    response_cls: responses.HomeSw = field(default=responses.HomeSw, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class EnableLimitSwReport(OSCSetCommand):
    """Sets automatic response when conditional change on the specified motor's
    LIMIT switch terminal is detected. The sent message is as same as the
    response from :py:class:`~stepseries.commands.GetLimitSw` command.

    Enable or disable automatic reporting of limit switch changes.

    ``STEP400 Only``

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableLimitSwReport", init=False)
    response_cls: responses.LimitSw = field(default=responses.LimitSw, init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the reporting."""
    callback: Optional[Callable[..., None]] = None


@dataclass
class GetLimitSw(OSCGetCommand):
    """Returns the status of LIMIT switch.

    Retrieve the status of the limit switch.

    ``STEP400 Only``

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getLimitSw", init=False)
    response_cls: responses.LimitSw = field(default=responses.LimitSw, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetHomeSwMode(OSCSetCommand):
    """Sets switch mode whether to stop immediately when the HOME switch
    terminal state changes (falling edge).

    The outputs must be HiZ; otherwise ``MotorNotHiZ`` is replied and
    nothing is applied.

    Configure whether to stop immediately on home switch release.

    +-----------------+------------+
    |Executable Timing|High Z state|
    +-----------------+------------+
    """

    address: str = field(default="/setHomeSwMode", init=False)
    motorID: int
    """Motor ID"""
    SW_MODE: bool
    """Switch mode

    If True, do not stop.

    +-------+-------------------+
    |False  |Hard stop the motor|
    +-------+-------------------+
    |True   |Do not stop        |
    +-------+-------------------+
    |Default|True               |
    +-------+-------------------+
    """


@dataclass
class GetHomeSwMode(OSCGetCommand):
    """Get the Switch mode described above.

    Retrieve the configured mode for the home switch.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getHomeSwMode", init=False)
    response_cls: responses.HomeSwMode = field(default=responses.HomeSwMode, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetLimitSwMode(OSCSetCommand):
    """Sets the Switch mode whether to stop the motor immediately when the
    LIMIT switch terminal condition is changed.

    Configure whether to stop immediately on limit switch activated.

    ``STEP400 Only``

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setLimitSwMode", init=False)
    motorID: int
    """Motor ID"""
    SW_MODE: bool
    """Switch mode

    If True, do not stop.

    +-------+-------------------+
    |False  |Hard stop the motor|
    +-------+-------------------+
    |True   |Do not stop        |
    +-------+-------------------+
    |Default|True               |
    +-------+-------------------+
    """


@dataclass
class GetLimitSwMode(OSCGetCommand):
    """Get the Switch mode described above.

    Retrieve the configured mode for the limit switch.

    ``STEP400 Only``

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getLimitSwMode", init=False)
    response_cls: responses.LimitSwMode = field(
        default=responses.LimitSwMode, init=False
    )
    motorID: int
    """Motor ID"""


# Position management


@dataclass
class SetPosition(OSCSetCommand):
    """Rewrites ABS_POS register to the specified coordinates. The current
    motor position is set to the specified coordinates.

    Do not use it while the motor is running or in the servo mode. There is
    no guard: if the driver refuses the write, ``CommandIgnored`` is sent.

    A value outside the range is not rejected: the driver truncates it to 22
    bits.

    Overwrites the motor's current position.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/setPosition", init=False)
    motorID: int
    """Motor ID"""
    newPosition: int
    """specified coordinates

    Position to override with.
    """


@dataclass
class GetPosition(OSCGetCommand):
    """Returns the contents of the ABS_POS register (current position).
    :py:class:`~stepseries.commands.SetPositionReportInterval` can make the
    controller to send this message with a specified interval.

    Retrieve the current position of the motor.

    Alternatively,
    :py:class:`stepseries.commands.SetPositionReportInterval` can be
    configured to periodically send the current position.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getPosition", init=False)
    response_cls: responses.Position = field(default=responses.Position, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class GetPositionList(OSCGetCommand):
    """Returns the current position of all motors at once. ``/getPosition 255``
    returns individual messages for each motor but this command returns
    single message with a position list.
    :py:class:`~stepseries.commands.SetPositionListReportInterval` can make
    the controller to send this list with a specified interval.

    Retrieve the current positions for ALL motors.

    Alternatively,
    :py:class:`stepseries.commands.SetPositionListReportInterval` can
    be configured to periodically send the current position.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getPositionList", init=False)
    response_cls: responses.PositionList = field(
        default=responses.PositionList, init=False
    )


@dataclass
class ResetPos(OSCSetCommand):
    """Reset ABS_POS register to 0.

    Do not use it while the motor is running or in the servo mode. There is
    no guard: if the driver refuses the write, ``CommandIgnored`` is sent.

    Resets the motor's position to 0.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/resetPos", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetElPos(OSCSetCommand):
    """Set the electrical position of the motor. The microstep is expressed in
    step/128, and the value has to be matched with the current microstep
    mode.

    Use it while the motor is HiZ. There is no guard on the motor state: the
    L6470 also refuses the write while the motor is stopped and energized
    (which the datasheet allows), and then ``CommandIgnored`` is sent.

    A full step outside 0-3 or a microstep outside 0-127 replies
    ``CommandIgnored`` and nothing is applied.

    Microstepping is expressed as step/128 and the value must match the
    current microstep mode.

    +-----------------+-------------------------+
    |Executable Timing|When the motor is stopped|
    +-----------------+-------------------------+
    """

    address: str = field(default="/setElPos", init=False)
    motorID: int
    """Motor ID"""
    newFullstep: int
    """Fullstep position"""
    newMicrostep: int
    """Microstep position"""


@dataclass
class GetElPos(OSCGetCommand):
    """Returns the current electrical position of the motor.

    Retrieve the current electrical position of the motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getElPos", init=False)
    response_cls: responses.ElPos = field(default=responses.ElPos, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetMark(OSCSetCommand):
    """Set the MARK register to arbitrary position.

    A value outside the range is not rejected: the driver truncates it to 22
    bits.

    This register allows you store one position. Each write overwrites
    the last position set to this register.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setMark", init=False)
    motorID: int
    """Motor ID"""
    MARK: int
    """Coordination to be set

    Point to be set.
    """


@dataclass
class GetMark(OSCGetCommand):
    """Get the MARK position.

    Retrieve the MARK position.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getMark", init=False)
    response_cls: responses.Mark = field(default=responses.Mark, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class GoHome(OSCSetCommand):
    """Move the motor to the HOME position (zero position) according to the
    speed profile.

    Send this motor to its origin (zero) point.

    +-----------------+-------------------------+
    |Executable Timing|In motion start condition|
    +-----------------+-------------------------+
    """

    address: str = field(default="/goHome", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class GoMark(OSCSetCommand):
    """Move the motor to the MARK position according to the speed profile.

    Send this motor to its MARK positon.

    +-----------------+-------------------------+
    |Executable Timing|In motion start condition|
    +-----------------+-------------------------+
    """

    address: str = field(default="/goMark", init=False)
    motorID: int
    """Motor ID"""


# Motor control


@dataclass
class Run(OSCSetCommand):
    """Rotates the motor at specified speed. The acceleration is controlled
    with the pre-set speed profile. The speed is limited by maxSpeed. It
    remains in the BUSY state until the motor reaches the specified speed.

    The sign of the speed is the direction. A speed whose absolute value is
    above the range is limited to the largest register value (0xFFFFF, about
    15625 step/s) by the driver library.

    Run the motor at a constant speed.

    The motor follows the configured speed profile set with
    :py:class:`stepseries.commands.SetSpeedProfile`.

    Keeps the motor in the 'BUSY' state until ``speed`` has been
    reached.

    +-----------------+-------------------------+
    |Executable Timing|In motion start condition|
    +-----------------+-------------------------+
    """

    address: str = field(default="/run", init=False)
    motorID: int
    """Motor ID"""
    speed: float
    """Rotation speed

    Speed to run the motor at.

    Negative values run the motor in reverse. Limited by the maximum
    and minimum speed set in the speed profile.
    """


@dataclass
class Move(OSCSetCommand):
    """Moves specified number of steps according to the pre-set speed profile.
    It remains in the BUSY state until it reaches the specified step count.
    This command can only execute when the motor is stopped.

    A step count whose absolute value is above 4,194,303 (22 bits) is not
    rejected: it is limited to 4,194,303 by the driver library.

    While the motor is turning, the driver ignores the command and the board
    replies ``CommandIgnored`` (not ``MotorNotStopped``).

    Keeps the motor in the 'BUSY' state until the specified steps has
    been reached.

    +-----------------+-----------------------------------------------------+
    |Executable Timing|When the motor is stopped / In motion start condition|
    +-----------------+-----------------------------------------------------+
    """

    address: str = field(default="/move", init=False)
    motorID: int
    """Motor ID"""
    step: int
    """Moving step counts"""


@dataclass
class GoTo(OSCSetCommand):
    """Moves to the specified position in the shortest route according to the
    pre-set speed profile. Remains in the BUSY state until it finishes
    moving to the specified position. Inside the driver, -2,097,152 and
    2,097,151 are located next to each other in a loop.

    A position outside the range is not rejected. A position above 4,194,303
    is limited to 4,194,303 by the driver library, which the driver reads as
    -1. Any other position is cut to its lower 22 bits and read as a signed
    number: 2,097,152 becomes -2,097,152 and -2,097,153 becomes 2,097,151.

    Moves to the specified position in the shortest route possible.

    -2097152 and 2097151 are next to each other in the driver chip, like
    how 0 and 360 are on a circle. This means if you specify 2097000 and
    the motor is currently at -2097000, then the motor will move to
    -2097152, then 2097151, and finally 2097000.

    Alternatively, :py:class:`stepseries.commands.GoToDir` can be used
    to specific the direction in addition to the position.

    Keeps the motor in the 'BUSY' state until the specified position has
    been reached.

    +-----------------+-------------------------+
    |Executable Timing|In motion start condition|
    +-----------------+-------------------------+
    """

    address: str = field(default="/goTo", init=False)
    motorID: int
    """Motor ID"""
    position: int
    """Destination"""


@dataclass
class GoToDir(OSCSetCommand):
    """Moves to the specified position in the specified direction according to
    the pre-set speed profile. Remains in the BUSY state until it finishes
    moving to the specified position.

    A position outside the range is not rejected. A position above 4,194,303
    is limited to 4,194,303 by the driver library, which the driver reads as
    -1. Any other position is cut to its lower 22 bits and read as a signed
    number: 2,097,152 becomes -2,097,152 and -2,097,153 becomes 2,097,151.

    -2097152 and 2097151 are next to each other in the driver chip, like
    how 0 and 360 are on a circle. As an example, if you specify
    2097000, True (forward) and the motor is currently at -2097000, then
    the motor will move to -2000000, then 0, and finally 2097000.

    Alternatively, :py:class:`stepseries.commands.GoTo` will
    automatically determine the shortest route (around that 'circle').

    Keeps the motor in the 'BUSY' state until the specified position has
    been reached.

    +-----------------+-------------------------+
    |Executable Timing|In motion start condition|
    +-----------------+-------------------------+
    """

    address: str = field(default="/goToDir", init=False)
    motorID: int
    """Motor ID"""
    DIR: bool
    """Rotation direction

    True for forward, False for backward.
    """
    position: int
    """Destination"""


@dataclass
class SoftStop(OSCSetCommand):
    """After decelerating according to the speed profile, the motor stops while
    it is kept excited. Remains in the BUSY state until the motor stops. If
    it was originally in the High Z state, the motor will be excited while
    it keeps its position. If it was in the servo mode, the mode will be
    released.

    With the electromagnetic brake enabled, the command does nothing while
    the brake is engaged or after :py:class:`~stepseries.commands.Free` (the
    motor is HiZ). During the deceleration of
    :py:class:`~stepseries.commands.SoftHiZ` or ``/activate 0`` (brake state
    3), the command is executed and cancels the engaging: the brake stays
    released (state 2).

    If it was in servo mode, then the mode will be released.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/softStop", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class HardStop(OSCSetCommand):
    """Immediately stops the motor and leaves it excited. Remains in the BUSY
    state until the motor stops. If it was originally in the High Z state,
    the motor is excited while it keeps its position. If it was in the servo
    mode, the mode will be released.

    With the electromagnetic brake enabled, the command does nothing while
    the brake is engaged or after :py:class:`~stepseries.commands.Free` (the
    motor is HiZ). During the deceleration of
    :py:class:`~stepseries.commands.SoftHiZ` or ``/activate 0`` (brake state
    3), the command is executed and cancels the engaging: the brake stays
    released (state 2).

    After stopping, the motor is kept in an excited state if it was
    originally in a HiZ state.

    If it was in servo mode, then the mode will be released.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/hardStop", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SoftHiZ(OSCSetCommand):
    """Decelerate according to the speed profile, then stop the motor and
    release excitation. When the excitation is released, it goes into the
    High Z state. It remains in the BUSY state until the motor is stopped.
    If it was in the servo mode, it will be released. if electromagnetic
    brake mode is enabled, the controller puts the brake into hold state,
    and then transits to High Z state.

    When stopped, the motor's excitation is released. If the
    electromagnetic brake is enabled, then the brake is put into a hold
    state before excitation is released. Transitions to HiZ after
    excitation is released. Remains in the BUSY state until the motor
    stops.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/softHiZ", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class HardHiZ(OSCSetCommand):
    """Immediately stops the motor and releases the stepper excitation. When
    the motor excitation is released, it goes into the High Z state. Remains
    in the BUSY state until the motor is stopped. If it was in the servo
    mode, it will be released. if electromagnetic brake mode is enabled, the
    controller puts the brake into hold state, and then transits to High Z
    state.

    When stopped, the motor's excitation is released. If the
    electromagnetic brake is enabled, then the brake is put into a hold
    state before excitation is released. Transitions to HiZ after
    excitation is released. Remains in the BUSY state until the motor
    stops.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/hardHiZ", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class CombineRun(OSCSetCommand):
    """Same as :py:class:`~stepseries.commands.Run` for two motors. The sign of
    the speed is the direction. A speed whose absolute value is above the
    range is limited to the largest register value (0xFFFFF, about 15625
    step/s) by the driver library.

    +-----------------+-------------------------+
    |Executable Timing|In motion start condition|
    +-----------------+-------------------------+
    """

    address: str = field(default="/combine/run", init=False)
    motorID1: int
    """Motor ID"""
    motorID2: int
    """Motor ID"""
    speed: float
    """Rotation speed"""


@dataclass
class CombineMove(OSCSetCommand):
    """Same as :py:class:`~stepseries.commands.Move` for two motors. A step
    count whose absolute value is above 4,194,303 (22 bits) is not rejected:
    it is limited to 4,194,303 by the driver library.

    +-----------------+-----------------------------------------------------+
    |Executable Timing|When the motor is stopped / In motion start condition|
    +-----------------+-----------------------------------------------------+
    """

    address: str = field(default="/combine/move", init=False)
    motorID1: int
    """Motor ID"""
    motorID2: int
    """Motor ID"""
    step: int
    """Moving step counts"""


@dataclass
class CombineGoTo(OSCSetCommand):
    """Same as :py:class:`~stepseries.commands.GoTo` for two motors. A position
    outside the range is not rejected. A position above 4,194,303 is limited
    to 4,194,303 by the driver library, which the driver reads as -1. Any
    other position is cut to its lower 22 bits and read as a signed number:
    2,097,152 becomes -2,097,152 and -2,097,153 becomes 2,097,151.

    +-----------------+-------------------------+
    |Executable Timing|In motion start condition|
    +-----------------+-------------------------+
    """

    address: str = field(default="/combine/goTo", init=False)
    motorID1: int
    """Motor ID"""
    motorID2: int
    """Motor ID"""
    position: int
    """Destination"""


@dataclass
class CombineGoToDir(OSCSetCommand):
    """Same as :py:class:`~stepseries.commands.GoToDir` for two motors. A
    position outside the range is not rejected. A position above 4,194,303
    is limited to 4,194,303 by the driver library, which the driver reads as
    -1. Any other position is cut to its lower 22 bits and read as a signed
    number: 2,097,152 becomes -2,097,152 and -2,097,153 becomes 2,097,151.

    +-----------------+-------------------------+
    |Executable Timing|In motion start condition|
    +-----------------+-------------------------+
    """

    address: str = field(default="/combine/goToDir", init=False)
    motorID1: int
    """Motor ID"""
    motorID2: int
    """Motor ID"""
    DIR: bool
    """Rotation direction"""
    position: int
    """Destination"""


@dataclass
class CombineSoftStop(OSCSetCommand):
    """Same as :py:class:`~stepseries.commands.SoftStop` for two motors: it is
    handled as :py:class:`~stepseries.commands.SoftStop` for motorID1 and
    then for motorID2.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/combine/softStop", init=False)
    motorID1: int
    """Motor ID"""
    motorID2: int
    """Motor ID"""


@dataclass
class CombineHardStop(OSCSetCommand):
    """Same as :py:class:`~stepseries.commands.HardStop` for two motors: it is
    handled as :py:class:`~stepseries.commands.HardStop` for motorID1 and
    then for motorID2.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/combine/hardStop", init=False)
    motorID1: int
    """Motor ID"""
    motorID2: int
    """Motor ID"""


@dataclass
class CombineSoftHiZ(OSCSetCommand):
    """Same as :py:class:`~stepseries.commands.SoftHiZ` for two motors: it is
    handled as :py:class:`~stepseries.commands.SoftHiZ` for motorID1 and
    then for motorID2.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/combine/softHiZ", init=False)
    motorID1: int
    """Motor ID"""
    motorID2: int
    """Motor ID"""


@dataclass
class CombineHardHiZ(OSCSetCommand):
    """Same as :py:class:`~stepseries.commands.HardHiZ` for two motors: it is
    handled as :py:class:`~stepseries.commands.HardHiZ` for motorID1 and
    then for motorID2.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/combine/hardHiZ", init=False)
    motorID1: int
    """Motor ID"""
    motorID2: int
    """Motor ID"""


@dataclass
class RunRaw(OSCSetCommand):
    """Rotates the motor at the specified speed using a raw register value. The
    sign of the speed value determines the direction.

    A speed outside the 20-bit range is limited to 20 bits by the driver.

    +-----------------+-------------------------+
    |Executable Timing|In motion start condition|
    +-----------------+-------------------------+
    """

    address: str = field(default="/runRaw", init=False)
    motorID: int
    """Motor ID"""
    speed: int
    """Rotation speed (raw register value, signed)"""


@dataclass
class GoUntilRaw(OSCSetCommand):
    """Same as ``/goUntil`` but uses a raw register value for speed. The sign
    of the speed value determines the direction.

    The speed is limited to 20 bits (0xFFFFF) by the firmware and the driver
    libraries. ``/goUntilRaw 255`` (all motors) interprets the speed as a
    raw register value, like for a single motor.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/goUntilRaw", init=False)
    motorID: int
    """Motor ID"""
    ACT: bool
    """Same as ``/goUntil``"""
    speed: int
    """Speed (raw register value, signed)"""


@dataclass
class CombineRunRaw(OSCSetCommand):
    """A speed outside the 20-bit range is limited to 20 bits by the driver.

    +-----------------+-------------------------+
    |Executable Timing|In motion start condition|
    +-----------------+-------------------------+
    """

    address: str = field(default="/combine/runRaw", init=False)
    motorID1: int
    """Motor ID"""
    motorID2: int
    """Motor ID"""
    speed: int
    """Rotation speed (raw register value, signed)"""


# Electromagnetic brake


@dataclass
class EnableElectromagnetBrake(OSCSetCommand):
    """Enables / disables electromagnetic brake mode. While in the mode, the
    controller replies the ``BrakeEngaged``
    (:py:class:`~stepseries.responses.ErrorCommand`) if motor movement
    command is sent without releasing the electromagnetic brake.

    The setting is changed only while the driver is HiZ, and the brake is
    disabled only while it is engaged or after
    :py:class:`~stepseries.commands.Free`; otherwise the command replies
    ``CommandIgnored``. Sending the current value does nothing. After a
    change, the brake output is engaged and the brake state is engaged. The
    same rule applies to a configuration loaded over USB serial (a warning
    is printed for a motor that is not changed).

    Enable or disable electromagnetic brake operation.

    Not to be confused with :py:class:`stepseries.commands.Activate`
    which activates or deactivates the brake.

    While enabled, the controller will reply with
    ``ERROR_BRAKE_ENGAGED`` if a movement command is sent without
    releasing the brake.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableElectromagnetBrake", init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable the brake."""


@dataclass
class Activate(OSCSetCommand):
    """Switches motor excitation / release when electromagnetic brake mode is
    enabled. The electromagnetic brake (EM) also works conjunction with the
    motor. You cannot send motor movement command when the motor is not
    excited by this command. If the EM mode is disabled, this command is
    ignored: only ``CommandIgnored`` is sent, and pending motion is not
    cancelled.

    ``/activate 1`` while the brake is released does nothing. From the
    engaged state it energizes the driver and releases the brake after
    ``brakeTransitionDuration``, but only if a status read after the command
    shows the driver energized (during the engaging it goes back to the
    release sequence (the transition time starts again), during the stopping
    it only cancels the engaging, after
    :py:class:`~stepseries.commands.Free` it releases at once). If the
    driver stays HiZ (for example without motor power), the brake stays
    engaged and ``BrakeReleaseFailed`` is sent.

    ``/activate 0`` on a turning motor decelerates it and engages the brake
    when it has stopped, like :py:class:`~stepseries.commands.SoftHiZ`; on a
    stopped motor the brake is engaged at the next status read (up to 5 ms
    later). The driver goes HiZ after ``brakeTransitionDuration``. The brake
    state can be read with :py:class:`~stepseries.commands.GetBrakeStatus`.

    Enables or disables the electromagnetic brake.

    :py:class:`stepseries.commands.EnableElectromagnetBrake` must be
    enabled for this command to have an effect.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/activate", init=False)
    motorID: int
    """Motor ID"""
    state: bool


@dataclass
class Free(OSCSetCommand):
    """Releases motor axis when the electromagnetic brake mode is active. It
    releases motor excitation and keep EM brake in release state. Be
    cautious when sending this command. If some load is hanged to the motor,
    it will loose the hold and the load may fall down. If the EM mode is
    disabled, this command is ignored: only ``CommandIgnored`` is sent, and
    pending motion is not cancelled.

    After ``/free``, a stop of the motor no longer engages the brake (when
    ``/free`` was sent during the deceleration of
    :py:class:`~stepseries.commands.SoftHiZ`). A motion command (``/run``,
    ``/move``, ``/goTo``, ...) or ``/activate 1`` energizes the motor again
    and returns it to the released state. ``/activate 0``, ``/softHiZ`` and
    ``/hardHiZ`` engage the brake at once.

    Releases both the motor and brake.

    .. warning:: If **any** load is attached to the motor, it will no
        longer be held when this command is sent.

    :py:class:`stepseries.commands.EnableElectromagnetBrake` must be
    enabled for this command to have an effect.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/free", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetBrakeTransitionDuration(OSCSetCommand):
    """Sets the transitional duration to keep the motor excited when the
    electromagnetic brake is activated or released. This is to keep holding
    the motor axis until the brake movement is completed, due to the
    physical transition time for the brake mechanism.

    A value outside 0-65535 replies ``CommandIgnored`` and the setting is
    kept. The release after :py:class:`~stepseries.commands.Activate` comes
    0-5 ms after the set time, because the brake is handled every 5 ms.

    Duration to keep the motor activated while the brake transitions.

    Due to the physical transition time of the brake, the motor needs to
    be engaged to cover this period.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setBrakeTransitionDuration", init=False)
    motorID: int
    """Motor ID"""
    duration: int
    """Transition duration"""


@dataclass
class GetBrakeTransitionDuration(OSCGetCommand):
    """Returns the transitional duration to keep holding the motor axis when
    the electromagnetic brake is activated or released.

    Retrieve the brake transition duration.

    Due to the physical transition time of the brake, the motor needs to
    be engaged to cover this period which this command retrieves.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getBrakeTransitionDuration", init=False)
    response_cls: responses.BrakeTransitionDuration = field(
        default=responses.BrakeTransitionDuration, init=False
    )
    motorID: int
    """Motor ID"""


@dataclass
class GetBrakeStatus(OSCGetCommand):
    """Returns the state of the electromagnetic brake of the specified motor.
    The state is -1 for a motor with the brake disabled.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getBrakeStatus", init=False)
    response_cls: responses.BrakeStatus = field(
        default=responses.BrakeStatus, init=False
    )
    motorID: int
    """Motor ID"""


# Servo mode


@dataclass
class EnableServoMode(OSCSetCommand):
    """Turns on/off the servo mode (position tracking mode). To avoid sudden
    movement, the current position at the moment of activation is set to the
    target position. It is not possible to send other motor control commands
    such as ``/run`` or ``/goTo`` while operating in this mode.

    Enabling the servo mode turns off the BUSY, motor status and direction
    reports (:py:class:`~stepseries.commands.EnableBusyReport`,
    :py:class:`~stepseries.commands.EnableMotorStatusReport`,
    :py:class:`~stepseries.commands.EnableDirReport`) of the motor.
    Disabling the servo mode does not turn them on again; send the enable
    commands again if needed. It also resets the integral term and the
    previous error of the PID controller. While in the servo mode,
    :py:class:`~stepseries.commands.GoUntil`,
    :py:class:`~stepseries.commands.GoUntilRaw`,
    :py:class:`~stepseries.commands.ReleaseSw` and
    :py:class:`~stepseries.commands.Homing` reply ``InServoMode``.

    With the electromagnetic brake enabled, ``/enableServoMode 1`` replies
    ``BrakeEngaged`` and does nothing while the brake is engaged, releasing
    or engaging (while stopping or after ``/free`` the command is executed);
    ``/enableServoMode 0`` does nothing while the brake is engaged or after
    :py:class:`~stepseries.commands.Free`.

    When the driver goes HiZ by itself (overcurrent shutdown, thermal
    shutdown, UVLO) in the servo mode, the servo mode is cancelled and
    ``ServoModeCancelledOnHiZ`` is sent (``BrakeEngagedOnHiZ`` too, with the
    brake enabled). Enable the servo mode again with ``/enableServoMode 1``;
    the current position becomes the target.

    Enable or disable servo mode (position tracking mode).

    It is not possible to send other control commands such as
    :py:class:`stepseries.commands.Run` or
    :py:class:`stepseries.commands.GoTo` when in this mode.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/enableServoMode", init=False)
    motorID: int
    """Motor ID"""
    enable: bool
    """If True, enable servo mode."""


@dataclass
class SetServoParam(OSCSetCommand):
    """Adjusts the PID control gain.

    A negative gain replies ``CommandIgnored`` and nothing is applied. The
    update period of the servo mode is 5 ms; the integral and derivative
    terms are scaled by the period.

    Configure the servo PID control parameters.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setServoParam", init=False)
    motorID: int
    """Motor ID"""
    kP: float
    """Proportional control gain"""
    kI: float
    """Integral control gain"""
    kD: float
    """Differential control gain

    Derivative gain.
    """


@dataclass
class GetServoParam(OSCGetCommand):
    """Gets the PID gains (kP, kI, kD) of the servo mode.

    Retrieve the servo PID control parameters.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/getServoParam", init=False)
    response_cls: responses.ServoParam = field(default=responses.ServoParam, init=False)
    motorID: int
    """Motor ID"""


@dataclass
class SetTargetPosition(OSCSetCommand):
    """Sets the target position in servo mode.

    Set the target position to go to when in servo mode.

    :py:class:`stepseries.commands.EnableServoMode` must be enabled for
    this command to have an effect.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setTargetPosition", init=False)
    motorID: int
    """Motor ID"""
    position: int
    """target position"""


@dataclass
class SetTargetPositionList(OSCSetCommand):
    """Sets the target positions of the servo mode for all axes at once.

    Set the target positions of all motors at once.

    .. note:: If using the STEP400, positions 5-8 do not need to be
        configured.

    +-----------------+------+
    |Executable Timing|Always|
    +-----------------+------+
    """

    address: str = field(default="/setTargetPositionList", init=False)
    position1: int
    """target position"""
    position2: int
    """target position"""
    position3: int
    """target position"""
    position4: int
    """target position"""
    position5: int = None
    """target position

    ``STEP800 only``
    """
    position6: int = None
    """target position

    ``STEP800 only``
    """
    position7: int = None
    """target position

    ``STEP800 only``
    """
    position8: int = None
    """target position

    ``STEP800 only``
    """


# Commands that only the STEP400 has
STEP400_ONLY: Tuple[Type[OSCCommand], ...] = (
    GetAdcVal,
    SetProhibitMotionOnLimitSw,
    GetProhibitMotionOnLimitSw,
    SetVoltageMode,
    SetCurrentMode,
    SetTval,
    GetTval,
    GetTval_mA,
    SetDecayModeParam,
    GetDecayModeParam,
    SetHoldTval,
    SetRunTval,
    SetAccTval,
    SetDecTval,
    EnableLimitSwReport,
    GetLimitSw,
    SetLimitSwMode,
    GetLimitSwMode,
)
