from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromBase62Component(FlowComponent):
    """
    Decodes Base62 strings back to arbitrary byte data.
    """
    op_id = "from_base62"
    display_name = "From Base62"
    description = "Decodes Base62 strings back to arbitrary byte data using the specified alphabet."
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
        return a

    def _decode(self, s: str, alphabet: str) -> int:
        base = len(alphabet)
        num = 0
        for char in s:
            num = num * base + alphabet.index(char)
        return num

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        try:
            num = self._decode(data.strip(), self.alphabet)
            # Calculate byte length needed
            if num == 0:
                self.out_port.send(b"\x00")
                return
            byte_length = (num.bit_length() + 7) // 8
            res = num.to_bytes(byte_length, 'big')
            self.out_port.send(res)
        except Exception as e:
            self.context.logger.error(f"From Base62 error: {e}")
            self.out_port.send(b"Error decoding Base62.")
