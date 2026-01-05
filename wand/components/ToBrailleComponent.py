from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToBrailleComponent(FlowComponent):
    """
    Converts text to six-dot braille symbols.
    """
    op_id = "to_braille"
    display_name = "To Braille"
    description = "Converts text to six-dot braille symbols."
    args = []

    ASCII = " A1B'K2L@CIF/MSP\"E3H9O6R^DJG>NTQ,*5<-U8V.%[$+X!&;:4\\0Z7(_?W]#Y)="
    DOT6 =  "⠀⠁⠂⠃⠄⠅⠆⠇⠈⠉⠊⠋⠌⠍⠎⠏⠐⠑⠒⠓⠔⠕⠖⠗⠘⠙⠚⠛⠜⠝⠞⠟⠠⠡⠢⠣⠤⠥⠦⠧⠨⠩⠪⠫⠬⠭⠮⠯⠰⠱⠲⠳⠴⠵⠶⠷⠸⠹⠺⠻⠼⠽⠾⠿"

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.in_port.on_receive(self.handle_data)

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        res = []
        for c in data:
            upper_c = c.upper()
            idx = self.ASCII.find(upper_c)
            if idx >= 0:
                res.append(self.DOT6[idx])
            else:
                res.append(c)

        self.out_port.send("".join(res).encode())
