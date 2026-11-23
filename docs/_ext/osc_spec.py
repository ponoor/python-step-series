"""Add the tables of the OSC command spec to the API reference of the commands and responses.

``stepseries.commands`` and ``stepseries.responses`` are generated from ``spec/osc-commands.yaml`` of the
step-series-support repository. The docstrings only hold the description. This extension reads the same
YAML when the documentation is built and appends, to the docstring of each command / message class:

- the arguments (type, range, unit, default, description) and the values of the arguments that have a
  list of values (for ``/error/command`` these are the error names),
- what the command replies / reports and which errors it can reply,
- the changes in the firmware versions after 2.1.0.

The path of the YAML is the config value ``osc_spec_path`` (``STEPSERIES_OSC_SPEC`` in the environment).
Without it nothing is added. A path that does not exist is an error.
"""

import os
import re
from typing import Any, Dict, List, Optional

import yaml
from sphinx.application import Sphinx
from sphinx.errors import ExtensionError
from sphinx.util import logging

logger = logging.getLogger(__name__)

LINK_RE = re.compile(r"\[\[(/[^\]\s]+)\]\]")
BOARD_KEY = re.compile(r"STEP[0-9]+")


class OscSpec:
    """The parts of spec/osc-commands.yaml that the tables need."""

    def __init__(self, data: Dict[str, Any]) -> None:
        self.data = data
        self.boards: Dict[str, Any] = data.get("boards", {})
        self.params: Dict[str, Any] = data.get("params", {})
        self.timings: Dict[str, Any] = data.get("timings", {})
        self.settings: List[Dict[str, Any]] = data.get("settings", [])
        self.commands = {c["address"]: c for c in data.get("commands", [])}
        self.messages = {m["address"]: m for m in data.get("messages", [])}
        self.refs: Dict[str, str] = {}

    @classmethod
    def load(cls, path: str) -> "OscSpec":
        with open(path, encoding="utf-8") as f:
            return cls(yaml.safe_load(f))

    # -- values --------------------------------------------------------------

    def is_board_map(self, value: Any) -> bool:
        return (
            isinstance(value, dict)
            and len(value) > 0
            and all(isinstance(k, str) and BOARD_KEY.fullmatch(k) for k in value)
        )

    def per_board(self, value: Any) -> Dict[str, Any]:
        """{board: value}; a plain value applies to every board."""
        if self.is_board_map(value):
            return dict(value)
        return {b: value for b in self.boards}

    def boards_of(self, item: Dict[str, Any]) -> List[str]:
        """The boards an entry is documented for (``boards``, else every board), in the order of the spec."""
        only = item.get("boards")
        return [b for b in self.boards if b in only] if only else list(self.boards)

    def show(self, value: Any, fmt=str, boards: Optional[List[str]] = None) -> str:
        """A value that may differ between the boards, as text (`STEP400: 1-4, STEP800: 1-8`).

        ``boards``: the boards of the entry. The values of the other boards are left out, and with one
        board left no board name is shown.
        """
        if value is None:
            return ""
        per = self.per_board(value) if self.is_board_map(value) else None
        if per is None:
            return fmt(value)
        if boards:
            per = {b: v for b, v in per.items() if b in boards}
        texts = {b: fmt(v) for b, v in per.items()}
        if not texts:
            return ""
        if len(set(texts.values())) == 1 and (len(texts) == len(boards or self.boards) or len(texts) == 1):
            return next(iter(texts.values()))
        return ", ".join(f"{b}: {t}" for b, t in texts.items())

    @staticmethod
    def range_text(r: Any) -> str:
        if isinstance(r, list) and len(r) == 2:
            return f"{r[0]} to {r[1]}"
        return str(r)

    def expand(self, arg: Dict[str, Any]) -> Dict[str, Any]:
        """Apply ``use:`` (the fields written on the argument win)."""
        if "use" not in arg:
            return dict(arg)
        out = dict(self.params.get(arg["use"], {}))
        out.setdefault("name", arg["use"])
        out.update({k: v for k, v in arg.items() if k != "use"})
        return out

    def default_of(self, arg: Dict[str, Any]) -> Any:
        if "setting" in arg:
            for s in self.settings:
                if s["key"] == arg["setting"] or arg["setting"] in s.get("aliases", []):
                    return s.get("default")
            return None
        return arg.get("default")

    # -- text ----------------------------------------------------------------

    def text(self, item: Any) -> str:
        """English text of ``{en, ja}`` (or a plain string) as one-line reStructuredText."""
        if isinstance(item, dict):
            item = item.get("en", "")
        return self.rst(" ".join(str("" if item is None else item).split()))

    def rst(self, text: str) -> str:
        def link(m: "re.Match[str]") -> str:
            ref = self.refs.get(m.group(1))
            return f":py:class:`~{ref}`" if ref else f"``{m.group(1)}``"

        text = LINK_RE.sub(link, text)
        parts = re.split(r"(``[^`]*``|:py:class:`[^`]*`|`[^`]+`)", text)
        out = []
        for p in parts:
            if p.startswith(":py:class:") or p.startswith("``"):
                out.append(p)
            elif p.startswith("`") and p.endswith("`") and len(p) > 2:
                out.append("``" + p[1:-1] + "``")
            else:
                out.append(re.sub(r"(?<=\w)_(?=\s|[.,;:)]|$)", r"\\_", re.sub(r"([*|])", r"\\\1", p)))
        return "".join(out)


