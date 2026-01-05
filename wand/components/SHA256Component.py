import hashlib
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class SHA256Component(FlowComponent):
    """Calculates SHA256 hash of input bytes."""
    op_id = "sha256"
    display_name = "SHA256"
    description = "SHA256 (Secure Hash Algorithm 256-bit) is a cryptographic hash function with a 256-bit hash value. It is used in many security protocols and notably in Bitcoin."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        if hasattr(data, 'encode'): data = data.encode('utf-8')
        self.out_port.send(hashlib.sha256(data).hexdigest())
