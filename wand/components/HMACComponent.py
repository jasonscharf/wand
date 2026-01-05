from Crypto.Hash import HMAC, SHA256, MD5, SHA1
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort

class HMACComponent(FlowComponent):
    """
    Calculates HMAC.
    Config 'key' (required bytes or string).
    Config 'hash' can be 'SHA256', 'MD5', 'SHA1'. Default SHA256.
    """
    op_id = "hmac"
    display_name = "HMAC"
    description = "HMAC (Keyed-Hash Message Authentication Code) is a specific type of message authentication code (MAC) involving a cryptographic hash function and a secret cryptographic key."
    args = [
        {"name": "Key", "type": "string", "default": ""},
        {"name": "Hash", "type": "option", "value": ["SHA256", "MD5", "SHA1"], "default": "SHA256"}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

        key_raw = self.config.get("key", b"")
        if isinstance(key_raw, str):
            self.key = key_raw.encode()
        else:
            self.key = key_raw

        hash_name = self.config.get("hash", "SHA256").upper()
        if hash_name == "MD5":
            self.hash_mod = MD5
        elif hash_name == "SHA1":
            self.hash_mod = SHA1
        else:
            self.hash_mod = SHA256

    def handle_data(self, data: bytes):
        if not isinstance(data, bytes):
            if hasattr(data, 'encode'):
                data = data.encode()
            else:
                data = str(data).encode()
        
        h = HMAC.new(self.key, msg=data, digestmod=self.hash_mod)
        self.out_port.send(h.hexdigest())
