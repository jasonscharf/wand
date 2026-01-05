import json
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class JSONMinifyComponent(FlowComponent):
    """
    Remove whitespace from JSON string.
    """
    op_id = "json_minify"
    display_name = "JSON Minify"
    description = "Removes all unnecessary whitespace from a JSON string."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, bytes): data = data.decode()
        try:
            obj = json.loads(data)
            self.out_port.send(json.dumps(obj, separators=(',', ':')))
        except Exception as e:
            self.context.logger.error(f"JSON minification failed: {e}")
            self.out_port.send(data)
