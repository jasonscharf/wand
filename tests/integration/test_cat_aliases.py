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

def test_cat_basic():
    """Test cat with basic format."""
    result = run_wand_bin(["cat", "hello", "-f", "utf8"])
    assert result.returncode == 0
    assert result.stdout.decode().strip() == "hello"

def test_cat_hd_alias():
    """Test cat with hd alias for hexdump."""
    result = run_wand_bin(["cat", "hello", "-f", "hd"])
    assert result.returncode == 0
    assert "00000000: 6865 6c6c 6f" in result.stdout.decode()

def test_bin_aliases():
    """Test short aliases across different bin commands."""
    # xor -k
    result = run_wand_bin(["xor", "0xAA", "-k", "0xFF", "-f", "hex"])
    assert result.returncode == 0
    assert "0x55" in result.stdout.decode().lower()
    
    # reverse-bits -p
    result = run_wand_bin(["reverse-bits", "0x01", "-p", "-f", "hex"])
    assert result.returncode == 0
    # 0x01 (0000 0001) -> per-byte reverse -> (1000 0000) = 0x80
    assert "0x80" in result.stdout.decode().lower()
    
    # rotate -b
    result = run_wand_bin(["rotate", "0x01", "-b", "-f", "hex"])
    assert result.returncode == 0
    # 0x01 rotate 1 bit right -> 0x80
    assert "0x80" in result.stdout.decode().lower()

def test_cat_stdin():
    """Test cat reading from STDIN."""
    result = run_wand_bin(["cat", "-f", "hex"], input_data=b"test")
    assert result.returncode == 0
    # "test" = 0x74657374
    assert "0x74657374" in result.stdout.decode().lower()
