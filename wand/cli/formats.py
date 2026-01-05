"""Binary format parsing utilities for wand CLI."""
import base64
from bitstring import BitArray

def parse_input(data: str) -> BitArray:
    """
    Parse input from multiple formats into BitArray.
    
    Supports:
    - Hex: 0x0102, 0xABCD
    - Binary: 0b10101010, 0b11110000
    - Decimal: 255, 1024
    - Base64: SGVsbG8=
    - UTF-8: raw string
    """
    data = data.strip()
    
    # Try hex
    if data.startswith("0x") or data.startswith("0X"):
        try:
            return BitArray(hex=data[2:])
        except:
            pass
    
    # Try binary
    if data.startswith("0b") or data.startswith("0B"):
        try:
            return BitArray(bin=data[2:])
        except:
            pass
    
    # Try decimal
    if data.isdigit():
        try:
            num = int(data)
            # Determine byte count needed
            if num == 0:
                return BitArray(uint=0, length=8)
            byte_count = (num.bit_length() + 7) // 8
            return BitArray(uint=num, length=byte_count * 8)
        except:
            pass
    
    # Try base64
    try:
        decoded = base64.b64decode(data, validate=True)
        return BitArray(bytes=decoded)
    except:
        pass
    
    # Default to UTF-8
    return BitArray(bytes=data.encode('utf-8'))

def to_hexdump(data: bytes) -> str:
    """Mimic xxd output format."""
    lines = []
    for i in range(0, len(data), 16):
        chunk = data[i:i+16]
        
        # Hex portion: 8 blocks of 2 bytes (4 hex chars)
        hex_display = ""
        for j in range(0, 16, 2):
            if j < len(chunk):
                hex_display += f"{chunk[j]:02x}"
                if j + 1 < len(chunk):
                    hex_display += f"{chunk[j+1]:02x}"
                else:
                    hex_display += "  "
            else:
                hex_display += "    "
            if j < 14:
                hex_display += " "
        
        # ASCII portion
        ascii_display = "".join(chr(b) if 32 <= b <= 126 else "." for b in chunk)
        
        lines.append(f"{i:08x}: {hex_display}  {ascii_display}")
    return "\n".join(lines)

def format_output(bits: BitArray, format_type: str = "hex") -> str:
    """
    Format BitArray to specified output format.
    
    Formats: hex, bin, dec, base64, utf8, hexdump
    """
    if format_type == "hex":
        return "0x" + bits.hex
    elif format_type == "bin":
        return "0b" + bits.bin
    elif format_type == "dec":
        return str(bits.uint)
    elif format_type == "base64":
        return base64.b64encode(bits.bytes).decode('ascii')
    elif format_type == "utf8":
        try:
            return bits.bytes.decode('utf-8')
        except:
            return bits.bytes.decode('utf-8', errors='replace')
    elif format_type in ["hexdump", "hd"]:
        return to_hexdump(bits.bytes)
    else:
        return "0x" + bits.hex
