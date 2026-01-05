import datetime
from typing import Any
from dateutil import parser
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class DateTimeDeltaComponent(FlowComponent):
    """
    Calculates the difference between two datetime strings.
    """
    op_id = "date_time_delta"
    display_name = "DateTime Delta"
    description = "Calculates the difference between two datetime strings."
    args = [
        {
            "name": "Delimiter",
            "type": "string",
            "default": "\\n\\n"
        },
        {
            "name": "Output units",
            "type": "option",
            "value": ["Seconds (s)", "Minutes (m)", "Hours (h)", "Days (d)", "Weeks (w)"],
            "default": "Seconds (s)"
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.delim = self.config.get("delimiter", "\\n\\n").replace("\\n", "\n")
        self.units = self.config.get("output_units", "Seconds (s)")

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        samples = data.split(self.delim)
        if len(samples) < 2:
            self.context.logger.error("DateTime Delta requires at least two inputs.")
            self.out_port.send(b"Provide two dates separated by delimiter.")
            return

        try:
            d1 = parser.parse(samples[0])
            d2 = parser.parse(samples[1])

            # Ensure both are offset-aware or both are naive if no timezone provided
            # dateutil.parser usually handles this well
            delta = d2 - d1
            total_seconds = delta.total_seconds()

            if self.units == "Seconds (s)":
                res = total_seconds
            elif self.units == "Minutes (m)":
                res = total_seconds / 60.0
            elif self.units == "Hours (h)":
                res = total_seconds / 3600.0
            elif self.units == "Days (d)":
                res = total_seconds / 86400.0
            elif self.units == "Weeks (w)":
                res = total_seconds / (86400.0 * 7)
            else:
                res = total_seconds

            self.out_port.send(str(res).encode())

        except Exception as e:
            self.context.logger.error(f"DateTime Delta error: {e}")
            self.out_port.send(b"Invalid date format.")
