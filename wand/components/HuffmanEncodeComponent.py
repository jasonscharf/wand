import heapq
from collections import Counter
from typing import Any, Dict, Optional
from wand.core.FlowComponent import FlowComponent
from wand.core.FlowPort import FlowPort
from wand.components.HuffmanNode import HuffmanNode


class HuffmanEncodeComponent(FlowComponent):
    """
    Huffman encoding component.
    Can use a pluggable corpus from config to build the tree.
    """
    def __init__(self, component_id: str, context: Any):
        super().__init__(component_id, context)

        self.in_port = self.add_port(FlowPort("in", "in"))
        self.out_port = self.add_port(FlowPort("out", "out"))
        self.corpus = self.config.get("corpus", "")
        self.codes = {}

        if self.corpus:
            self._build_tree(self.corpus)
        self.in_port.on_receive(self.encode)

    def _build_tree(self, text):
        if not text: return
        freq = Counter(text)
        heap = [HuffmanNode(char, f) for char, f in freq.items()]
        heapq.heapify(heap)

        while len(heap) > 1:
            left = heapq.heappop(heap)
            right = heapq.heappop(heap)
            merged = HuffmanNode(None, left.freq + right.freq)
            merged.left = left
            merged.right = right
            heapq.heappush(heap, merged)

        root = heap[0]
        self._generate_codes(root, "")

    def _generate_codes(self, node, code):
        if node is None: return
        if node.char is not None:
            self.codes[node.char] = code
        self._generate_codes(node.left, code + "0")
        self._generate_codes(node.right, code + "1")

    def encode(self, data: bytes):
        text = data.decode('utf-8', errors='ignore')
        if not self.codes and text:
            self._build_tree(text)

        encoded_str = "".join(self.codes.get(c, "") for c in text)
        # Convert bit string to bytes
        byte_arr = bytearray()
        for i in range(0, len(encoded_str), 8):
            byte_arr.append(int(encoded_str[i:i+8].ljust(8, '0'), 2))
        self.out_port.send(bytes(byte_arr))
