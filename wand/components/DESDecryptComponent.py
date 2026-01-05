from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class DESDecryptComponent(FlowComponent):
    """
    Decrypts data using DES (CBC mode).
    Expects 8-byte 'key' and 8-byte 'iv' in config.
    """
    op_id = "des_decrypt"
    display_name = "DES Decrypt"
    description = "Decrypts data using the DES symmetric-key algorithm."
    args = [
        {"name": "Key", "type": "string", "default": "0" * 8},
        {"name": "IV", "type": "string", "default": "0" * 8}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)
        
        self.key = self.config.get("key", b"0" * 8)
        self.iv = self.config.get("iv", b"0" * 8)

    def handle_data(self, data: bytes):
        cipher = DES.new(self.key, DES.MODE_CBC, self.iv)
        pt = cipher.decrypt(data)
        self.out_port.send(unpad(pt, DES.block_size))
