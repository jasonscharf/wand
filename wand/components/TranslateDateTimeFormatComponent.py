import datetime
from typing import Any
from dateutil import parser
import pytz
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class TranslateDateTimeFormatComponent(FlowComponent):
    """
    Parses a datetime string in one format/timezone and re-writes it in another.
    """
    op_id = "translate_date_time_format"
    display_name = "Translate DateTime Format"
    description = "Parses a datetime string in one format/timezone and re-writes it in another."
    args = [
        {
            "name": "Input format string",
            "type": "string",
            "default": "DD/MM/YYYY HH:mm:ss"
        },
        {
            "name": "Input timezone",
            "type": "option",
            "value": ["UTC"] + pytz.all_timezones,
            "default": "UTC"
        },
        {
            "name": "Output format string",
            "type": "string",
            "default": "dddd Do MMMM YYYY HH:mm:ss Z z"
        },
        {
            "name": "Output timezone",
            "type": "option",
            "value": ["UTC"] + pytz.all_timezones,
            "default": "UTC"
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.in_fmt = self.config.get("input_format_string", "")
        self.in_tz = self.config.get("input_timezone", "UTC")
        self.out_fmt = self.config.get("output_format_string", "%Y-%m-%d %H:%M:%S")
        self.out_tz = self.config.get("output_timezone", "UTC")

        self.in_port.on_receive(self.handle_data)

    def _map_moment_to_python(self, fmt: str) -> str:
        # Use regex for single-pass replacement to avoid recursive replacement issues
        mapping = {
            "YYYY": "%Y", "YY": "%y",
            "MMMM": "%B", "MMM": "%b", "MM": "%m", "M": "%-m",
            "DDDD": "%j", "DDD": "%-j", "DD": "%d", "D": "%-d",
            "dddd": "%A", "ddd": "%a",
            "HH": "%H", "H": "%-H", "hh": "%I", "h": "%-I",
            "mm": "%M", "m": "%-M",
            "ss": "%S", "s": "%-S",
            "SSS": "%f",
            "ZZ": "%z", "Z": "%z",
            "A": "%p", "a": "%p"
        }
        import re
        pattern = re.compile("|".join(re.escape(k) for k in sorted(mapping.keys(), key=len, reverse=True)))
        return pattern.sub(lambda m: mapping[m.group(0)], fmt)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        try:
            # Parse input
            if self.in_fmt:
                in_python_fmt = self._map_moment_to_python(self.in_fmt)
                dt = datetime.datetime.strptime(data, in_python_fmt)
            else:
                dt = parser.parse(data)

            # Apply input timezone
            tz_in = pytz.timezone(self.in_tz)
            if dt.tzinfo is None:
                dt = tz_in.localize(dt)
            else:
                dt = dt.astimezone(tz_in)

            # Translate to output timezone
            tz_out = pytz.timezone(self.out_tz)
            dt_out = dt.astimezone(tz_out)

            # Format output
            out_python_fmt = self._map_moment_to_python(self.out_fmt)
            res = dt_out.strftime(out_python_fmt)

            self.out_port.send(res.encode())

        except Exception as e:
            self.context.logger.error(f"Translate DateTime error: {e}")
            self.out_port.send(b"Invalid date or format.")
