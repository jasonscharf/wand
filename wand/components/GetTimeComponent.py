import datetime
from typing import Any
import pytz
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class GetTimeComponent(FlowComponent):
    """
    Returns the current time in a specified format and timezone.
    """
    op_id = "get_time"
    display_name = "Get Time"
    description = "Returns the current time in a specified format and timezone."
    args = [
        {
            "name": "Format string",
            "type": "string",
            "default": "%Y-%m-%d %H:%M:%S"
        },
        {
            "name": "Timezone",
            "type": "option",
            "value": ["UTC"] + pytz.all_timezones,
            "default": "UTC"
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.fmt = self.config.get("format_string", "%Y-%m-%d %H:%M:%S")
        self.tz_name = self.config.get("timezone", "UTC")

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        # Data is ignored, this component generates time on trigger
        try:
            tz = pytz.timezone(self.tz_name)
            now = datetime.datetime.now(tz)
            
            # Simple Moment.js mapping for convenience
            python_fmt = self.fmt.replace("YYYY", "%Y").replace("YY", "%y")\
                                .replace("MMMM", "%B").replace("MMM", "%b")\
                                .replace("MM", "%m")\
                                .replace("DD", "%d").replace("D", "%-d")\
                                .replace("HH", "%H").replace("mm", "%M").replace("ss", "%S")
            
            res = now.strftime(python_fmt)
            self.out_port.send(res.encode())
        except Exception as e:
            self.context.logger.error(f"Get Time error: {e}")
            self.out_port.send(b"Error getting time.")
