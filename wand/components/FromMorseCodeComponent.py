import re
from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class FromMorseCodeComponent(FlowComponent):
    """
    Translates Morse Code into alphanumeric characters.
    """
    op_id = "from_morse_code"
    display_name = "From Morse Code"
    description = "Translates Morse Code into (upper case) alphanumeric characters."
    args = [
        {
            "name": "Letter delimiter",
            "type": "option",
            "value": ["Space", "Line feed", "CRLF", "Comma", "Semi-colon", "None"],
            "default": "Space"
        },
        {
            "name": "Word delimiter",
            "type": "option",
            "value": ["Space", "Line feed", "CRLF", "Comma", "Semi-colon", "None"],
            "default": "Space"
        }
    ]

    MORSE_TABLE = {
        "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
        "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
        "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
        "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
        "Y": "-.--", "Z": "--..",
        "1": ".----", "2": "..---", "3": "...--", "4": "....-", "5": ".....",
        "6": "-....", "7": "--...", "8": "---..", "9": "----.", "0": "-----",
        ".": ".-.-.-", ",": "--..--", ":": "---...", ";": "-.-.-.", "!": "-.-.--",
        "?": "..--..", "'": ".----.", "\"": ".-..-.", "/": "-..-.", "-": "-....-",
        "+": ".-.-.", "(": "-.--.", ")": "-.--.-", "@": ".--.-.", "=": "-...-",
        "&": ".-...", "_": "..--.-", "$": "...-..-", " ": "......."
    }

    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))

        self.letter_delim_opt = self.config.get("letter_delimiter", "Space")
        self.word_delim_opt = self.config.get("word_delimiter", "Space")

        self.reversed_table = {v: k for k, v in self.MORSE_TABLE.items()}

        self.in_port.on_receive(self.handle_data)

    def _get_delim(self, opt: str) -> str:
        mapping = {
            "Space": " ",
            "Line feed": "\n",
            "CRLF": "\r\n",
            "Comma": ",",
            "Semi-colon": ";",
            "None": ""
        }
        return mapping.get(opt, " ")

    def handle_data(self, data: Any):
        if not data:
            self.out_port.send(b"")
            return

        if isinstance(data, bytes):
            data = data.decode('utf-8', errors='ignore')

        # Normalize signals
        data = re.sub(r"-|‐|−|_|–|—|dash", "-", data, flags=re.IGNORECASE)
        data = re.sub(r"\.|·|dot", ".", data, flags=re.IGNORECASE)

        letter_delim = self._get_delim(self.letter_delim_opt)
        word_delim = self._get_delim(self.word_delim_opt)

        res_lines = []
        for line in data.splitlines():
            words = line.split(word_delim) if word_delim else [line]
            translated_words = []
            for word in words:
                signals = word.split(letter_delim) if letter_delim else list(word)
                letters = []
                for signal in signals:
                    if signal in self.reversed_table:
                        letters.append(self.reversed_table[signal])
                translated_words.append("".join(letters))
            res_lines.append(" ".join(translated_words))

        res = "\n".join(res_lines)
        self.out_port.send(res.encode())
