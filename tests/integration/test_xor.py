import subprocess
import pytest

def run_wand_bin(args, input_data=None):
    """Helper to run wand bin commands."""
    cmd = ["poetry", "run", "python3", "main.py", "bin"] + args
    result = subprocess.run(
        cmd,
        input=input_data,
        capture_output=True,
        cwd="/home/moose/p/wand"
    )
    return result

def test_xor_basic():
    """Test XOR with hex input and hex key."""
    # 0xAA (10101010) XOR 0xFF (11111111) = 0x55 (01010101)
    result = run_wand_bin(["xor", "0xAA", "--key", "0xFF"])
    assert result.returncode == 0
    assert "0x55" in result.stdout.decode().lower()

def test_xor_repeating_key():
    """Test XOR with a repeating key."""
    # 0x41414141 XOR 0x4242 (repeating)
    # 0x41 ^ 0x42 = 0x03
    # Result should be 0x03030303
    result = run_wand_bin(["xor", "0x41414141", "--key", "0x4242"])
    assert result.returncode == 0
    assert "0x03030303" in result.stdout.decode().lower()

def test_xor_stdin():
    """Test XOR reading from STDIN."""
    # XOR b"\x01\x02\x03" with b"\x01" -> b"\x00\x03\x02"
    result = run_wand_bin(["xor", "--key", "0x01", "--format", "raw"], input_data=b"\x01\x02\x03")
    assert result.returncode == 0
    assert result.stdout == b"\x00\x03\x02"

def test_xor_output_formats():
    """Test XOR with different output formats."""
    # Test hexdump output
    result = run_wand_bin(["xor", "Hello", "--key", "0xFF", "--format", "hexdump"])
    assert result.returncode == 0
    assert "00000000:" in result.stdout.decode()

def test_xor_identity():
    """Test XOR with zero key is identity."""
    result = run_wand_bin(["xor", "Hello", "--key", "0x00", "--format", "utf8"])
    assert result.returncode == 0
    assert "Hello" in result.stdout.decode()

def test_xor_self_is_zero():
    """Test XOR data with itself is zero."""
    result = run_wand_bin(["xor", "Hello", "--key", "Hello", "--format", "hex"])
    assert result.returncode == 0
    assert "0x0000000000" in result.stdout.decode()
