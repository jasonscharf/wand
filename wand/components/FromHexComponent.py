from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromHexComponent(FlowComponent):
    """
    Converts hex string to bytes.
    """
    op_id = "from_hex"
    display_name = "From Hex"
    description = "Converts a hex string back into raw data."
    args = [
        {"name": "Delimiter", "type": "option", "value": ["Auto", "None", "Space", "Percent", "Comma", "Semi-colon", "Colon", "Line feed", "CRLF"], "default": "Auto"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: str):
        if data.startswith("0x"):
            data = data[2:]
        self.out_port.send(bytes.fromhex(data))
