import socket
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class DNSLookupComponent(FlowComponent):
    """
    Performs a DNS lookup for a given hostname.
    """
    op_id = "dns_lookup"
    display_name = "DNS Lookup"
    description = "Resolves a hostname to an IP address."
    args = [
        {"name": "Hostname", "type": "string", "default": ""}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.in_port.on_receive(self.handle_data)
        
        self.hostname = self.config.get("hostname")

    def handle_data(self, data: Any):
        host = self.hostname or (data.decode() if isinstance(data, bytes) else str(data))
        if not host:
            return
        
        try:
            ip = socket.gethostbyname(host)
            self.out_port.send(ip)
        except Exception as e:
            self.context.logger.error(f"DNS lookup failed for {host}: {e}")
            self.out_port.send(f"Error: {e}")
