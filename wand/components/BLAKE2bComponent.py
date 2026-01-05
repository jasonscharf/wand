from Crypto.Hash import BLAKE2b
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class BLAKE2bComponent(FlowComponent):
    """
    Calculates BLAKE2b hash.
    Config 'digest_size' (1-64). Default 64.
    """
    op_id = "blake2b"
    display_name = "BLAKE2b"
    description = "BLAKE2b is an optimized version of BLAKE, one of the five finalists in the NIST SHA-3 competition."
    args = [
        {"name": "Digest size", "type": "number", "default": 64}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)
        
        self.digest_size = self.config.get("digest_size", 64)

    def handle_data(self, data: bytes):
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'):
                data = data.encode()
            else:
                data = str(data).encode()

        h = BLAKE2b.new(digest_bits=self.digest_size*8, data=data)
        self.out_port.send(h.hexdigest())
