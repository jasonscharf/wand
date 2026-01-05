from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ReverseComponent(FlowComponent):
    """
    Reverses the input string or bytes.
    """
    op_id = "reverse"
    display_name = "Reverse"
    description = "Reverses the input string or byte sequence."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, (str, bytes)):
            self.out_port.send(data[::-1])
        else:
            self.out_port.send(data)
