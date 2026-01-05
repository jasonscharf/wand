import urllib.parse
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort

class URLEncodeComponent(FlowComponent):
    """
    URL encodes input string.
    """
    op_id = "url_encode"
    display_name = "URL Encode"
    description = "Percent-encodes all non-ASCII or reserved characters."
    args = [
        {"name": "All characters", "type": "boolean", "default": False}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)
        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: str):
        if not isinstance(data, str):
            data = str(data)
        self.out_port.send(urllib.parse.quote(data))
