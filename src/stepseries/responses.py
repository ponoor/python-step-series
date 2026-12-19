# This file is generated. Do not edit it directly.
# Source: spec/osc-commands.yaml of the step-series-support repository,
# tools/gen_python.py (run it again to update this file).
# Extra prose of the docstrings: _docstrings.py.
"""Messages received from the device."""

import ast
import re
from dataclasses import dataclass as _dataclass
from dataclasses import field, fields
from typing import Any, Callable, Dict, Tuple, TypeVar, Union

# Pylance custom dataclass work around
_T = TypeVar("_T")


def __dataclass_transform__(
    *,
    eq_default: bool = True,
    order_default: bool = False,
    kw_only_default: bool = False,
    field_descriptors: Tuple[Union[type, Callable[..., Any]], ...] = (()),
) -> Callable[[_T], _T]:
    return lambda a: a


def _eval_arg(value: Any) -> Any:
    """Convert a string argument the way the responses always have.

    ``"1"`` becomes ``1``, ``"1.5"`` becomes ``1.5`` and ``"true"`` becomes ``True``. Other strings
    and values that are not strings (OSC integers, floats and ``T`` / ``F``) are kept as they are.
    """
    try:
        return ast.literal_eval(value.capitalize())
    except (AttributeError, ValueError, SyntaxError, NameError):
        # Catch errors for non-strings, bad strings (i.e. ture instead of true)
        # or non-evalable strings (i.e. class name)
        return value


# Implement a custom dataclass to parse raw strings
@__dataclass_transform__(field_descriptors=(field,))
def dataclass(*args: Tuple[Any], **kwargs: Dict[str, Any]):
    def wrapper(cls):
        cls = _dataclass(cls, **kwargs)
        original_init = cls.__init__

        def __init__(self, *args, **kwargs):
            # Arguments after the last field (sent by a newer firmware)
            extra = []

            # Concat split string args
            if all([isinstance(x, str) for x in args]):
                args = (" ".join(args),)

            # Break down the args
            if len(args) == 1 and isinstance(args[0], str):
                # First look for custom regex strings
                # These will be <field_name>_re
                all_fields = fields(self)
                for i, field_name in enumerate(f.name for f in all_fields):
                    if field_name.endswith("_re"):
                        match: re.Match = getattr(self, field_name).search(args[0])
                        kwargs[field_name[:-3]] = match[0]
                        args = (
                            (args[0][: match.start()] + args[0][match.end() :]).strip(),
                        )
                args = args[0].split()

                # Now add all to kwargs
                field_names = [
                    f.name
                    for f in all_fields
                    if f.name not in kwargs and not f.name.endswith("_re")
                ]

                if len(args) > len(field_names):
                    last = [f for f in all_fields if f.name == field_names[-1]][0]
                    if last.type in (str, "str"):
                        # A string in the last field may contain spaces
                        keep = len(field_names) - 1
                        args = args[:keep] + [" ".join(args[keep:])]
                    else:
                        extra = args[len(field_names) :]
                        args = args[: len(field_names)]
                for i, arg in enumerate(args):
                    field_name = field_names[i]
                    kwargs[field_name] = arg
                args = tuple()
                kwargs.pop("address", None)

            # Remove unnecessary address identifier
            args = list(args)
            if args and args[0] == self.address:
                args.pop(0)

            # Positional args after the last field
            n_init = len([f for f in fields(self) if f.init])
            if len(args) > n_init:
                extra = args[n_init:]
                args = args[:n_init]

            # Eval positional args
            args = [_eval_arg(arg) for arg in args]

            # Eval named args
            for k, v in kwargs.items():
                kwargs[k] = _eval_arg(v)

            # Now call the generated dataclass init
            original_init(self, *args, **kwargs)
            if extra:
                self.extra_args = tuple(_eval_arg(arg) for arg in extra)

        cls.__init__ = __init__
        return cls

    return wrapper(args[0]) if args else wrapper


