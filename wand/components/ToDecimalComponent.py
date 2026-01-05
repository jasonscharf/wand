from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToDecimalComponent(FlowComponent):
    """
    Converts bytes to a decimal string (space separated byte values).
    """
    op_id = "to_decimal"
    display_name = "To Decimal"
    description = "Converts the input data into a decimal string."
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
        decimal_str = " ".join(str(b) for b in data)
        self.out_port.send(decimal_str)