def list_table(title: str, header: List[str], rows: List[List[str]]) -> List[str]:
    widths = ",".join(["1"] * len(header))
    lines = [f"**{title}**", "", ".. list-table::", "   :header-rows: 1", f"   :widths: {widths}", ""]
    for row in [header] + rows:
        for j, c in enumerate(row):
            prefix = "   * -" if j == 0 else "     -"
            lines.append(f"{prefix} {c}" if c else prefix)
    lines.append("")
    return lines


def argument_lines(spec: OscSpec, item: Dict[str, Any], is_message: bool) -> List[str]:
    args = [spec.expand(a) for a in item.get("args", [])]
    if not args:
        return []
    rows = []
    value_blocks: List[List[str]] = []
    boards = spec.boards_of(item)
    for a in args:
        name = a.get("name", "")
        if a.get("repeat") == "motors":
            name += " (one per motor)"
        default = spec.default_of(a)
        rng = spec.show(a.get("range"), spec.range_text, boards) if "range" in a else ""
        if "value" in a:
            rng = f"always ``{a['value']}``"
        elif a.get("values") and not rng:
            rng = "see below"
        rows.append(
            [
                f"``{name}``" + (f" (since {a['since']})" if a.get("since") else ""),
                a.get("type", ""),
                rng,
                a.get("unit", ""),
                "" if default is None else spec.show(default, boards=boards),
                spec.text(a.get("description")),
            ]
        )
        if a.get("values"):
            vrows = []
            for v in a["values"]:
                extra = []
                if v.get("boards"):
                    extra.append("only " + ", ".join(v["boards"]))
                if v.get("since"):
                    extra.append("since firmware " + str(v["since"]))
                vtext = spec.text(v) if "en" in v else ""
                for ch in v.get("changes", []):
                    vtext += f" (firmware {ch['version']}: {spec.text(ch)})"
                vrows.append([f"``{v['value']}``", vtext, ", ".join(extra)])
            value_blocks.append(list_table(f"Values of {name}", ["Value", "Description", "Note"], vrows))
    header = ["Argument", "Type", "Range", "Unit", "Default", "Description"]
    if not any(r[3] for r in rows):
        header.pop(3)
        rows = [r[:3] + r[4:] for r in rows]
    lines = list_table("Arguments" if not is_message else "Message arguments", header, rows)
    for block in value_blocks:
        lines += block
    return lines


def table_lines(spec: OscSpec, item: Dict[str, Any]) -> List[str]:
    """The ``tables`` of the entry (one table per board when the rows differ between the boards)."""
    lines: List[str] = []
    for t in item.get("tables", []):
        header = [spec.text(c) for c in t["columns"]]
        title = spec.text(t.get("title", ""))
        rows = t["rows"]
        groups = rows.items() if spec.is_board_map(rows) else [(None, rows)]
        for board, board_rows in groups:
            name = f"{title} - {board}" if board else title
            body = [[spec.text(c) for c in row] for row in board_rows]
            lines += list_table(name or "Table", header, body)
    return lines


