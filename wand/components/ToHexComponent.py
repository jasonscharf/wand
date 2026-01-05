from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToHexComponent(FlowComponent):
    """
    Converts input bytes to hex string.
    """
    op_id = "to_hex"
    display_name = "To Hex"
    description = "Converts the input data into a hex string."
    args = [
        {"name": "Delimiter", "type": "option", "value": ["None", "Space", "Percent", "Comma", "Semi-colon", "Colon", "Line feed", "CRLF"], "default": "Space"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)
        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        self.out_port.send(data.hex())
