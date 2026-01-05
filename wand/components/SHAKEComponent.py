from Crypto.Hash import SHAKE128, SHAKE256
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class SHAKEComponent(FlowComponent):
    """
    Calculates SHAKE hash.
    Config 'size' can be 128 or 256. Default 256.
    Config 'length' determines the output bytes length. Default 32.
    """
    op_id = "shake"
    display_name = "SHAKE"
    description = "SHAKE is a variable-length output hash function based on the Keccak algorithm."
    args = [
        {"name": "Size", "type": "option", "value": ["128", "256"], "default": "256"},
        {"name": "Output length", "type": "number", "default": 32}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)
        
        self.size = self.config.get("size", 256)
        self.length = self.config.get("length", 32)

    def handle_data(self, data: bytes):
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'):
                data = data.encode()
            else:
                data = str(data).encode()

        if self.size == 128:
            h = SHAKE128.new(data)
        else:
            h = SHAKE256.new(data)

        digest = h.read(self.length)
        self.out_port.send(digest.hex())
