from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FileReadComponent(FlowComponent):
    """
    Reads a file and sends its content to the out port.
    """
    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.out_port = self.add_port(FlowPort("out", "out"))
        self.file_path = self.config.get("path")

    async def run(self):
        if not self.file_path:
            raise ValueError(f"No path specified for {self.component_id}")

        with open(self.file_path, "rb") as f:
            data = f.read()
            self.out_port.send(data)