def reply_lines(spec: OscSpec, item: Dict[str, Any]) -> List[str]:
    lines: List[str] = []
    for key, title in (("response", "Replies"), ("notifies", "Reports")):
        entries = item.get(key, [])
        if not entries:
            continue
        bullets = []
        for e in entries:
            addr = e if isinstance(e, str) else e["message"]
            ref = spec.refs.get(addr)
            text = f":py:class:`~{ref}`" if ref else f"``{addr}``"
            if not isinstance(e, str) and e.get("when"):
                text += f": {spec.text(e['when'])}"
            bullets.append(f"- {text}")
        lines += [f"**{title}**", ""] + bullets + [""]
    if item.get("errors"):
        names = ", ".join(f"``{e}``" for e in item["errors"])
        lines += ["**Errors** (``errorText`` of :py:class:`~stepseries.responses.ErrorCommand`)", "", names, ""]
    return lines


def change_lines(spec: OscSpec, item: Dict[str, Any]) -> List[str]:
    changes = item.get("changes", [])
    since = item.get("since")
    if not changes and not since:
        return []
    lines = ["**Changes**", ""]
    if since:
        lines += [f"- New in firmware {since}."]
    for ch in changes:
        lines += [f"- Firmware {ch['version']}: {spec.text(ch)}"]
    return lines + [""]


def lines_for(spec: OscSpec, item: Dict[str, Any], is_message: bool) -> List[str]:
    lines = argument_lines(spec, item, is_message)
    lines += table_lines(spec, item)
    if not is_message:
        lines += reply_lines(spec, item)
    lines += change_lines(spec, item)
    return lines


def class_address(obj: Any) -> Optional[str]:
    field = getattr(obj, "__dataclass_fields__", {}).get("address")
    return field.default if field is not None and isinstance(field.default, str) else None


def process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None:
    spec: Optional[OscSpec] = getattr(app.env, "osc_spec", None)
    if spec is None or what not in ("class", "exception"):
        return
    if name.startswith("stepseries.commands."):
        item = spec.commands.get(class_address(obj) or "")
        is_message = False
    elif name.startswith("stepseries.responses."):
        item = spec.messages.get(class_address(obj) or "")
        is_message = True
    else:
        return
    if item is None:
        return
    extra = lines_for(spec, item, is_message)
    if extra:
        if lines and lines[-1].strip():
            lines.append("")
        lines.extend(extra)


def load_spec(app: Sphinx) -> None:
    path = app.config.osc_spec_path
    if not path:
        logger.info("osc_spec: no osc_spec_path, the argument tables are not added")
        app.env.osc_spec = None  # type: ignore[attr-defined]
        return
    path = path if os.path.isabs(path) else os.path.join(app.confdir, path)
    if not os.path.isfile(path):
        raise ExtensionError(f"osc_spec: osc_spec_path {path} does not exist")
    spec = OscSpec.load(path)
    refs: Dict[str, str] = {}
    from stepseries import commands, responses  # imported late: the path is set up by conf.py

    for addr in spec.messages:
        for cls in vars(responses).values():
            if isinstance(cls, type) and class_address(cls) == addr:
                refs[addr] = f"stepseries.responses.{cls.__name__}"
    for addr in spec.commands:
        for cls in vars(commands).values():
            if isinstance(cls, type) and class_address(cls) == addr:
                refs[addr] = f"stepseries.commands.{cls.__name__}"
    spec.refs = refs
    app.env.osc_spec = spec  # type: ignore[attr-defined]


def setup(app: Sphinx) -> Dict[str, Any]:
    app.add_config_value("osc_spec_path", os.environ.get("STEPSERIES_OSC_SPEC", ""), "env")
    app.connect("builder-inited", load_spec)
    app.connect("autodoc-process-docstring", process_docstring)
    return {"version": "1.0", "parallel_read_safe": False, "parallel_write_safe": True}
