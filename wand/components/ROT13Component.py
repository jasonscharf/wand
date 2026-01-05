from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ROT13Component(FlowComponent):
    """
    Applies ROT13 Caesar cipher to a string.
    """
    op_id = "rot13"
    display_name = "ROT13"
    description = "ROT13 is a simple substitution cipher that replaces a letter with the 13th letter after it in the alphabet."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, bytes): data = data.decode('utf-8', errors='ignore')
        
        def rot13_char(c):
            if 'A' <= c <= 'Z':
                return chr((ord(c) - ord('A') + 13) % 26 + ord('A'))
            if 'a' <= c <= 'z':
                return chr((ord(c) - ord('a') + 13) % 26 + ord('a'))
            return c
            
        res = "".join(rot13_char(c) for c in data)
        self.out_port.send(res)
