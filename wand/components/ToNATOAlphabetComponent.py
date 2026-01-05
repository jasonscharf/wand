from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToNATOAlphabetComponent(FlowComponent):
    """
    Converts characters to their representation in the NATO phonetic alphabet.
    """
    op_id = "to_nato_alphabet"
    display_name = "To NATO Alphabet"
    description = "Converts characters to their representation in the NATO phonetic alphabet."
    args = []

    NATO_TABLE = {
        "A": "Alfa", "B": "Bravo", "C": "Charlie", "D": "Delta", "E": "Echo",
        "F": "Foxtrot", "G": "Golf", "H": "Hotel", "I": "India", "J": "Juliett",
        "K": "Kilo", "L": "Lima", "M": "Mike", "N": "November", "O": "Oscar",
        "P": "Papa", "Q": "Quebec", "R": "Romeo", "S": "Sierra", "T": "Tango",
        "U": "Uniform", "V": "Victor", "W": "Whiskey", "X": "X-ray", "Y": "Yankee",
        "Z": "Zulu", "0": "Zero", "1": "One", "2": "Two", "3": "Three",
        "4": "Four", "5": "Five", "6": "Six", "7": "Seven", "8": "Eight",
        "9": "Nine", ",": "Comma", "/": "Fraction bar", ".": "Full stop"
    }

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
        for char in data:
            upper_char = char.upper()
            if upper_char in self.NATO_TABLE:
                res.append(self.NATO_TABLE[upper_char])
            else:
                res.append(char)

        self.out_port.send(" ".join(res).encode())
