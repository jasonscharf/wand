import trio
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class TCPServerComponent(FlowComponent):
    """
    Simple TCP server that sends received data to its out port.
    """
    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.out_port = self.add_port(FlowPort("out", "out"))
        self.port = self.config.get("port", 8080)

    async def run(self):
        async def handler(stream):
            async for data in stream:
                self.out_port.send(data)

        async with trio.open_nursery() as nursery:
            await trio.serve_tcp(handler, self.port)
