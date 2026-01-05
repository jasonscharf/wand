import binascii
import base64
from typing import Union


def parse_key(key_input: str) -> bytes:
    """
    Parse key from hex, integer string, base64, or raw string.
    """
    # Try hex
    if key_input.startswith("0x"):
        try:
            return bytes.fromhex(key_input[2:])
        except ValueError:
            pass
    
    # Try base64
    try:
        return base64.b64decode(key_input)
    except Exception:
        pass

    # Try integer string
    if key_input.isdigit():
        val = int(key_input)
        # Assuming 32-byte key for most chains
        return val.to_bytes(32, byteorder='big')

    # Default to raw string
    return key_input.encode('utf-8')

def format_key(key_bytes: bytes, fmt: str = "hex") -> str:
    if fmt == "hex":
        return "0x" + key_bytes.hex()
    elif fmt == "base64":
        return base64.b64encode(key_bytes).decode('utf-8')
    elif fmt == "int":
        return str(int.from_bytes(key_bytes, byteorder='big'))
    return key_bytes.decode('utf-8', errors='ignore')
