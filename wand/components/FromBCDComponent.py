from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromBCDComponent(FlowComponent):
    """
    Decodes Binary-Coded Decimal (BCD) encoded data.
    """
    op_id = "from_bcd"
    display_name = "From BCD"
    description = "Decodes Binary-Coded Decimal (BCD) encoded data into a decimal string."
    args = [
        {
            "name": "Scheme",
            "type": "option",
            "value": ["8 4 2 1", "7 4 2 1", "4 2 2 1", "2 4 2 1", "8 4 -2 -1", "Excess-3", "IBM 8 4 2 1"],
            "default": "8 4 2 1"
        },
        {
            "name": "Packed",
            "type": "boolean",
            "default": True
        }
    ]

    DECODING_LOOKUP = {
        "8 4 2 1":     {0: "0", 1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6", 7: "7", 8: "8", 9: "9"},
        "7 4 2 1":     {0: "0", 1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6", 8: "7", 9: "8", 10: "9"},
        "4 2 2 1":     {0: "0", 1: "1", 4: "2", 5: "3", 8: "4", 9: "5", 12: "6", 13: "7", 14: "8", 15: "9"},
        "2 4 2 1":     {0: "0", 1: "1", 2: "2", 3: "3", 4: "4", 11: "5", 12: "6", 13: "7", 14: "8", 15: "9"},
        "8 4 -2 -1":   {0: "0", 7: "1", 6: "2", 5: "3", 4: "4", 11: "5", 10: "6", 9: "7", 8: "8", 15: "9"},
        "Excess-3":    {3: "0", 4: "1", 5: "2", 6: "3", 7: "4", 8: "5", 9: "6", 10: "7", 11: "8", 12: "9"},
        "IBM 8 4 2 1": {10: "0", 1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6", 7: "7", 8: "8", 9: "9"},
    }

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.scheme = self.config.get("scheme", "8 4 2 1")
        self.packed = self.config.get("packed", True)

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, str):
            # If input is a string of 1s and 0s, parse it based on packed/unpacked
            data = data.replace(" ", "")
            try:
                # Convert bit string to bytes
                byte_list = []
                for i in range(0, len(data), 8):
                    byte_list.append(int(data[i:i+8], 2))
                data_bytes = bytes(byte_list)
            except:
                data_bytes = data.encode('utf-8')
        else:
            data_bytes = data

        lookup = self.DECODING_LOOKUP.get(self.scheme, self.DECODING_LOOKUP["8 4 2 1"])
        
        digits = []
        is_negative = False

        nibbles = []
        if self.packed:
            for b in data_bytes:
                nibbles.append((b >> 4) & 0x0F)
                nibbles.append(b & 0x0F)
        else:
            nibbles = [b & 0x0F for b in data_bytes]

        for n in nibbles:
            if n in lookup:
                digits.append(lookup[n])
            elif n == 12: # +
                pass
            elif n == 13: # -
                is_negative = True
            # Ignore other nibbles (like padding zeros)

        res = "".join(digits)
        if is_negative:
            res = "-" + res
        
        self.out_port.send(res.encode())
