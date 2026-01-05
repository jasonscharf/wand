import hashlib
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class SHA1Component(FlowComponent):
    """Calculates SHA1 hash of input bytes."""
    op_id = "sha1"
    display_name = "SHA1"
    description = "SHA1 (Secure Hash Algorithm 1) is a cryptographic hash function which takes an input and produces a 160-bit hash value. SHA1 is no longer considered secure."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        if hasattr(data, 'encode'): data = data.encode('utf-8')
        self.out_port.send(hashlib.sha1(data).hexdigest())
