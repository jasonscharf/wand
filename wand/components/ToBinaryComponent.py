from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToBinaryComponent(FlowComponent):
    """
    Converts bytes to a binary string (space separated 8-bit strings).
    """
    op_id = "to_binary"
    display_name = "To Binary"
    description = "Converts the input data into a binary string."
    args = [
        {"name": "Delimiter", "type": "option", "value": ["Space", "Comma", "None"], "default": "Space"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'):
                data = data.encode()
            else:
                data = str(data).encode()
        binary_str = " ".join(format(b, '08b') for b in data)
        self.out_port.send(binary_str)
