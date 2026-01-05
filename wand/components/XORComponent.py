from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort
from wand.cli.formats import parse_input


class XORComponent(FlowComponent):
    """
    XORs bytes with a repeating key.
    """
    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        key_str = self.config.get("key", "0x00")
        self.key = parse_input(key_str).bytes

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        xored = bytearray()
        for i in range(len(data)):
            xored.append(data[i] ^ self.key[i % len(self.key)])
        self.out_port.send(bytes(xored))
