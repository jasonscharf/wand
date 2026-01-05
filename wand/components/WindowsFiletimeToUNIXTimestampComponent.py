from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class WindowsFiletimeToUNIXTimestampComponent(FlowComponent):
    """
    Converts a Windows Filetime value to a UNIX timestamp.
    """
    op_id = "windows_filetime_to_unix_timestamp"
    display_name = "Windows Filetime to UNIX Timestamp"
    description = "Converts a Windows Filetime value to a UNIX timestamp."
    args = [
        {
            "name": "Output units",
            "type": "option",
            "value": ["Seconds (s)", "Milliseconds (ms)", "Microseconds (μs)", "Nanoseconds (ns)"],
            "default": "Seconds (s)"
        },
        {
            "name": "Input format",
            "type": "option",
            "value": ["Decimal", "Hex (big endian)", "Hex (little endian)"],
            "default": "Decimal"
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.units = self.config.get("output_units", "Seconds (s)")
        self.format = self.config.get("input_format", "Decimal")

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        try:
            if "Hex" in self.format:
                if "little endian" in self.format:
                    # Reverse hex bytes
                    data = "".join(reversed([data[i:i+2] for i in range(0, len(data), 2)]))
                filetime = int(data, 16)
            else:
                filetime = int(data)
        except (ValueError, TypeError):
            self.context.logger.error(f"Invalid filetime format: {data}")
            self.out_port.send(b"")
            return

        # Windows epoch is 1601-01-01. Offset from UNIX epoch (1970-01-01) is 11644473600 seconds.
        # In 100-ns intervals: 116444736000000000
        intervals = filetime - 116444736000000000

        if self.units == "Seconds (s)":
            res_val = intervals / 10000000.0
        elif self.units == "Milliseconds (ms)":
            res_val = intervals / 10000.0
        elif self.units == "Microseconds (μs)":
            res_val = intervals / 10.0
        elif self.units == "Nanoseconds (ns)":
            res_val = intervals * 100.0
        else:
            self.out_port.send(b"Unrecognised unit")
            return

        # Format as string, avoiding scientific notation for large integers
        if res_val == int(res_val):
            res = str(int(res_val))
        else:
            res = f"{res_val:.7f}".rstrip('0').rstrip('.')

        self.out_port.send(res.encode())
