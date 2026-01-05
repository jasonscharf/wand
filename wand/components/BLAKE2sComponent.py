from Crypto.Hash import BLAKE2s
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class BLAKE2sComponent(FlowComponent):
    """
    Calculates BLAKE2s hash.
    Config 'digest_size' (1-32). Default 32.
    """
    op_id = "blake2s"
    display_name = "BLAKE2s"
    description = "BLAKE2s is an optimized version of BLAKE, one of the five finalists in the NIST SHA-3 competition."
    args = [
        {"name": "Digest size", "type": "number", "default": 32}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)
        
        self.digest_size = self.config.get("digest_size", 32)

    def handle_data(self, data: bytes):
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'):
                data = data.encode()
            else:
                data = str(data).encode()

        h = BLAKE2s.new(digest_bits=self.digest_size*8, data=data)
        self.out_port.send(h.hexdigest())
