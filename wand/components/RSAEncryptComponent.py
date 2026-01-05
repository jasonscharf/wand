from typing import Any
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.backends import default_backend
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class RSAEncryptComponent(FlowComponent):
    """
    Encrypts data using RSA.
    Expects 'public_key' (PEM string) in config.
    """
    op_id = "rsa_encrypt"
    display_name = "RSA Encrypt"
    description = "RSA (Rivest–Shamir–Adleman) is a public-key cryptosystem that is widely used for secure data transmission."
    args = [
        {"name": "Public Key", "type": "string", "default": ""}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        
        pem_data = self.config.get("public_key")
        if pem_data:
            self.public_key = serialization.load_pem_public_key(pem_data.encode(), backend=default_backend())
        else:
            self.public_key = None
            
        self.in_port.on_receive(self.encrypt)

    def encrypt(self, data: bytes):
        if not self.public_key:
            raise ValueError("RSA public key not provided")
            
        ciphertext = self.public_key.encrypt(
            data,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        self.out_port.send(ciphertext)
