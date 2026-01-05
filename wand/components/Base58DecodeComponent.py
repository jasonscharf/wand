import base58
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class Base58DecodeComponent(FlowComponent):
    """
    Decodes Base58 string to bytes.
    """
    op_id = "base58_decode"
    display_name = "Base58 Decode"
    description = "Decodes a Base58 string back to raw data."
    args = [
        {"name": "Alphabet", "type": "string", "default": "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)
        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: str):
        if hasattr(data, 'encode'):
            data = data.encode('utf-8')
        decoded = base58.b58decode(data)
        self.out_port.send(decoded)
