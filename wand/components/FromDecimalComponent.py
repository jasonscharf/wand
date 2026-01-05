from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromDecimalComponent(FlowComponent):
    """
    Converts a decimal string back to bytes.
    Supports space or comma separator.
    """
    op_id = "from_decimal"
    display_name = "From Decimal"
    description = "Converts a decimal string back into raw data."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: str):
        if not isinstance(data, str):
            data = str(data)
        
        # Split by separator
        import re
        parts = re.split(r'[\s,]+', data.strip())
        
        bytes_list = []
        for p in parts:
            if p:
                bytes_list.append(int(p))
        
        self.out_port.send(bytes(bytes_list))
