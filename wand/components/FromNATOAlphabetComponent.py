from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromNATOAlphabetComponent(FlowComponent):
    """
    Converts a NATO phonetic alphabet string back to regular characters.
    """
    op_id = "from_nato_alphabet"
    display_name = "From NATO Alphabet"
    description = "Converts a NATO phonetic alphabet string back to regular characters."
    args = []

    NATO_TABLE = {
        "Alfa": "A", "Bravo": "B", "Charlie": "C", "Delta": "D", "Echo": "E",
        "Foxtrot": "F", "Golf": "G", "Hotel": "H", "India": "I", "Juliett": "J",
        "Kilo": "K", "Lima": "L", "Mike": "M", "November": "N", "Oscar": "O",
        "Papa": "P", "Quebec": "Q", "Romeo": "R", "Sierra": "S", "Tango": "T",
        "Uniform": "U", "Victor": "V", "Whiskey": "W", "X-ray": "X", "Yankee": "Y",
        "Zulu": "Z", "Zero": "0", "One": "1", "Two": "2", "Three": "3",
        "Four": "4", "Five": "5", "Six": "6", "Seven": "7", "Eight": "8",
        "Nine": "9", "Comma": ",", "Fraction bar": "/", "Full stop": "."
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

        # Split by any whitespace
        words = data.split()
        res = []
        for word in words:
            # Check for direct match
            if word in self.NATO_TABLE:
                res.append(self.NATO_TABLE[word])
            else:
                # Some words might have trailing punctuation or be lowercase
                cleaned_word = word.capitalize().strip(".,!?;:")
                if cleaned_word in self.NATO_TABLE:
                    res.append(self.NATO_TABLE[cleaned_word])
                else:
                    res.append(word)

        self.out_port.send("".join(res).encode())
