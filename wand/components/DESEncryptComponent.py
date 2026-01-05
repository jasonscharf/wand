from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class DESEncryptComponent(FlowComponent):
    """
    Encrypts data using DES (CBC mode).
    Expects 8-byte 'key' and 8-byte 'iv' in config.
    """
    op_id = "des_encrypt"
    display_name = "DES Encrypt"
    description = "DES (Data Encryption Standard) is a symmetric-key algorithm for the encryption of digital data. Although its 56-bit key length is now considered too small, it was extremely influential in the advancement of modern cryptography."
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
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'):
                data = data.encode()
            else:
                data = str(data).encode()
                
        cipher = DES.new(self.key, DES.MODE_CBC, self.iv)
        padded_data = pad(data, DES.block_size)
        ciphertext = cipher.encrypt(padded_data)
        self.out_port.send(ciphertext)
