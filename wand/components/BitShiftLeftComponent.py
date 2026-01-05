from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class BitShiftLeftComponent(FlowComponent):
    """
    Shifts the bits in each byte towards the left by the specified amount.
    """
    op_id = "bit_shift_left"
    display_name = "Bit shift left"
    description = "Shifts the bits in each byte towards the left by the specified amount."
    args = [
        {
            "name": "Amount",
            "type": "number",
            "default": 1
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.amount = int(self.config.get("amount", 1))

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        res = bytearray()
        for b in data:
            res.append((b << self.amount) & 0xFF)
        self.out_port.send(bytes(res))
