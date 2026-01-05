from typing import Any
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort


class ToMorseCodeComponent(FlowComponent):
    """
    Translates alphanumeric characters into International Morse Code.
    """
    op_id = "to_morse_code"
    display_name = "To Morse Code"
    description = "Translates alphanumeric characters into International Morse Code. Ignores non-Morse characters."
    args = [
        {
            "name": "Format options",
            "type": "option",
            "value": ["-/.", "_/.", "Dash/Dot", "DASH/DOT", "dash/dot"],
            "default": "-/."
        },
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

        self.format_opt = self.config.get("format_options", "-/.")
        self.letter_delim_opt = self.config.get("letter_delimiter", "Space")
        self.word_delim_opt = self.config.get("word_delimiter", "Space")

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

        dash_sym, dot_sym = self.format_opt.split("/")
        if self.format_opt == "Dash/Dot":
            dash_sym, dot_sym = "Dash", "Dot"
        elif self.format_opt == "DASH/DOT":
            dash_sym, dot_sym = "DASH", "DOT"
        elif self.format_opt == "dash/dot":
            dash_sym, dot_sym = "dash", "dot"

        letter_delim = self._get_delim(self.letter_delim_opt)
        word_delim = self._get_delim(self.word_delim_opt)

        lines = data.splitlines()
        translated_lines = []

        for line in lines:
            words = line.split()
            translated_words = []
            for word in words:
                letters = []
                for char in word.upper():
                    if char in self.MORSE_TABLE:
                        signal = self.MORSE_TABLE[char]
                        signal = signal.replace("-", dash_sym).replace(".", dot_sym)
                        letters.append(signal)
                translated_words.append(letter_delim.join(letters))
            translated_lines.append(word_delim.join(translated_words))

        res = "\n".join(translated_lines)
        self.out_port.send(res.encode())
