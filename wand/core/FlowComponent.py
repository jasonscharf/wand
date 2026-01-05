from typing import Any, Dict, List, Optional
from wand.core.FlowContext import FlowContext
from wand.core.FlowPort import FlowPort


class FlowComponent:
    """
    Base class for FBP components.
    Every FlowComponent has access to a per-app context, and per-component config.
    """
    op_id: str = ""
    display_name: str = ""
    description: str = ""
    args: List[Dict[str, Any]] = []

    def __init__(self, component_id: str, context: FlowContext):
        self.component_id = component_id
        self.context = context
        self.config = context.get_component_config(component_id)
        self.ports: Dict[str, FlowPort] = {}
        self.parent: Optional['FlowComponent'] = None
        self.children: List['FlowComponent'] = []

    def add_port(self, port: FlowPort):
        port.component = self
        self.ports[port.name] = port
        return port

    def add_child(self, child: 'FlowComponent'):
        child.parent = self
        self.children.append(child)
        if hasattr(self, 'scheduler'):
            self.scheduler.add_component(child)
        return child

    async def run(self):
        """
        Component logic goes here.
        """
        pass
