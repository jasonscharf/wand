from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort
from wand.cli.formats import to_hexdump


class HexdumpComponent(FlowComponent):
    """
    Generates a hexdump of the input bytes.
    """
    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        self.out_port.send(to_hexdump(data))
