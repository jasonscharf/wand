from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToBase92Component(FlowComponent):
    """
    Base92 is a notation for encoding arbitrary byte data.
    Actually implements Base91 as used in CyberChef.
    """
    op_id = "to_base92"
    display_name = "To Base92"
    description = "Base92 is a notation for encoding arbitrary byte data using a restricted set of symbols."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.in_port.on_receive(self.handle_data)

    def _base92_chr(self, val: int) -> str:
        if val == 0:
            return "!"
        elif val <= 61:
            return chr(ord("#") + val - 1)
        else:
            return chr(ord("a") + val - 62)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, str):
            data = data.encode('utf-8')

        res = []
        bit_string = ""

        # Processing bytes
        for b in data:
            bit_string += bin(b)[2:].zfill(8)

            while len(bit_string) >= 13:
                val = int(bit_string[:13], 2)
                res.append(self._base92_chr(val // 91))
                res.append(self._base92_chr(val % 91))
                bit_string = bit_string[13:]

        if bit_string:
            if len(bit_string) < 7:
                bit_string = bit_string.ljust(6, "0")
                res.append(self._base92_chr(int(bit_string, 2)))
            else:
                bit_string = bit_string.ljust(13, "0")
                val = int(bit_string, 2)
                res.append(self._base92_chr(val // 91))
                res.append(self._base92_chr(val % 91))

        self.out_port.send("".join(res).encode())
