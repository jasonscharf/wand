from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class UNIXTimestampToWindowsFiletimeComponent(FlowComponent):
    """
    Converts a UNIX timestamp to a Windows Filetime value.
    """
    op_id = "unix_timestamp_to_windows_filetime"
    display_name = "UNIX Timestamp to Windows Filetime"
    description = "Converts a UNIX timestamp to a Windows Filetime value (100-nanosecond intervals since January 1, 1601 UTC)."
    args = [
        {
            "name": "Input units",
            "type": "option",
            "value": ["Seconds (s)", "Milliseconds (ms)", "Microseconds (μs)", "Nanoseconds (ns)"],
            "default": "Seconds (s)"
        },
        {
            "name": "Output format",
            "type": "option",
            "value": ["Decimal", "Hex (big endian)", "Hex (little endian)"],
            "default": "Decimal"
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.units = self.config.get("input_units", "Seconds (s)")
        self.format = self.config.get("output_format", "Decimal")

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

        # Convert to 100-nanosecond intervals
        if self.units == "Seconds (s)":
            intervals = int(ts * 10000000)
        elif self.units == "Milliseconds (ms)":
            intervals = int(ts * 10000)
        elif self.units == "Microseconds (μs)":
            intervals = int(ts * 10)
        elif self.units == "Nanoseconds (ns)":
            intervals = int(ts / 100)
        else:
            self.out_port.send(b"Unrecognised unit")
            return

        # Windows epoch is 1601-01-01. Offset from UNIX epoch (1970-01-01) is 11644473600 seconds.
        # In 100-ns intervals: 116444736000000000
        filetime = intervals + 116444736000000000

        if self.format == "Decimal":
            res = str(filetime)
        elif "Hex" in self.format:
            h = hex(filetime)[2:]
            if len(h) % 2 != 0:
                h = "0" + h
            
            if "little endian" in self.format:
                res = "".join(reversed([h[i:i+2] for i in range(0, len(h), 2)]))
            else:
                res = h
        else:
            res = str(filetime)

        self.out_port.send(res.encode())
