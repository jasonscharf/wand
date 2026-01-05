import quopri
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromQuotedPrintableComponent(FlowComponent):
    """
    Decodes Quoted-Printable encoded data.
    """
    op_id = "from_quoted_printable"
    display_name = "From Quoted Printable"
    description = "Decodes data from Quoted-Printable encoding."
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

        try:
            res = quopri.decodestring(data)
            self.out_port.send(res)
        except Exception as e:
            self.context.logger.error(f"From Quoted Printable error: {e}")
            self.out_port.send(b"Error decoding Quoted-Printable.")