@dataclass
class OSCResponse(object):
    """An abstract class meant to be implemented by OSC resp objects.

    A response is made from the arguments of the OSC message as they were received: the
    arguments fill the fields in order. A string argument with spaces stays in its field
    (``/configName``, ``/error/saveConfig``). A newer firmware may add arguments after the
    last field; they are kept in :py:attr:`extra_args` and the fields are the same as without
    them. A field with a default (``Booted.resetCause``) keeps it when the firmware sends fewer
    arguments; when a field without a default is missing, the device reports a
    :py:class:`stepseries.exceptions.ParseError`.

    A response can also be made from a string, ``Busy("/busy 1 0")``. A string cannot tell
    the arguments apart from the spaces inside a string argument, so there the words after
    the last field are joined to it when it is a string (``SaveConfig``, ``ConfigName``) and
    go to :py:attr:`extra_args` otherwise.
    """

    address: str

    extra_args = ()
    """The arguments after the last field, in a tuple (``()`` when there are none).

    A newer firmware may add arguments to a message; this version of the library does not
    know their names.
    """

    @classmethod
    def _from_osc_args(cls, osc_args: Tuple[Any, ...]) -> "OSCResponse":
        """Make the response from the arguments of a received OSC message."""
        all_fields = fields(cls)
        if any(f.name.endswith("_re") for f in all_fields):
            # The firmware sends these fields in one string argument (/version):
            # parse it as a string
            resp = cls(" ".join([cls.address] + [str(x) for x in osc_args[:1]]))
            extra = osc_args[1:]
        else:
            names = [f.name for f in all_fields if f.init and f.name != "address"]
            resp = cls(**dict(zip(names, osc_args)))
            extra = osc_args[len(names) :]
        if extra:
            resp.extra_args = tuple(_eval_arg(arg) for arg in extra)
        if isinstance(resp, BaseException):
            # The message of the exception (str(), pickle): the message as a string,
            # as when the response was made from a string
            resp.args = (cls.address + " " + " ".join(str(x) for x in osc_args),)
        return resp


# Messages


@dataclass
class DestIP(OSCResponse):
    """Confirmation :py:class:`stepseries.commands.SetDestIP` has been
    recieved.
    """

    address: str = field(default="/destIp", init=False)
    destIp0: int
    """Each byte of destIp"""
    destIp1: int
    """Each byte of destIp"""
    destIp2: int
    """Each byte of destIp"""
    destIp3: int
    """Each byte of destIp"""
    isNewDestIp: int
    """Indicates if destIp has been changed. 1 if it has been changed, or 0 if
    the same address has already been set.
    """


@dataclass
class Version(OSCResponse):
    """The firmware version burnt onto the chip."""

    address: str = field(default="/version", init=False)
    firmware_name: str
    """Name of the firmware."""
    firmware_version: str
    """Version of the firmware."""
    compile_date: str
    """Compile date of the firmware."""
    # Custom regex to breakout
    compile_date_re: re.Pattern = field(
        default=re.compile(r"\w+ ? \d{1,2} \d{4} .+"),
        init=False,
        repr=False,
    )


@dataclass
class ConfigName(OSCResponse):
    """Metadata about the configuration file."""

    address: str = field(default="/configName", init=False)
    configName: str
    """The configuration name (``information.configName`` of the configuration
    file that was read). It is ``Default`` when no file was read or the file
    has no name. :py:class:`~stepseries.commands.SetConfigName` changes it.
    """
    sdInitializeSucceeded: int
    """1 if the microSD card could be used at start-up. 0 if there was no card,
    the card is not FAT16 or FAT32 (for example exFAT). The card is checked
    only at start-up.
    """
    configFileOpenSucceeded: int
    """1 if ``config.txt`` could be opened or a valid ``.json`` file was read.
    0 if neither (including a first ``.json`` file that is invalid). See the
    table below.
    """
    configFileParseSucceeded: int
    """1 if a configuration file was read and its values were applied (a
    ``config.txt`` that could be parsed as JSON, or a valid ``.json`` file,
    which has ``information.configVersion``). 0 if the defaults are used.
    """
    configFilename: str = None
    """The path of the configuration file that was read, with a leading ``/``
    (e.g., ``/config.txt`` or ``/STEP400_venue-A.json``). When no file was
    read, it is ``/config.txt``, where
    :py:class:`~stepseries.commands.SaveConfig` saves. ``F<path>`` over USB
    serial changes it (only to ``/config.txt`` or a ``*.json`` file in the
    root folder). The path is at most 63 characters. This is the on-disk
    path, distinct from ``configName`` which is the user-editable label.
    """


