from abc import ABC, abstractmethod
from typing import Dict, Any, Optional

class Chain(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def derive_address(self, private_key_bytes: bytes) -> str:
        """Derive public address from private key."""
        pass

    @abstractmethod
    def get_balance(self, address: str, use_tor: bool = True) -> int:
        """Get balance for an address."""
        pass

    @abstractmethod
    def create_transaction(self, key_in: bytes, key_out: bytes, amount: int) -> Dict[str, Any]:
        """Create a transaction structure."""
        pass

    @abstractmethod
    def sign_transaction(self, private_key: bytes, tx_data: Dict[str, Any]) -> str:
        """Sign a transaction."""
        pass

    @abstractmethod
    def broadcast_transaction(self, signed_tx: str, use_tor: bool = True) -> str:
        """Broadcast a signed transaction."""
        pass

    def get_balances(self, addresses: list[str], use_tor: bool = True) -> Dict[str, int]:
        """
        Get balances for multiple addresses.
        Default implementation uses a loop with throttling.
        """
        import time
        results = {}
        for addr in addresses:
            results[addr] = self.get_balance(addr, use_tor=use_tor)
            # Default throttle: 0.5s between calls to avoid aggressive rate limiting
            time.sleep(0.5)
        return results
