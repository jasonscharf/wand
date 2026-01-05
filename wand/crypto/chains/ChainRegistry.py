from typing import Dict, List, Type
from wand.crypto.chains.Chain import Chain
from wand.crypto.chains.BTCChain import BTCChain
from wand.crypto.chains.ETHChain import ETHChain

class ChainRegistry:
    def __init__(self):
        self._chains: Dict[str, Chain] = {
            "BTC": BTCChain(),
            "ETH": ETHChain()
        }

    def get_chain(self, name: str) -> Chain:
        chain = self._chains.get(name.upper())
        if not chain:
            raise ValueError(f"Unsupported chain: {name}")
        return chain

    def get_all_chains(self) -> List[Chain]:
        return list(self._chains.values())

registry = ChainRegistry()
