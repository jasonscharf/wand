import base64
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class Base64DecodeComponent(FlowComponent):
    """
    Decodes Base64 input to bytes.
    """
    op_id = "base64_decode"
    display_name = "Base64 Decode"
    description = "Decodes a Base64 string back to raw data."
    args = [
        {"name": "Alphabet", "type": "string", "default": "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)
        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: str):
        if hasattr(data, 'encode'):
            data = data.encode('utf-8')
        decoded = base64.b64decode(data)
        self.out_port.send(decoded)
