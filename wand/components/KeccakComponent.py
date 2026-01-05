from Crypto.Hash import keccak
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class KeccakComponent(FlowComponent):
    """
    Calculates Keccak hash (original Keccak, not NIST SHA3).
    Config 'size' can be 224, 256, 384, 512. Default 256.
    """
    op_id = "keccak"
    display_name = "Keccak"
    description = "Keccak is a versatile cryptographic function, best known as the winner of the SHA-3 competition."
    args = [
        {"name": "Size", "type": "option", "value": ["512", "384", "256", "224"], "default": "256"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)
        
        self.size = self.config.get("size", 256)

    def handle_data(self, data: bytes):
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'):
                data = data.encode()
            else:
                data = str(data).encode()
        
        h = keccak.new(digest_bits=self.size, data=data)
        self.out_port.send(h.hexdigest())
