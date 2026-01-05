from typing import Optional
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowContext import FlowContext


class FlowApp(FlowComponent):
    """
    FlowApps themselves are FlowComponents.
    Flow applications can be constructed via code or loaded from YAML.
    """
    def __init__(self, app_id: str, context: Optional[FlowContext] = None):
        if context is None:
            context = FlowContext()

        super().__init__(app_id, context)

        from wand.core.FlowScheduler import FlowScheduler
        self.scheduler = FlowScheduler(context)
        context.set_scheduler(self.scheduler)

    def connect(self, source_port: "FlowPort", target_port: "FlowPort"):
        from wand.core.InMemoryTransport import InMemoryTransport
        transport = InMemoryTransport()
        transport.connect(source_port, target_port)
        self.scheduler.add_transport(transport)
        return transport

    async def run(self):
        await self.scheduler.run()

    def add_child(self, child: 'FlowComponent'):
        child.parent = self
        self.children.append(child)
        if hasattr(self, 'scheduler'):
            self.scheduler.add_component(child)
        return child
