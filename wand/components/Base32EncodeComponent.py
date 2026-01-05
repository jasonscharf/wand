import base64
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class Base32EncodeComponent(FlowComponent):
    """
    Encodes input bytes to Base32 string.
    """
    op_id = "base32_encode"
    display_name = "Base32 Encode"
    description = "Encodes raw data into a Base32 string."
    args = [
        {"name": "Alphabet", "type": "string", "default": "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)
        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'):
                data = data.encode()
            else:
                data = str(data).encode()
        encoded = base64.b32encode(data).decode('utf-8')
        self.out_port.send(encoded)
