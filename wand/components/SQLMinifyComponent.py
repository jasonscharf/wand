import re
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class SQLMinifyComponent(FlowComponent):
    """
    Remove whitespace from SQL string.
    """
    op_id = "sql_minify"
    display_name = "SQL Minify"
    description = "Removes all unnecessary whitespace from an SQL string."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, bytes): data = data.decode()
        # Remove extra whitespace and newlines
        res = re.sub(r'\s+', ' ', data).strip()
        self.out_port.send(res)
