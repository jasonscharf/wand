import base64
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class Base64EncodeComponent(FlowComponent):
    """
    Encodes input bytes to Base64 string.
    """
    op_id = "base64_encode"
    display_name = "Base64 Encode"
    description = "Encodes raw data into a Base64 string."
    args = [
        {"name": "Alphabet", "type": "string", "default": "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)
        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        encoded = base64.b64encode(data).decode('utf-8')
        self.out_port.send(encoded)
