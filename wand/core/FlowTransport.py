from abc import ABC, abstractmethod
from typing import Any, List, Optional
from wand.core.FlowPort import FlowPort


class FlowTransport(ABC):
    """
    FlowTransports deliver from port A to port B.
    """
    def __init__(self):
        self.source: Optional[FlowPort] = None
        self.target: Optional[FlowPort] = None

    def connect(self, source: FlowPort, target: FlowPort):
        self.source = source
        self.target = target

    @abstractmethod
    def send(self, data: Any):
        pass
