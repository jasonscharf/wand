import datetime
from typing import Any
from dateutil import parser
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToUNIXTimestampComponent(FlowComponent):
    """
    Parses a datetime string and returns the corresponding UNIX timestamp.
    """
    op_id = "to_unix_timestamp"
    display_name = "To UNIX Timestamp"
    description = "Parses a datetime string and returns the corresponding UNIX timestamp."
    args = [
        {
            "name": "Units",
            "type": "option",
            "value": ["Seconds (s)", "Milliseconds (ms)", "Microseconds (μs)", "Nanoseconds (ns)"],
            "default": "Seconds (s)"
        },
        {
            "name": "Treat as UTC",
            "type": "boolean",
            "default": True
        },
        {
            "name": "Show parsed datetime",
            "type": "boolean",
            "default": True
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.units = self.config.get("units", "Seconds (s)")
        self.treat_utc = self.config.get("treat_as_utc", True)
        self.show_dt = self.config.get("show_parsed_datetime", True)

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        try:
            # Use dateutil for flexible parsing
            dt = parser.parse(data)
            if self.treat_utc and dt.tzinfo is None:
                dt = dt.replace(tzinfo=datetime.timezone.utc)
            
            ts = dt.timestamp()
            
            if self.units == "Seconds (s)":
                res_val = int(ts)
            elif self.units == "Milliseconds (ms)":
                res_val = int(ts * 1000)
            elif self.units == "Microseconds (μs)":
                res_val = int(ts * 1000000)
            elif self.units == "Nanoseconds (ns)":
                res_val = int(ts * 1000000000)
            else:
                self.out_port.send(b"Unrecognised unit")
                return

            if self.show_dt:
                utc_dt = dt.astimezone(datetime.timezone.utc)
                dt_str = utc_dt.strftime("%a %-d %B %Y %H:%M:%S")
                res = f"{res_val} ({dt_str} UTC)"
            else:
                res = str(res_val)

            self.out_port.send(res.encode())

        except Exception as e:
            self.context.logger.error(f"Error parsing date: {e}")
            self.out_port.send(b"Invalid date")
