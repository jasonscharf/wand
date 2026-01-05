from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class XMLMinifyComponent(FlowComponent):
    """
    Remove whitespace from XML string.
    """
    op_id = "xml_minify"
    display_name = "XML Minify"
    description = "Removes all unnecessary whitespace from an XML string."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, bytes): data = data.decode()
        try:
            lines = [line.strip() for line in data.splitlines() if line.strip()]
            self.out_port.send("".join(lines))
        except Exception as e:
            self.context.logger.error(f"XML minification failed: {e}")
            self.out_port.send(data)
