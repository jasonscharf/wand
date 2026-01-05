from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class AESDecryptComponent(FlowComponent):
    """
    Decrypts data using AES (CBC mode).
    Expects 'key' (16, 24, or 32 bytes) and 16-byte 'iv' in config.
    """
    op_id = "aes_decrypt"
    display_name = "AES Decrypt"
    description = "Decrypts data using the AES symmetric-key algorithm."
    args = [
        {"name": "Key", "type": "string", "default": "0" * 32},
        {"name": "IV", "type": "string", "default": "0" * 16}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)
        
        self.key = self.config.get("key", b"0" * 32)

        if isinstance(self.key, str):
             self.key = self.key.encode()

        self.iv = self.config.get("iv", b"0" * 16)

        if isinstance(self.iv, str):
            self.iv = self.iv.encode()

    def handle_data(self, data: bytes):
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'): data = data.encode()
            else: data = str(data).encode()

        cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
        pt = cipher.decrypt(data)
        self.out_port.send(unpad(pt, AES.block_size))
