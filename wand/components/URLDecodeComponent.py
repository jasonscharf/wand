import urllib.parse
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class URLDecodeComponent(FlowComponent):
    """
    URL decodes input string.
    """
    op_id = "url_decode"
    display_name = "URL Decode"
    description = "Decodes percent-encoded characters."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: str):
        if not isinstance(data, str):
            data = str(data)
        self.out_port.send(urllib.parse.unquote(data))
