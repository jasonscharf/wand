from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class RotateLeftComponent(FlowComponent):
    """
    Rotates each byte to the left by the number of bits specified, optionally carrying the excess bits over to the next byte.
    """
    op_id = "rotate_left"
    display_name = "Rotate left"
    description = "Rotates each byte to the left by the number of bits specified, optionally carrying the excess bits over to the next byte."
    args = [
        {
            "name": "Amount",
            "type": "number",
            "default": 1
        },
        {
            "name": "Carry through",
            "type": "boolean",
            "default": False
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.amount = int(self.config.get("amount", 1)) % 8
        self.carry = self.config.get("carry_through", False)

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        if not data:
            self.out_port.send(data)
            return

        res = bytearray()
        if self.carry:
            # Carry bit rotation across the whole byte array
            # This is essentially shifting a bit stream
            bits = "".join(bin(b)[2:].zfill(8) for b in data)
            rotated_bits = bits[self.amount:] + bits[:self.amount]
            for i in range(0, len(rotated_bits), 8):
                res.append(int(rotated_bits[i:i+8], 2))
        else:
            # Simple rotation per byte
            for b in data:
                rotated = ((b << self.amount) | (b >> (8 - self.amount))) & 0xFF
                res.append(rotated)
        
        self.out_port.send(bytes(res))
