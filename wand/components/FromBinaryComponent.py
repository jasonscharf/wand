from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromBinaryComponent(FlowComponent):
    """
    Converts a binary string back to bytes.
    Supports space, comma, or no separator.
    """
    op_id = "from_binary"
    display_name = "From Binary"
    description = "Converts a binary string back into raw data."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: str):
        if not isinstance(data, str):
            data = str(data)
        
        # Remove separators
        cleaned = data.replace(" ", "").replace(",", "").replace("\n", "").replace("\r", "")
        
        # Chunk into 8-bits
        bytes_list = []
        for i in range(0, len(cleaned), 8):
            chunk = cleaned[i:i+8]
            if chunk:
                bytes_list.append(int(chunk, 2))
        
        self.out_port.send(bytes(bytes_list))
