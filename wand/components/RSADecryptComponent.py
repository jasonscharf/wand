from typing import Any
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.backends import default_backend
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class RSADecryptComponent(FlowComponent):
    """
    Decrypts data using RSA.
    Expects 'private_key' (PEM string) in config.
    """
    op_id = "rsa_decrypt"
    display_name = "RSA Decrypt"
    description = "Decrypts data using the RSA public-key cryptosystem."
    args = [
        {"name": "Private Key", "type": "string", "default": ""}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        pem_data = self.config.get("private_key")
        if pem_data:
            self.private_key = serialization.load_pem_private_key(pem_data.encode(), password=None, backend=default_backend())
        else:
            self.private_key = None

        self.in_port.on_receive(self.decrypt)

    def decrypt(self, data: bytes):
        if not self.private_key:
            raise ValueError("RSA private key not provided")
            
        plaintext = self.private_key.decrypt(
            data,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        self.out_port.send(plaintext)
