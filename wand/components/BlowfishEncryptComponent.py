from Crypto.Cipher import Blowfish
from Crypto.Util.Padding import pad
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class BlowfishEncryptComponent(FlowComponent):
    """
    Encrypts data using Blowfish (CBC mode).
    Expects 'key' (4-56 bytes) and 8-byte 'iv' in config.
    """
    op_id = "blowfish_encrypt"
    display_name = "Blowfish Encrypt"
    description = "Blowfish is a symmetric-key block cipher, designed in 1993 by Bruce Schneier and included in many cipher suites and encryption products."
    args = [
        {"name": "Key", "type": "string", "default": "0" * 16},
        {"name": "IV", "type": "string", "default": "0" * 8}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)
        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)
        
        self.key = self.config.get("key", b"0" * 16)
        if isinstance(self.key, str): self.key = self.key.encode()
        self.iv = self.config.get("iv", b"0" * 8)
        if isinstance(self.iv, str): self.iv = self.iv.encode()

    def handle_data(self, data: bytes):
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'):
                data = data.encode()
            else:
                data = str(data).encode()
                
        cipher = Blowfish.new(self.key, Blowfish.MODE_CBC, self.iv)
        padded_data = pad(data, Blowfish.block_size)
        ciphertext = cipher.encrypt(padded_data)
        self.out_port.send(ciphertext)