@dataclass
class SaveConfig(OSCResponse):
    address: str = field(default="/saveConfig", init=False)
    message: str


@dataclass
class ErrorSaveConfig(OSCResponse, Exception):
    address: str = field(default="/error/saveConfig", init=False)
    errorText: str


@dataclass
class MicrostepMode(OSCResponse):
    """The microstep mode of the motor."""

    address: str = field(default="/microstepMode", init=False)
    motorID: int
    """Motor ID"""
    STEP_SEL: int
    """Microstepping mode"""


@dataclass
class LowSpeedOptimizeThreshold(OSCResponse):
    """The threshold to enable low speed optimization."""

    address: str = field(default="/lowSpeedOptimizeThreshold", init=False)
    motorID: int
    """Motor ID"""
    lowSpeedOptimizeThreshold: float
    """Low speed optimization threshold"""
    optimizationEnabled: int


@dataclass
class Busy(OSCResponse):
    """The BUSY state of a motor."""

    address: str = field(default="/busy", init=False)
    motorID: int
    """Motor ID"""
    state: int


@dataclass
class HiZ(OSCResponse):
    """The high-impedance (HiZ) state of a motor."""

    address: str = field(default="/HiZ", init=False)
    motorID: int
    """Motor ID"""
    state: int
    """1 if High Z state, 0 if not High Z state."""


@dataclass
class Dir(OSCResponse):
    """The direction of a motor."""

    address: str = field(default="/dir", init=False)
    motorID: int
    """Motor ID"""
    direction: int


@dataclass
class MotorStatus(OSCResponse):
    """The operating status of a motor."""

    address: str = field(default="/motorStatus", init=False)
    motorID: int
    """Motor ID"""
    MOT_STATUS: int
    """Motor status"""


@dataclass
class Position(OSCResponse):
    """The ABS_POS register value aka "the motor's current position"."""

    address: str = field(default="/position", init=False)
    motorID: int
    """Motor ID"""
    ABS_POS: int
    """current position"""


@dataclass
class PositionList(OSCResponse):
    """The current position of all motors at once.

    STEP400 users: ``position5-8`` will be None since there are only
    four drivers on the board.
    """

    address: str = field(default="/positionList", init=False)
    position1: int
    """current position of the motor #n"""
    position2: int
    """current position of the motor #n"""
    position3: int
    """current position of the motor #n"""
    position4: int
    """current position of the motor #n"""
    position5: int = None
    """current position of the motor #n"""
    position6: int = None
    """current position of the motor #n"""
    position7: int = None
    """current position of the motor #n"""
    position8: int = None
    """current position of the motor #n"""


@dataclass
class AdcVal(OSCResponse):
    """The ADC_OUT register value from the motor driver chip."""

    address: str = field(default="/adcVal", init=False)
    motorID: int
    """Motor ID"""
    ADC_OUT: int
    """5bit reading of ADC_OUT register"""


