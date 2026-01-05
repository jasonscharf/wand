from Crypto.Hash import SHA3_256, SHA3_224, SHA3_384, SHA3_512
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class SHA3Component(FlowComponent):
    """
    Calculates SHA3 hash.
    Config 'size' can be 224, 256, 384, 512. Default 256.
    """
    op_id = "sha3"
    display_name = "SHA3"
    description = "SHA3 (Secure Hash Algorithm 3) is the latest member of the Secure Hash Algorithm family of standards. It is based on the Keccak algorithm."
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

        if self.size == 224:
            h = SHA3_224.new(data)
        elif self.size == 384:
            h = SHA3_384.new(data)
        elif self.size == 512:
            h = SHA3_512.new(data)
        else: # 256
            h = SHA3_256.new(data)

        self.out_port.send(h.hexdigest())
