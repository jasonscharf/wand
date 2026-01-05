import datetime
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromUNIXTimestampComponent(FlowComponent):
    """
    Converts a UNIX timestamp to a datetime string.
    """
    op_id = "from_unix_timestamp"
    display_name = "From UNIX Timestamp"
    description = "Converts a UNIX timestamp to a datetime string."
    args = [
        {
            "name": "Units",
            "type": "option",
            "value": ["Seconds (s)", "Milliseconds (ms)", "Microseconds (μs)", "Nanoseconds (ns)"],
            "default": "Seconds (s)"
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.units = self.config.get("units", "Seconds (s)")

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        try:
            ts = float(data)
        except (ValueError, TypeError):
            self.context.logger.error(f"Invalid timestamp: {data}")
            self.out_port.send(b"")
            return

        if self.units == "Seconds (s)":
            dt = datetime.datetime.fromtimestamp(ts, tz=datetime.timezone.utc)
            fmt = "%a %-d %B %Y %H:%M:%S"
        elif self.units == "Milliseconds (ms)":
            dt = datetime.datetime.fromtimestamp(ts / 1000.0, tz=datetime.timezone.utc)
            fmt = "%a %-d %B %Y %H:%M:%S.%f"
        elif self.units == "Microseconds (μs)":
            dt = datetime.datetime.fromtimestamp(ts / 1000000.0, tz=datetime.timezone.utc)
            fmt = "%a %-d %B %Y %H:%M:%S.%f"
        elif self.units == "Nanoseconds (ns)":
            dt = datetime.datetime.fromtimestamp(ts / 1000000000.0, tz=datetime.timezone.utc)
            fmt = "%a %-d %B %Y %H:%M:%S.%f"
        else:
            self.out_port.send(b"Unrecognised unit")
            return

        res = dt.strftime(fmt)
        if "." in res and (self.units != "Seconds (s)"):
            # Truncate microseconds to 3 digits (milliseconds) if it's ms/us/ns to match CyberChef
            # CyberChef uses .SSS for ms, us, and ns
            parts = res.split(".")
            if len(parts) > 1:
                res = parts[0] + "." + parts[1][:3]
        
        self.out_port.send((res + " UTC").encode())
