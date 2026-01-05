import datetime
import calendar
from typing import Any
from dateutil import parser
import pytz
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ParseDateTimeComponent(FlowComponent):
    """
    Parses a DateTime string and displays it with detailed information.
    """
    op_id = "parse_date_time"
    display_name = "Parse DateTime"
    description = "Parses a DateTime string and displays it with detailed information (Date, Time, Timezone, DST, Leap Year, etc.)."
    args = [
        {
            "name": "Input format string",
            "type": "string",
            "default": ""
        },
        {
            "name": "Input timezone",
            "type": "option",
            "value": ["UTC"] + pytz.all_timezones,
            "default": "UTC"
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.fmt = self.config.get("input_format_string", "")
        self.tz_name = self.config.get("input_timezone", "UTC")

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        try:
            # Handle format mapping if possible, else use dateutil's flexible parsing
            if self.fmt:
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
                python_fmt = pattern.sub(lambda m: mapping[m.group(0)], self.fmt)
                dt = datetime.datetime.strptime(data, python_fmt)
            else:
                dt = parser.parse(data)

            # Apply timezone
            tz = pytz.timezone(self.tz_name)
            if dt.tzinfo is None:
                dt = tz.localize(dt)
            else:
                dt = dt.astimezone(tz)

            # Gather info
            res = []
            res.append(f"Date: {dt.strftime('%A %d %B %Y')}")
            res.append(f"Time: {dt.strftime('%H:%M:%S')}")
            res.append(f"Period: {dt.strftime('%p')}")
            res.append(f"Timezone: {dt.tzname()}")
            res.append(f"UTC offset: {dt.strftime('%z')}")
            res.append("")
            res.append(f"Daylight Saving Time: {bool(dt.dst())}")
            is_leap = calendar.isleap(dt.year)
            res.append(f"Leap year: {is_leap}")
            days_in_month = calendar.monthrange(dt.year, dt.month)[1]
            res.append(f"Days in this month: {days_in_month}")
            res.append("")
            res.append(f"Day of year: {dt.timetuple().tm_yday}")
            res.append(f"Week number: {dt.isocalendar()[1]}")
            quarter = (dt.month - 1) // 3 + 1
            res.append(f"Quarter: {quarter}")

            self.out_port.send("\n".join(res).encode())

        except Exception as e:
            self.context.logger.error(f"Parse DateTime error: {e}")
            self.out_port.send(b"Invalid date or format.")
