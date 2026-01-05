from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class A1Z26CipherDecodeComponent(FlowComponent):
    """
    Converts alphabetical positions (1=A, 2=B, ...) back to letters.
    """
    op_id = "a1z26_decode"
    display_name = "A1Z26 Cipher Decode"
    description = "Converts numbers representing alphabet positions back to letters."
    args = [
        {"name": "Separator", "type": "string", "default": "-"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)
        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, bytes): data = data.decode('utf-8', errors='ignore')
        sep = self.config.get("separator", "-")
        
        parts = data.split(sep)
        res = []
        for p in parts:
            try:
                val = int(p.strip())
                if 1 <= val <= 26:
                    res.append(chr(val + ord('A') - 1))
                else:
                    res.append(p)
            except ValueError:
                res.append(p)
        
        self.out_port.send("".join(res))
