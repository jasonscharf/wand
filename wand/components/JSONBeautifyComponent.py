import json
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class JSONBeautifyComponent(FlowComponent):
    """
    Format JSON string with indentation.
    """
    op_id = "json_beautify"
    display_name = "JSON Beautify"
    description = "Formats a JSON string with indentation to make it more readable."
    args = [
        {"name": "Indent", "type": "number", "default": 4}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, bytes): data = data.decode()
        indent = self.config.get("indent", 4)

        try:
            obj = json.loads(data)
            self.out_port.send(json.dumps(obj, indent=indent))
        except Exception as e:
            self.context.logger.error(f"JSON beautification failed: {e}")
            self.out_port.send(data)
