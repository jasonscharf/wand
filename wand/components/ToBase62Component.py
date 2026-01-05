from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToBase62Component(FlowComponent):
    """
    Base62 is a notation for encoding arbitrary byte data using a restricted set of symbols.
    """
    op_id = "to_base62"
    display_name = "To Base62"
    description = "Base62 is a notation for encoding arbitrary byte data using a restricted set of symbols (0-9A-Za-z). The high number base results in shorter strings than with the decimal or hexadecimal system."
    args = [
        {
            "name": "Alphabet",
            "type": "string",
            "default": "0-9A-Za-z"
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.alphabet_str = self.config.get("alphabet", "0-9A-Za-z")
        self.alphabet = self._expand_alphabet(self.alphabet_str)

        self.in_port.on_receive(self.handle_data)

    def _expand_alphabet(self, a: str) -> str:
        if a == "0-9A-Za-z":
            return "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
        # Basic expansion logic if needed, but usually 0-9A-Za-z is standard
        return a

    def _encode(self, num: int, alphabet: str) -> str:
        if num == 0:
            return alphabet[0]
        arr = []
        base = len(alphabet)
        while num:
            num, rem = divmod(num, base)
            arr.append(alphabet[rem])
        arr.reverse()
        return "".join(arr)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, str):
            data = data.encode('utf-8')

        num = int.from_bytes(data, 'big')
        res = self._encode(num, self.alphabet)
        self.out_port.send(res.encode())
