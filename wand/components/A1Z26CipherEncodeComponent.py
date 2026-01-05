from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class A1Z26CipherEncodeComponent(FlowComponent):
    """
    Converts letters to their alphabetical positions (A=1, B=2, ...).
    """
    op_id = "a1z26_encode"
    display_name = "A1Z26 Cipher Encode"
    description = "Converts letters to their positions in the alphabet (A=1, Z=26)."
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
        
        res = []
        for char in data.upper():
            if 'A' <= char <= 'Z':
                res.append(str(ord(char) - ord('A') + 1))
            else:
                res.append(char)
        
        self.out_port.send(sep.join(res))
