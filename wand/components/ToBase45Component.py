from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToBase45Component(FlowComponent):
    """
    Base45 encoding, optimized for QR codes.
    """
    op_id = "to_base45"
    display_name = "To Base45"
    description = "Base45 is a notation for encoding arbitrary byte data using a restricted set of symbols (0-9A-Z $%*+-./:). Optimized for usage with QR codes."
    args = [
        {
            "name": "Alphabet",
            "type": "string",
            "default": "0-9A-Z $%*+-./:"
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.alphabet_str = self.config.get("alphabet", "0-9A-Z $%*+-./:")
        self.alphabet = self._expand_alphabet(self.alphabet_str)

        self.in_port.on_receive(self.handle_data)

    def _expand_alphabet(self, a: str) -> str:
        if a == "0-9A-Z $%*+-./:":
            return "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:"
        return a

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, str):
            data = data.encode('utf-8')

        res = []
        # Process in chunks of 2 bytes
        for i in range(0, len(data), 2):
            chunk = data[i:i+2]
            val = 0
            for b in chunk:
                val = (val << 8) + b
            
            # Base45 encoding: 2 bytes -> 3 chars (little endian order for base expansion)
            chars = []
            tmp_val = val
            for _ in range(3 if len(chunk) == 2 else 2):
                res.append(self.alphabet[tmp_val % 45])
                tmp_val //= 45
                if len(chunk) == 1 and len(res) % 2 == 0 and tmp_val == 0:
                    # One byte input is encoded as two Base45 characters
                    break
        
        # Wait, CyberChef logic:
        # for (const pair of Utils.chunked(input, 2)) {
        #     let b = 0; for (const e of pair) { b *= 256; b += e; }
        #     let chars = 0; do { res.push(alphabet[b % 45]); chars++; b = Math.floor(b / 45); } while (b > 0);
        #     if (chars < 2) { res.push("0"); chars++; }
        #     if (pair.length > 1 && chars < 3) { res.push("0"); }
        # }
        
        # Let's re-implement strictly as per CyberChef
        res = []
        for i in range(0, len(data), 2):
            chunk = data[i:i+2]
            b = 0
            for e in chunk:
                b = (b * 256) + e
            
            chars_added = 0
            # Perform base expansion
            # Note: CyberChef does it in a way that always produces at least 2 chars for 1 byte, 3 for 2 bytes
            # even if the value is small.
            val_to_encode = b
            while True:
                res.append(self.alphabet[val_to_encode % 45])
                chars_added += 1
                val_to_encode //= 45
                if val_to_encode == 0:
                    break
            
            if chars_added < 2:
                res.append(self.alphabet[0])
                chars_added += 1
            if len(chunk) > 1 and chars_added < 3:
                res.append(self.alphabet[0])
        
        self.out_port.send("".join(res).encode())
