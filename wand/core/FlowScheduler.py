from typing import Any, List, Dict
import trio
from wand.core.FlowContext import FlowContext


class FlowScheduler:
    """
    FlowScheduler handles both push-based "dataflow" and topo-sorted pull-based execution.
    For now, focusing on the infrastructure to manage execution.
    """
    def __init__(self, context: FlowContext):
        self.context = context
        self.components: List[Any] = []
        self.transports: List[Any] = []

    def add_component(self, component: Any):
        self.components.append(component)

    def add_transport(self, transport: Any):
        self.transports.append(transport)

    async def run(self):
        """
        Run the flow application.
        """
        # Simple push-based execution: run all components
        async with trio.open_nursery() as nursery:
            for component in self.components:
                nursery.start_soon(component.run)
