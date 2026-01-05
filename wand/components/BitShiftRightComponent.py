from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class BitShiftRightComponent(FlowComponent):
    """
    Shifts the bits in each byte towards the right by the specified amount.
    """
    op_id = "bit_shift_right"
    display_name = "Bit shift right"
    description = "Shifts the bits in each byte towards the right by the specified amount."
    args = [
        {
            "name": "Amount",
            "type": "number",
            "default": 1
        },
        {
            "name": "Type",
            "type": "option",
            "value": ["Logical shift", "Arithmetic shift"]
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.amount = int(self.config.get("amount", 1))
        self.shift_type = self.config.get("type", "Logical shift")

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        res = bytearray()
        for b in data:
            if self.shift_type == "Arithmetic shift":
                # In Python, >> on signed integers is arithmetic shift.
                # But our bytes are unsigned (0-255). We need to simulate 8-bit signed.
                signed_b = b if b < 128 else b - 256
                shifted = signed_b >> self.amount
                res.append(shifted & 0xFF)
            else:
                # Logical shift for unsigned byte
                res.append((b >> self.amount) & 0xFF)
        self.out_port.send(bytes(res))
