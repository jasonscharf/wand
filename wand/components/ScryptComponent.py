from typing import Any
from Crypto.Protocol.KDF import scrypt
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ScryptComponent(FlowComponent):
    """
    Scrypt key derivation.
    """
    op_id = "scrypt"
    display_name = "Scrypt"
    description = "Scrypt is a password-based key derivation function created by Colin Percival."
    args = [
        {"name": "Salt", "type": "string", "default": "salt1234"},
        {"name": "N", "type": "number", "default": 16384},
        {"name": "R", "type": "number", "default": 8},
        {"name": "P", "type": "number", "default": 1},
        {"name": "Key Length", "type": "number", "default": 32}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if isinstance(data, str): data = data.encode()
        
        salt = self.config.get("salt", "salt1234").encode()
        n = int(self.config.get("n", 16384))
        r = int(self.config.get("r", 8))
        p = int(self.config.get("p", 1))
        key_len = int(self.config.get("key_length", 32))
        
        try:
            res = scrypt(data, salt, key_len, N=n, r=r, p=p)
            self.out_port.send(res.hex())
        except Exception as e:
            self.context.logger.error(f"Scrypt failed: {e}")
            self.out_port.send(b"")
