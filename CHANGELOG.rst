=========
Changelog
=========


Version 1.2.0 (unreleased)
==========================

Matches the firmware version 2.3.0.

Existing class names, field names, the order of the fields and their defaults are unchanged
(``tests/test_api_compat.py`` checks this against the v1.0.0 classes).

- ``stepseries.commands`` and ``stepseries.responses`` are generated again from ``spec/osc-commands.yaml`` of the
  `step-series-support <https://github.com/ponoor/step-series-support>`_ repository for firmware 2.3.0
- ``SetLowSpeedOptimizeThreshold`` has the ``response_cls`` ``LowSpeedOptimizeThreshold``: the board replies
  ``/lowSpeedOptimizeThreshold`` (it replied nothing before). The field is the last one, so the order of the existing
  fields is kept.
- The error name ``ArgumentOutOfRange`` (``/error/command``) replaces ``CommandIgnored`` for a value outside the range
  of a command, and it is also sent for values that wrapped around or were masked before (``SetMicrostepMode`` outside
  0-7, ``SetOverCurrentThreshold``, ``SetStallThreshold``, the ``*Raw`` speed profile commands) and for negative
  speeds (they set the largest speed before).
  With the motor ID 255 it is sent once for each motor. ``CommandIgnored`` is now only a refusal by the state of the
  motor or the driver. The documentation of ``ErrorCommand`` names the errors, including ``ArgumentOutOfRange``, and that of ``ErrorOSC`` says that
  ``WrongDataType`` is also sent for an integer argument given as a float outside the 32-bit integer range.
- The documentation of the commands follows the firmware: out-of-range values (clamped or refused), the saved
  configuration being a copy that ``SaveConfig`` writes (``SetDestIP`` and the values the firmware changes by itself
  are not saved), the limit switch stopping a motor while ``SetProhibitMotionOnLimitSw`` is enabled,
  ``EnableServoMode`` 0, and the brake transition duration before a restart
- A response is made from the arguments of the OSC message as they were received, not from a string joined with
  spaces: a string argument with spaces or an empty string stays in its field (``/configName`` with such a name
  was parsed into the wrong fields or failed), and the fields are otherwise the same as before. Arguments that a
  newer firmware adds after the last field no longer fail (``ParseError``) or join the last string field: they are
  kept in the new attribute ``extra_args`` of the response (a tuple, ``()`` when there are none; it is not a
  dataclass field). A response made from a string (``Busy("/busy 1 0")``) also puts the words after the last field
  in ``extra_args``, except when the last field is a string: a string cannot tell them from the spaces of that
  field, so they are joined to it as before. Positional arguments after the last field
  (``Booted("/booted", 3, 5, 7)``) also go to ``extra_args`` (``TypeError`` before).
- The API documentation says that the library does not check the ranges of the values, and that the device refuses a
  value out of range with ``/error/command ArgumentOutOfRange``, received as ``ErrorCommand``
- Add ``tests/responses/test_extra_args.py``
- Add a GitHub Actions workflow that runs the tests that need no board on Python 3.8 to 3.14
- Add ``tests/commands/test_v2_3_commands.py``
- The links to the STEP series documentation point to the new site,
  https://ponoor.com/docs/step-series/en/ (English) and https://ponoor.com/docs/step-series/ (Japanese)
- The version is set by ``setuptools_scm`` from the git tag; there is no version number in the files.
- The Japanese translation of the API reference (.po) is not updated in this version; paragraphs whose English
  changed are shown in English.


Version 1.1.0 (not released)
============================

Not released. Its changes are included in 1.2.0.

Matches the firmware version 2.2.0.

Existing class names, field names, the order of the fields and their defaults are unchanged
(``tests/test_api_compat.py`` checks this against the v1.0.0 classes).

- ``stepseries.commands`` and ``stepseries.responses`` are now generated from ``spec/osc-commands.yaml`` of the
  `step-series-support <https://github.com/ponoor/step-series-support>`_ repository
  (``tools/gen_python.py``). Do not edit them by hand. The prose of the old docstrings that the
  spec does not say is kept in ``stepseries/_docstrings.py``.
- Add the Raw commands (``SetSpeedProfileRaw``, ``SetAccRaw``, ``SetDecRaw``, ``SetMaxSpeedRaw``,
  ``SetMinSpeedRaw``, ``SetFullstepSpeedRaw``, ``RunRaw``, ``GoUntilRaw``, ``GetSpeedProfileRaw``) and the
  ``/combine/...`` commands (``CombineRun``, ``CombineRunRaw``, ``CombineMove``, ``CombineGoTo``,
  ``CombineGoToDir``, ``CombineSoftStop``, ``CombineHardStop``, ``CombineSoftHiZ``, ``CombineHardHiZ``)
- Add the single-value commands ``SetHoldKval``, ``SetRunKval``, ``SetAccKval``, ``SetDecKval`` and
  ``SetHoldTval``, ``SetRunTval``, ``SetAccTval``, ``SetDecTval`` (STEP400 only)