@dataclass
class Status(OSCResponse):
    """The STATUS of a motor.

    Refer to STATUS in the datasheet for the information contained in
    the registers. Some bits are latched and reset when the STATUS
    registers are read out. Because the firmware constantly reads these
    registers, they are immediately reset. It is possible to setup event
    to be reported depending on the data read, so please use those
    commands.

    ================ ======================== =========================================================
    STEP400 Bits     STEP800 Bits             Configuration Command
    ================ ======================== =========================================================
    UVLO             UVLO                     :py:class:`stepseries.commands.EnableUvloReport`
    UVLO_ADC         N/A                      Not implemented
    OCD              OCD                      :py:class:`stepseries.commands.EnableOverCurrentReport`
    STALL_A, STALL_B STEP_LOSS_A, STEP_LOSS_B :py:class:`stepseries.commands.EnableStallReport`
    CMD_ERROR        WRONG_CMD, NOTPERF_CMD   :py:class:`stepseries.commands.ReportError`
    TH_STATUS        TH_WRN, TH_SD            :py:class:`stepseries.commands.EnableThermalStatusReport`
    SW_EVN           SW_EVN                   :py:class:`stepseries.commands.EnableSwEventReport`
    MOT_STATUS       MOT_STATUS               :py:class:`stepseries.commands.EnableMotorStatusReport`
    SW_F             SW_F                     :py:class:`stepseries.commands.EnableHomeSwReport`
    BUSY             BUSY                     :py:class:`stepseries.commands.EnableBusyReport`
    HIZ              HIZ                      :py:class:`stepseries.commands.EnableHiZReport`
    ================ ======================== =========================================================
    """

    address: str = field(default="/status", init=False)
    motorID: int
    """Motor ID"""
    status: int
    """16-bit STATUS register"""


@dataclass
class ConfigRegister(OSCResponse):
    """The 16-bit CONFIG register value from the motor driver."""

    address: str = field(default="/configRegister", init=False)
    motorID: int
    """Motor ID"""
    CONFIG: int
    """16bit CONFIG register content"""


@dataclass
class StatusList(OSCResponse):
    address: str = field(default="/statusList", init=False)
    status1: int
    status2: int
    status3: int
    status4: int
    status5: int = None
    status6: int = None
    status7: int = None
    status8: int = None


@dataclass
class Uvlo(OSCResponse):
    """The current state of undervoltage lockout of a motor."""

    address: str = field(default="/uvlo", init=False)
    motorID: int
    """Motor ID"""
    state: int


@dataclass
class ThermalStatus(OSCResponse):
    """The thermal status of a motor driver chip."""

    address: str = field(default="/thermalStatus", init=False)
    motorID: int
    """Motor ID"""
    thermalStatus: int
    """Thermal status"""


