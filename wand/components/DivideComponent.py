from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort
from wand.cli.formats import parse_input


class DivideComponent(FlowComponent):
    """
    Divide the input by the given key.
    """
    op_id = "divide"
    display_name = "Divide"
    description = "Divide the input by the given key"
    args = [
        {
            "name": "Key",
            "type": "binary",
            "default": ""
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        key_str = self.config.get("key", "")
        self.key = parse_input(key_str).bytes if key_str else b""

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        if not self.key:
            self.out_port.send(data)
            return

        res = bytearray()
        for i in range(len(data)):
            k = self.key[i % len(self.key)]
            if k == 0:
                res.append(data[i]) # Avoid division by zero, return original byte? CyberChef behavior check maybe
            else:
                res.append(data[i] // k)
        self.out_port.send(bytes(res))
