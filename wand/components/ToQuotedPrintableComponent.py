import quopri
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToQuotedPrintableComponent(FlowComponent):
    """
    Converts data to Quoted-Printable encoding.
    """
    op_id = "to_quoted_printable"
    display_name = "To Quoted Printable"
    description = "Converts data into Quoted-Printable encoding."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, str):
            data = data.encode('utf-8')

        res = quopri.encodestring(data)
        self.out_port.send(res)
