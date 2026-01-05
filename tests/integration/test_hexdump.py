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

def test_hexdump_format_output():
    """Test that hexdump format matches xxd-like output."""
    # Data: "Hello World!"
    data = b"Hello World!"
    result = run_wand_bin(["reverse", "Hello World!", "--format", "hexdump"])
    assert result.returncode == 0
    output = result.stdout.decode().strip()
    
    # Expected hex for "!dlroW olleH"
    # 21 64 6c 72 6f 57 20 6f 6c 6c 65 48
    # Grouped: 2164 6c72 6f57 206f 6c6c 6548
    assert "00000000: 2164 6c72 6f57 206f 6c6c 6548" in output
    assert "!dlroW olleH" in output
    
    # Test multi-line hexdump
    data_32 = b"a" * 32
    result = run_wand_bin(["reverse", "a"*32, "--format", "hexdump"])
    assert result.returncode == 0
    lines = result.stdout.decode().strip().split("\n")
    assert len(lines) == 2
    assert lines[0].startswith("00000000:")
    assert lines[1].startswith("00000010:")

def test_hexdump_alignment():
    """Test that hexdump alignment matches exactly."""
    # 1 byte
    result = run_wand_bin(["reverse", "a", "--format", "hexdump"])
    assert result.returncode == 0
    output = result.stdout.decode().strip()
    # 00000000: 61                                       a
    # Offset(8) + : (1) + space(1) + hex(39) + spaces(2) + ascii(1) = 52 characters
    assert len(output) == 52
    assert output == "00000000: 61                                       a"

def test_hexdump_all_commands():
    """Check that hexdump works for all bin commands."""
    for cmd in ["reverse", "reverse-bits", "rotate"]:
        result = run_wand_bin([cmd, "0x01", "--format", "hexdump"])
        assert result.returncode == 0
        assert "00000000:" in result.stdout.decode()
