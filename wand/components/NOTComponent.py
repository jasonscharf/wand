from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class NOTComponent(FlowComponent):
    """
    NOT the input.
    """
    op_id = "not"
    display_name = "NOT"
    description = "Bitwise NOT the input (inverts each byte)."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        res = bytearray()
        for b in data:
            res.append(~b & 0xFF)
        self.out_port.send(bytes(res))
