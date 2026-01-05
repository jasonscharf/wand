import codecs
import idna
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromPunycodeComponent(FlowComponent):
    """
    Translates Morse Code into alphanumeric characters.
    Wait, no, Punycode is for Unicode.
    """
    op_id = "from_punycode"
    display_name = "From Punycode"
    description = "Punycode is a way to represent Unicode with the limited character subset of ASCII supported by the Domain Name System."
    args = [
        {
            "name": "Internationalised domain name",
            "type": "boolean",
            "default": False
        }
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.idn = self.config.get("internationalised_domain_name", False)

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        try:
            if self.idn:
                # idna.decode handles the punycode decoding for domain names
                res = idna.decode(data)
            else:
                # Use codecs for pure punycode decoding
                res = codecs.decode(data.encode('ascii'), 'punycode')
            self.out_port.send(res.encode())
        except Exception as e:
            self.context.logger.error(f"From Punycode error: {e}")
            self.out_port.send(b"Error decoding Punycode.")
