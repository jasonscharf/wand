from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class XORBruteForceComponent(FlowComponent):
    """
    Enumerate all possible XOR solutions for 1 or 2 byte keys.
    """
    op_id = "xor_brute_force"
    display_name = "XOR Brute Force"
    description = "Enumerate all possible XOR solutions for 1 or 2 byte keys."
    args = [
        {
            "name": "Key length",
            "type": "number",
            "default": 1
        },
        {
            "name": "Crib",
            "type": "string",
            "default": ""
        },
        {
            "name": "Output as hex",
            "type": "boolean",
            "default": False
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.key_length = int(self.config.get("key_length", 1))
        self.crib = self.config.get("crib", "").lower()
        self.output_hex = self.config.get("output_as_hex", False)

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        if not data:
            self.out_port.send(b"")
            return

        output = []
        limit = 256 ** self.key_length
        
        # Limit to 2 for performance in this implementation
        if self.key_length > 2:
            self.context.logger.warning("Key length > 2 not supported, capping at 2.")
            limit = 65536

        for key_int in range(1, limit):
            key_bytes = key_int.to_bytes(self.key_length, 'big')
            
            res = bytearray()
            for i in range(len(data)):
                res.append(data[i] ^ key_bytes[i % len(key_bytes)])
            
            res_str = ""
            try:
                res_str = res.decode('utf-8', errors='ignore')
            except:
                pass

            if self.crib and self.crib not in res_str.lower():
                continue
            
            key_hex = key_bytes.hex()
            if self.output_hex:
                line = f"Key {key_hex}: {res.hex()}"
            else:
                line = f"Key {key_hex}: {res_str}"
            
            output.append(line)

        self.out_port.send("\n".join(output).encode())
