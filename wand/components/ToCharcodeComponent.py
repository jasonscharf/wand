from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToCharcodeComponent(FlowComponent):
    """
    Converts bytes to their character code equivalents (base 10).
    Same as ToDecimal but often used as 'Charcode' in CyberChef.
    """
    op_id = "to_charcode"
    display_name = "To Charcode"
    description = "Converts the input data into its character code equivalents."
    args = [
        {"name": "Delimiter", "type": "option", "value": ["Comma", "Space", "None"], "default": "Comma"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'):
                data = data.encode()
            else:
                data = str(data).encode()
        
        # CyberChef Charcode can have different delimiters, default is comma
        delimiter = self.config.get("delimiter", ",")
        charcodes = delimiter.join(str(b) for b in data)
        self.out_port.send(charcodes)
