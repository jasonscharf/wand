import base58
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class Base58EncodeComponent(FlowComponent):
    """
    Encodes input bytes to Base58 string.
    """
    op_id = "base58_encode"
    display_name = "Base58 Encode"
    description = "Encodes raw data into a Base58 string (often used in Bitcoin)."
    args = [
        {"name": "Alphabet", "type": "string", "default": "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"}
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
        encoded = base58.b58encode(data).decode('utf-8')
        self.out_port.send(encoded)
