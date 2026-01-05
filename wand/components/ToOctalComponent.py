from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToOctalComponent(FlowComponent):
    """
    Converts bytes to an octal string (space separated octal values).
    """
    op_id = "to_octal"
    display_name = "To Octal"
    description = "Converts the input data into an octal string."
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
        octal_str = " ".join(format(b, 'o') for b in data)
        self.out_port.send(octal_str)
