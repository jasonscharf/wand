from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class HammingDistanceComponent(FlowComponent):
    """
    Calculates the Hamming distance between two binary strings of equal length.
    """
    op_id = "hamming_distance"
    display_name = "Hamming Distance"
    description = "Calculates the Hamming distance between two binary strings of equal length."
    args = [
        {
            "name": "Delimiter",
            "type": "string",
            "default": "\\n\\n"
        },
        {
            "name": "Unit",
            "type": "option",
            "value": ["Byte", "Bit"]
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.delimiter = self.config.get("delimiter", "\\n\\n").replace("\\n", "\n")
        self.unit = self.config.get("unit", "Byte")

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')
        
        samples = data.split(self.delimiter)
        if len(samples) < 2:
            self.context.logger.error("Hamming distance requires at least two inputs.")
            self.out_port.send(b"0")
            return

        s1, s2 = samples[0].encode(), samples[1].encode()
        if len(s1) != len(s2):
            self.context.logger.error("Hamming distance inputs must be equal length.")
            self.out_port.send(b"0")
            return

        dist = 0
        for i in range(len(s1)):
            if self.unit == "Byte":
                if s1[i] != s2[i]:
                    dist += 1
            else:
                # Bit distance
                xord = s1[i] ^ s2[i]
                while xord:
                    dist += 1
                    xord &= xord - 1
        
        self.out_port.send(str(dist).encode())
