import hashlib
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class MD5Component(FlowComponent):
    """Calculates MD5 hash of input bytes."""
    op_id = "md5"
    display_name = "MD5"
    description = "MD5 (Message-Digest algorithm 5) is a widely used cryptographic hash function with a 128-bit hash value. MD5 is now considered cryptographically broken."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        if hasattr(data, 'encode'): data = data.encode('utf-8')
        self.out_port.send(hashlib.md5(data).hexdigest())
