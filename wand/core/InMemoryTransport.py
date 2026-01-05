from typing import Any
from wand.core.FlowTransport import FlowTransport


class InMemoryTransport(FlowTransport):
    """
    Default "InMemoryTransport" just queues/passes data.
    """
    def send(self, data: Any):
        if self.target:
            self.target.receive(data)
