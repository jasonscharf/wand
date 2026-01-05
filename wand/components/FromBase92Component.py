from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromBase92Component(FlowComponent):
    """
    Decodes Base92 (Base91) strings back to arbitrary byte data.
    """
    op_id = "from_base92"
    display_name = "From Base92"
    description = "Decodes Base92 strings back to arbitrary byte data."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.in_port.on_receive(self.handle_data)

    def _base92_ord(self, char: str) -> int:
        if char == "!":
            return 0
        elif "#" <= char <= "_":
            return ord(char) - ord("#") + 1
        elif "a" <= char <= "}":
            return ord(char) - ord("a") + 62
        raise ValueError(f"'{char}' is not a base92 character")

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        res = []
        bit_string = ""

        try:
            i = 0
            while i < len(data):
                if i + 1 < len(data):
                    x = self._base92_ord(data[i]) * 91 + self._base92_ord(data[i+1])
                    bit_string += bin(x)[2:].zfill(13)
                    i += 2
                else:
                    x = self._base92_ord(data[i])
                    bit_string += bin(x)[2:].zfill(6)
                    i += 1
                
                while len(bit_string) >= 8:
                    res.append(int(bit_string[:8], 2))
                    bit_string = bit_string[8:]
            
            self.out_port.send(bytes(res))
        except Exception as e:
            self.context.logger.error(f"From Base92 error: {e}")
            self.out_port.send(b"Error decoding Base92.")
