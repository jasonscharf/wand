import xml.dom.minidom
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class XMLBeautifyComponent(FlowComponent):
    """
    Format XML string with indentation.
    """
    op_id = "xml_beautify"
    display_name = "XML Beautify"
    description = "Formats an XML string with indentation to make it more readable."
    args = [
        {"name": "Indent", "type": "number", "default": 4}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

        self.indent = self.config.get("indent", 4)

    def handle_data(self, data: Any):
        if isinstance(data, bytes): data = data.decode()
        try:
            dom = xml.dom.minidom.parseString(data)
            self.out_port.send(dom.toprettyxml(indent=" " * self.indent))
        except Exception as e:
            self.context.logger.error(f"XML beautification failed: {e}")
            self.out_port.send(data)
