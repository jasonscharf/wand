from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FileWriteComponent(FlowComponent):
    """
    Receives data and writes it to a file.
    """
    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.file_path = self.config.get("path")
        self.in_port.on_receive(self.on_data_received)

    def on_data_received(self, data: bytes):
        if not self.file_path:
            raise ValueError(f"No path specified for {self.component_id}")

        with open(self.file_path, "wb") as f:
            f.write(data)
