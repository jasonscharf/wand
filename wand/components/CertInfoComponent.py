from cryptography import x509
from cryptography.hazmat.backends import default_backend
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort

class CertInfoComponent(FlowComponent):
    """
    Parses an X.509 certificate and sends its information.
    """
    op_id = "cert_info"
    display_name = "Certificate Info"
    description = "Parses an X.509 certificate (PEM or DER) and extracts its metadata like subject, issuer, and expiration."
    args = []

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)
        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: bytes):
        try:
            if b"-----BEGIN CERTIFICATE-----" in data:
                cert = x509.load_pem_x509_certificate(data, default_backend())
            else:
                cert = x509.load_der_x509_certificate(data, default_backend())
            
            info = {
                "subject": cert.subject.rfc4514_string(),
                "issuer": cert.issuer.rfc4514_string(),
                "not_before": cert.not_valid_before_utc.isoformat(),
                "not_after": cert.not_valid_after_utc.isoformat(),
                "serial_number": cert.serial_number,
                "version": cert.version.name
            }
            self.out_port.send(str(info))
        except Exception as e:
            self.context.logger.error(f"Certificate parsing failed: {e}")
            self.out_port.send(f"Error: {e}")
