from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToBCDComponent(FlowComponent):
    """
    Binary-Coded Decimal (BCD) encoding of decimal numbers.
    """
    op_id = "to_bcd"
    display_name = "To BCD"
    description = "Binary-Coded Decimal (BCD) is a class of binary encodings of decimal numbers where each decimal digit is represented by a fixed number of bits."
    args = [
        {
            "name": "Scheme",
            "type": "option",
            "value": ["8 4 2 1", "7 4 2 1", "4 2 2 1", "2 4 2 1", "8 4 -2 -1", "Excess-3", "IBM 8 4 2 1"],
            "default": "8 4 2 1"
        },
        {
            "name": "Packed",
            "type": "boolean",
            "default": True
        },
        {
            "name": "Signed",
            "type": "boolean",
            "default": False
        },
        {
            "name": "Output format",
            "type": "option",
            "value": ["Nibbles", "Bytes", "Raw"],
            "default": "Raw"
        }
    ]

    ENCODING_LOOKUP = {
        "8 4 2 1":     [0,  1,  2,  3,  4,  5,  6,  7,  8,  9],
        "7 4 2 1":     [0,  1,  2,  3,  4,  5,  6,  8,  9,  10],
        "4 2 2 1":     [0,  1,  4,  5,  8,  9,  12, 13, 14, 15],
        "2 4 2 1":     [0,  1,  2,  3,  4,  11, 12, 13, 14, 15],
        "8 4 -2 -1":   [0,  7,  6,  5,  4,  11, 10, 9,  8,  15],
        "Excess-3":    [3,  4,  5,  6,  7,  8,  9,  10, 11, 12],
        "IBM 8 4 2 1": [10, 1,  2,  3,  4,  5,  6,  7,  8,  9],
    }

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.scheme = self.config.get("scheme", "8 4 2 1")
        self.packed = self.config.get("packed", True)
        self.signed = self.config.get("signed", False)
        self.output_format = self.config.get("output_format", "Raw")

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        # Clean input: keep only digits and check for sign
        is_negative = "-" in data
        digits = [int(d) for d in data if d.isdigit()]

        if not digits:
            self.out_port.send(b"")
            return

        encoding = self.ENCODING_LOOKUP.get(self.scheme, self.ENCODING_LOOKUP["8 4 2 1"])
        nibbles = [encoding[d] for d in digits]

        if self.signed:
            if self.packed and len(digits) % 2 == 0:
                nibbles.insert(0, encoding[0])
            # 12 ("C") for +, 13 ("D") for -
            nibbles.append(13 if is_negative else 12)

        res_bytes = []
        if self.packed:
            # Packed: 2 nibbles per byte
            current_byte = 0
            is_high = True
            for n in nibbles:
                if is_high:
                    current_byte = (n << 4) & 0xF0
                else:
                    current_byte |= (n & 0x0F)
                    res_bytes.append(current_byte)
                is_high = not is_high
            if not is_high:
                res_bytes.append(current_byte)
        else:
            # Unpacked: 1 nibble per byte (low nibble)
            res_bytes = nibbles

        if self.output_format == "Nibbles":
            res = " ".join([bin(n)[2:].zfill(4) for n in nibbles])
            self.out_port.send(res.encode())
        elif self.output_format == "Bytes":
            res = " ".join([bin(b)[2:].zfill(8) for b in res_bytes])
            self.out_port.send(res.encode())
        else:
            self.out_port.send(bytes(res_bytes))