@dataclass
class OverCurrent(OSCResponse):
    """Sent at once when the overcurrent condition starts (if no such report of
    the motor went out in the last 200 ms) and then, while it lasts, at most
    every 200 ms per motor. Detections within the 200 ms are not lost: they
    give one message at the end of the interval. Detections while the report
    is disabled (:py:class:`~stepseries.commands.EnableOverCurrentReport`)
    are not sent later.

    Documentation: https://ponoor.com/docs/step-series/en/reference/automatically-sent-messages/#overcurrent
    """

    address: str = field(default="/overCurrent", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class OverCurrentThreshold(OSCResponse):
    """The threshold of over current in mA."""

    address: str = field(default="/overCurrentThreshold", init=False)
    motorID: int
    """Motor ID"""
    overCurrentThreshold: float
    """thresholds in [mA]."""


@dataclass
class Stall(OSCResponse):
    """Sent at once when the stall condition starts (if no such report of the
    motor went out in the last 200 ms) and then, while it lasts, at most
    every 200 ms per motor. Detections within the 200 ms are not lost: they
    give one message at the end of the interval. Detections while the report
    is disabled (:py:class:`~stepseries.commands.EnableStallReport`) are not
    sent later.

    Stall detection lets the driver detect, from the motor current, that the
    motor can no longer turn against the load. Find a threshold
    (:py:class:`~stepseries.commands.SetStallThreshold`) as close as
    possible to, and slightly above, the current actually flowing. A small
    loss of steps cannot be detected, but a large position error may be.

    Documentation: https://ponoor.com/docs/step-series/en/reference/automatically-sent-messages/#stall
    """

    address: str = field(default="/stall", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class StallThreshold(OSCResponse):
    """The stall detection threshold in mA."""

    address: str = field(default="/stallThreshold", init=False)
    motorID: int
    """Motor ID"""
    stallThreshold: float
    """thresholds in [mA]"""


@dataclass
class ProhibitMotionOnHomeSw(OSCResponse):
    """Whether motion towards the homing direction is permitted when HomeSw is active."""

    address: str = field(default="/prohibitMotionOnHomeSw", init=False)
    motorID: int
    """Motor ID"""
    enable: int


@dataclass
class ProhibitMotionOnLimitSw(OSCResponse):
    """Whether motion to the opposite of the homing direction is permitted when LimitSw is active."""

    address: str = field(default="/prohibitMotionOnLimitSw", init=False)
    motorID: int
    """Motor ID"""
    enable: int


@dataclass
class Kval(OSCResponse):
    """All four KVALs together."""

    address: str = field(default="/kval", init=False)
    motorID: int
    """Motor ID"""
    holdKVAL: int
    """KVAL when stopped"""
    runKVAL: int
    """KVAL in constant speed operation"""
    accKVAL: int
    """KVAL during acceleration"""
    decKVAL: int
    """KVAL during deceleration"""


@dataclass
class BemfParam(OSCResponse):
    """Register values for the BEMF parameter."""

    address: str = field(default="/bemfParam", init=False)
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
class Tval(OSCResponse):
    """All four TVALs together."""

    address: str = field(default="/tval", init=False)
    motorID: int
    """Motor ID"""
    holdTVAL: int
    """TVAL when stopped"""
    runTVAL: int
    """TVAL in constant speed operation"""
    accTVAL: int
    """TVAL during acceleration"""
    decTVAL: int
    """TVAL during deceleration"""


@dataclass
class Tval_mA(OSCResponse):
    """All four TVALs together but in mA, not register values."""

    address: str = field(default="/tval_mA", init=False)
    motorID: int
    """Motor ID"""
    holdTVAL_mA: float
    """TVAL when stopped"""
    runTVAL_mA: float
    """TVAL in constant speed operation"""
    accTVAL_mA: float
    """TVAL during acceleration"""
    decTVAL_mA: float
    """TVAL during deceleration"""


@dataclass
class DecayModeParam(OSCResponse):
    """Register values (parameters) for the current control algorithm."""

    address: str = field(default="/decayModeParam", init=False)
    motorID: int
    """Motor ID"""
    T_FAST: int
    """T_FAST register value"""
    TON_MIN: int
    """TON_MIN register value"""
    TOFF_MIN: int
    """TOFF_MIN register value"""


@dataclass
class SpeedProfile(OSCResponse):
    """The acc, dec, and maxSpeed of the speed profile."""

    address: str = field(default="/speedProfile", init=False)
    motorID: int
    """Motor ID"""
    acc: float
    """acceleration"""
    dec: float
    """deceleration"""
    maxSpeed: float
    """maximum speed"""


@dataclass
class FullstepSpeed(OSCResponse):
    """The threshold when microstepping switches to full-step mode."""

    address: str = field(default="/fullstepSpeed", init=False)
    motorID: int
    """Motor ID"""
    fullstepSpeed: float
    """Threshold"""


@dataclass
class MinSpeed(OSCResponse):
    """Minimum speed of the profile."""

    address: str = field(default="/minSpeed", init=False)
    motorID: int
    """Motor ID"""
    minSpeed: float
    """Minimum speed"""


@dataclass
class Speed(OSCResponse):
    """The current motor speed."""

    address: str = field(default="/speed", init=False)
    motorID: int
    """Motor ID"""
    speed: float
    """Current speed"""


@dataclass
class SpeedProfileRaw(OSCResponse):
    address: str = field(default="/speedProfileRaw", init=False)
    motorID: int
    """Motor ID"""
    acc: int
    """acceleration (raw register value)"""
    dec: int
    """deceleration (raw register value)"""
    maxSpeed: int
    """maximum speed (raw register value)"""


@dataclass
class HomingStatus(OSCResponse):
    """The current state of homing movements.

    Documentation: https://ponoor.com/docs/step-series/en/reference/automatically-sent-messages/#homingstatus
    """

    address: str = field(default="/homingStatus", init=False)
    motorID: int
    """Motor ID"""
    homingStatus: int
    """Homing status"""


@dataclass
class HomingDirection(OSCResponse):
    """The motor rotating direction when homing."""

    address: str = field(default="/homingDirection", init=False)
    motorID: int
    """Motor ID"""
    homingDirection: int


@dataclass
class HomingSpeed(OSCResponse):
    """The speed the motor will run when homing."""

    address: str = field(default="/homingSpeed", init=False)
    motorID: int
    """Motor ID"""
    homingSpeed: float
    """homing speed"""


@dataclass
class GoUntilTimeout(OSCResponse):
    """The timeout duration for the :py:class:`stepseries.commands.GoUntil`
    command.
    """

    address: str = field(default="/goUntilTimeout", init=False)
    motorID: int
    """Motor ID"""
    timeout: int
    """Time-out duration"""


@dataclass
class ReleaseSwTimeout(OSCResponse):
    """The timeout duration for the
    :py:class:`stepseries.commands.ReleaseSw` command.
    """

    address: str = field(default="/releaseSwTimeout", init=False)
    motorID: int
    """Motor ID"""
    timeout: int
    """Time-out duration"""


@dataclass
class HomeSw(OSCResponse):
    """The status of the HomeSw, whether open or closed."""

    address: str = field(default="/homeSw", init=False)
    motorID: int
    """Motor ID"""
    swState: int
    """State"""
    direction: int
    """direction"""


@dataclass
class SwEvent(OSCResponse):
    """Sent when the specified motor's HomeSw drops from HIGH to LOW."""

    address: str = field(default="/swEvent", init=False)
    motorID: int
    """Motor ID"""


@dataclass
class LimitSw(OSCResponse):
    """The status of the LimitSw, whether open or closed."""

    address: str = field(default="/limitSw", init=False)
    motorID: int
    """Motor ID"""
    swState: int
    """Status"""
    direction: int
    """Direction"""


@dataclass
class HomeSwMode(OSCResponse):
    """The switch mode as described in
    :py:class:`stepseries.commands.SetHomeSwMode`.
    """

    address: str = field(default="/homeSwMode", init=False)
    motorID: int
    """Motor ID"""
    swMode: int
    """===== ================================================
    Range Description
    ===== ================================================
    0-1   0: HardStop interrupt, 1: Notification (no stop)
    ===== ================================================
    """


@dataclass
class LimitSwMode(OSCResponse):
    """The switch mode as described in
    :py:class:`stepseries.commands.SetLimitSwMode`.
    """

    address: str = field(default="/limitSwMode", init=False)
    motorID: int
    """Motor ID"""
    swMode: int
    """===== ================================================
    Range Description
    ===== ================================================
    0-1   0: HardStop interrupt, 1: Notification (no stop)
    ===== ================================================
    """


@dataclass
class ElPos(OSCResponse):
    """The electrical position of the motor."""

    address: str = field(default="/elPos", init=False)
    motorID: int
    """Motor ID"""
    fullstep: int
    """Fullstep position"""
    microstep: int
    """Microstep position"""


@dataclass
class Mark(OSCResponse):
    """The latest MARK position."""

    address: str = field(default="/mark", init=False)
    motorID: int
    """Motor ID"""
    MARK: int
    """Position of the MARK

    -2,097,152-2,097,151 steps
    """


@dataclass
class BrakeTransitionDuration(OSCResponse):
    """The transitional duration when switching the brake mode."""

    address: str = field(default="/brakeTransitionDuration", init=False)
    motorID: int
    """Motor ID"""
    duration: int
    """Transitional duration"""


@dataclass
class BrakeStatus(OSCResponse):
    """Reply to :py:class:`~stepseries.commands.GetBrakeStatus`. The state
    numbers are part of the specification; new states will only be added as
    6, 7, ....
    """

    address: str = field(default="/brakeStatus", init=False)
    motorID: int
    """Motor ID"""
    state: int
    """State of the brake"""


@dataclass
class ServoParam(OSCResponse):
    """The PID control gain."""

    address: str = field(default="/servoParam", init=False)
    motorID: int
    """Motor ID"""
    kP: float
    """Proportional control gain"""
    kI: float
    """Integral control gain"""
    kD: float
    """Differential control gain

    ===== ===============
    Range Description
    ===== ===============
    0.0-  Derivative gain
    ===== ===============
    """


@dataclass
class Booted(OSCResponse):
    """This message is automatically sent out when the device has (re)started.
    By watching the message, you can detect reset event of the device
    triggered by some reason.

    The message will be sent out one second after the firmware is started up
    and the ethernet link is established. The message will be sent to
    ``255.255.255.255``, means broadcasting to all nodes within the subnet.

    This message can be disabled from the browser configuration tool.

    ``resetCause``: the numbers are part of the specification; new causes
    will only be added as 7, 8, .... A client should treat a number it does
    not know as "other", and accept 6. If several causes are flagged, the
    first of CPU fault, brown-out, power-on, watchdog, reset pin, software
    is reported. After a power-on or a brown-out the CPU fault is never
    reported, so a fault followed by a power cycle reports 1 or 2. The
    numbers are those reported by the MCU as they are; with another MCU in
    the future the same operation may report a different number (the meaning
    of each number does not change).

    This message is sent regardless if
    :py:class:`stepseries.commands.SetDestIP` has been recieved. By
    watching for this message, you can determine when the device
    restarts even if unexpectedly.
    """

    address: str = field(default="/booted", init=False)
    deviceID: int
    """The device ID set by the DIP Switch"""
    resetCause: int = None
    """The cause of the reset, as reported by the MCU."""


@dataclass
class ErrorOSC(OSCResponse, Exception):
    """Sent if any error is detected in the received OSC (Open Sound Control)
    message.

    The arguments of every command are checked before the command is
    applied. Arguments beyond the ones a command needs are ignored. The
    message is not sent while error reports are disabled
    (:py:class:`~stepseries.commands.ReportError`).

    ``WrongDataType`` is also sent for an integer argument given as a
    float outside the range of a 32-bit integer.
    """

    address: str = field(default="/error/osc", init=False)
    errorText: str
    """A character string that indicates the details of an error."""
    motorID: int = None
    """The motor ID the error refers to, if any."""


@dataclass
class ErrorCommand(OSCResponse, Exception):
    """This message will be sent if an error is detected while executing a
    command. The message can be enabled or disabled with
    :py:class:`~stepseries.commands.ReportError` command.

    With 255 (all motors), each motor is judged alone for the errors that
    depend on the state of a motor (``MotorNotHiZ``, ``MotorNotStopped``):
    the motors in the required state are changed and the others reply the
    error.

    ``errorText`` is the name of the error, for example
    ``CommandIgnored`` (the state of the motor or the driver refuses the
    command), ``MotorNotHiZ``, ``MotorNotStopped`` or
    ``ArgumentOutOfRange`` (a value is outside the range of the command;
    nothing is applied). With the motor ID 255 (all motors),
    ``ArgumentOutOfRange`` is sent once for each motor; for
    ``/setPositionListReportInterval`` it is sent once, with the motor ID 255.
    """

    address: str = field(default="/error/command", init=False)
    errorText: str
    """A character string that indicates the details of an error."""
    motorID: int = None
    """The motor's ID"""
