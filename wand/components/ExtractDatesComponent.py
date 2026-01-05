import re
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ExtractDatesComponent(FlowComponent):
    """
    Extracts dates in various formats (yyyy-mm-dd, dd/mm/yyyy, mm/dd/yyyy).
    """
    op_id = "extract_dates"
    display_name = "Extract dates"
    description = "Extracts dates in various formats (yyyy-mm-dd, dd/mm/yyyy, mm/dd/yyyy)."
    args = [
        {
            "name": "Display total",
            "type": "boolean",
            "default": False
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.display_total = self.config.get("display_total", False)

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        # Regex patterns from CyberChef (ExtractDates.mjs)
        # yyyy-mm-dd
        date1 = r"(?:19|20)\d\d[- /.](?:0[1-9]|1[012])[- /.](?:0[1-9]|[12][0-9]|3[01])"
        # dd/mm/yyyy
        date2 = r"(?:0[1-9]|[12][0-9]|3[01])[- /.](?:0[1-9]|1[012])[- /.](?:19|20)\d\d"
        # mm/dd/yyyy
        date3 = r"(?:0[1-9]|1[012])[- /.](?:0[1-9]|[12][0-9]|3[01])[- /.](?:19|20)\d\d"
        
        regex = f"{date1}|{date2}|{date3}"
        
        matches = re.findall(regex, data, re.IGNORECASE)
        
        if self.display_total:
            res = f"Total found: {len(matches)}\n\n" + "\n".join(matches)
        else:
            res = "\n".join(matches)
            
        self.out_port.send(res.encode())
