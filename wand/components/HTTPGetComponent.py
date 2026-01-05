import requests
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort

class HTTPGetComponent(FlowComponent):
    """
    Performs an HTTP GET request and sends the response body.
    """
    op_id = "http_get"
    display_name = "HTTP Get"
    description = "Retrieves the content from a URL using an HTTP GET request. Supports Tor proxying."
    args = [
        {"name": "URL", "type": "string", "default": ""},
        {"name": "Use Tor", "type": "boolean", "default": True}
    ]

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.out_port = self.add_port(FlowPort("out", "out"))
        self.url = self.config.get("url")

    async def run(self):
        if not self.url:
            raise ValueError("URL not provided for HTTPGetComponent")

        use_tor = self.config.get("use_tor", True)
        from wand.core.proxy import get_requests_proxies
        proxies = get_requests_proxies() if use_tor else None

        response = requests.get(self.url, proxies=proxies)
        self.out_port.send(response.content)
