import re
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class SQLBeautifyComponent(FlowComponent):
    """
    Format SQL string with indentation.
    """
    op_id = "sql_beautify"
    display_name = "SQL Beautify"
    description = "A basic SQL beautifier that capitalizes keywords and adds newlines for visibility."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, bytes): data = data.decode()

        keywords = ["SELECT", "FROM", "WHERE", "GROUP BY", "ORDER BY", "INSERT", "UPDATE", "DELETE", "JOIN", "LEFT JOIN", "RIGHT JOIN", "ON", "AND", "OR", "LIMIT"]

        # Upper casing and splitting
        res = data
        for kw in keywords:
            pattern = re.compile(re.escape(kw), re.IGNORECASE)
            res = pattern.sub(f"\n{kw}", res)
            
        self.out_port.send(res.strip())
