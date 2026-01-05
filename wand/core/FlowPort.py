from typing import Generic, TypeVar, Optional, Any, Callable
from pydantic import BaseModel

T = TypeVar("T")

class FlowPort(Generic[T]):
    """
    FlowPorts are first class members of FlowComponents, used to send/receive messages.
    Ports and components are really just an API over FlowContext calls.
    """
    def __init__(self, name: str, direction: str = "in"):
        self.name = name
        self.direction = direction # "in" or "out"
        self.component: Optional[Any] = None
        self._on_receive: Optional[Callable[[T], None]] = None

    def set_component(self, component: Any):
        self.component = component

    def on_receive(self, callback: Callable[[T], None]):
        self._on_receive = callback

    def send(self, data: T):
        if self.direction != "out":
            raise ValueError(f"Cannot send from port {self.name} with direction {self.direction}")
        if self.component and self.component.context:
            self.component.context.send_data(self, data)

    def receive(self, data: T):
        if self.direction != "in":
            raise ValueError(f"Cannot receive on port {self.name} with direction {self.direction}")
        if self._on_receive:
            self._on_receive(data)

    def __repr__(self):
        return f"FlowPort(name={self.name}, direction={self.direction})"