- Add ``SaveConfig`` (``/saveConfig``, with the responses ``SaveConfig`` and ``ErrorSaveConfig``) and
  ``SetConfigName`` (``/setConfigName``)
- Add ``GetBrakeStatus`` (``/getBrakeStatus``) and the response ``BrakeStatus`` (``/brakeStatus``)
- Add ``GetStatusList`` (``/getStatusList``) and the response ``StatusList`` (``/statusList``)
- Require Python 3.8 or later (``python_requires >=3.8``). Python 3.7 reached its end of life in 2023-06.
- ``stepseries/__init__.py`` reads the version with ``importlib.metadata`` only (the ``importlib-metadata`` fallback for
  Python 3.7 is removed)
- Remove the unfounded "Deprecated" note from the docstring of ``ResetMotorDriver``
- ``Booted`` has the new field ``resetCause`` (``None`` when the firmware sends only the device ID)
- ``ConfigName`` has the new field ``configFilename`` (``None`` when the firmware does not send it)
- Responses whose last field is a string accept a string with spaces
  (``/saveConfig Saved to SD. Reboot to apply.``, ``/error/saveConfig SD open failed``)
- Responses with an on/off value (``/uvlo``, ``/lowSpeedOptimizeThreshold`` and others) are parsed the same
  whether the firmware sends it as an integer (2.2.0) or as ``T`` / ``F`` (2.1.0 and before)
- The new error names (``MissingArgument``, ``BrakeReleaseFailed``, ``BrakeEngagedOnHiZ``,
  ``ServoModeCancelledOnHiZ``, ``MotorNotHiZ``, ``MotorNotStopped`` and the others of the spec) are
  listed in the documentation of ``ErrorCommand`` and ``ErrorOSC``
- ``STEP800`` refuses all STEP400-only commands (``commands.STEP400_ONLY``); the new ``SetHoldTval`` and the
  three other single Tval commands are in the list
- Fix ``OSCCommand.build()`` adding ``None`` for omitted optional arguments (``SetTargetPositionList`` with four
  positions built eight arguments)
- Fix the parsing of responses on Python 3.14 (``__annotations__`` of an instance is not available there)
- The API reference gets the argument tables, replies, errors and the changes of firmware 2.2.0 from a copy of the
  spec, ``docs/osc-commands.yaml`` (written by ``tools/gen_python.py`` of step-series-support), when the
  documentation is built (``docs/_ext/osc_spec.py``; set ``STEPSERIES_OSC_SPEC`` or ``osc_spec_path`` to use another file)
- Fix the documentation of ``HomeSwMode`` and ``LimitSwMode``: ``swMode`` 0 is the HardStop interrupt and 1 is no stop
  (they were swapped). The STATUS table of ``Status`` refers to ``ReportError`` and ``EnableSwEventReport``.
  ``SetDestIP`` says that the library waits for ``DestIP``.
- ``Homing`` keeps its fields (no ``response_cls`` or ``callback``); receive ``/homingStatus`` with
  ``device.on(HomingStatus, fn)``.
- Update ``.readthedocs.yml`` to the current format (``build.os``, ``build.tools.python``)
- Remove the ``sphinx-apidoc`` run from ``docs/conf.py`` (it duplicated ``python-step-series/api/stepseries.rst``) and the
  intersphinx entries of projects the library does not use, so that ``sphinx-build -W`` passes
- The copies of the STEP series documentation (RST and Japanese .po) are removed; the documentation links to
  https://ponoor.com/en/docs/step-series/ and https://ponoor.com/docs/step-series/.
- The Japanese translation of the API reference and the start page (.po) is not updated in this version; paragraphs whose English
  changed are shown in English.

Current versions
================

Version 1.0.0, 2022-08-17
-------------------------

- Add documentation for both English and Japanese
- Update responses module to reflect upstream firmware changes (always return int instead of bool)
- Make ``SetDestIp`` a get command instead of a set (compatible with both)

Version 0.0.2, 2022-01-21
-------------------------

- Added support for the STEP800 motor controller
- Added the following commands:
    - GetPositionList (``/getPositionList``)
    - GetTval_mA (``/getTval_mA``)
    - GetDir (``/getDir``)
    - EnableDirReport (``/enableDirReport``)
    - SetPositionReportInterval (``/setPositionReportInterval``)
    - SetPositionListReportInterval (``/setPositionListReportInterval``)
    - GetElPos (``/getElPos``)
    - SetElPos (``/setElPos``)
    - ResetDevice (``/resetDevice``)
- Added the ``with_callback`` parameter to ``STEPXXX.get`` to allow users to not send the get response to any registered callbacks
- Added ``response_cls`` to every ``OSCGetCommand`` (NOTE: this attr is now required)
- Added the ``callback`` attr to allow short-hand registration of callbacks for reports (i.e. ``/setPositionReportInterval``)

- Fixed an issue with ``STEPXXX.get`` only returning 1 response when there are multiple (`#1`_)
- Refractored tests to make them more robust and intelligent

Version 0.0.1, 2021-12-03
-------------------------

- First release


.. _#1: https://github.com/ponoor/python-step-series/issues/1
