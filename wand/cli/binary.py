import click
import sys

from bitstring import BitArray
from wand.cli.formats import parse_input, format_output


@click.group()
def bin():
    """Generic binary utilities."""
    pass

@bin.command("rbytes")
@click.argument("data", required=False)
@click.option("-f", "--format", "output_format", type=click.Choice(["hex", "bin", "dec", "base64", "utf8", "hexdump", "hd", "raw"]), default="hex")
def reverse(data, output_format):
    """Reverse byte sequence."""
    if data:
        bits = parse_input(data)
    else:
        # Read from stdin
        stdin_data = sys.stdin.buffer.read()
        bits = BitArray(bytes=stdin_data)

    # Reverse bytes
    reversed_bits = BitArray()
    for i in range(len(bits) // 8 - 1, -1, -1):
        reversed_bits.append(bits[i*8:(i+1)*8])

    if output_format == "raw":
        sys.stdout.buffer.write(reversed_bits.bytes)
    else:
        print(format_output(reversed_bits, output_format))


@bin.command("rbits")
@click.argument("data", required=False)
@click.option("-p", "--per-byte", is_flag=True, help="Reverse bits within each byte instead of entire sequence")
@click.option("-f", "--format", "output_format", type=click.Choice(["hex", "bin", "dec", "base64", "utf8", "raw", "hexdump", "hd"]), default="hex")
def reverse_bits(data, per_byte, output_format):
    """Reverse bit order (entire sequence by default, or per-byte with --per-byte)."""
    if data:
        bits = parse_input(data)
    else:
        # Read from stdin
        stdin_data = sys.stdin.buffer.read()
        bits = BitArray(bytes=stdin_data)

    if per_byte:
        # Reverse bits within each byte
        reversed_bits = BitArray()
        for i in range(0, len(bits), 8):
            byte_bits = bits[i:i+8]
            reversed_bits.append(byte_bits[::-1])
    else:
        # Reverse entire bit sequence
        reversed_bits = bits[::-1]

    if output_format == "raw":
        sys.stdout.buffer.write(reversed_bits.bytes)
    else:
        print(format_output(reversed_bits, output_format))


@bin.command()
@click.argument("data", required=False)
@click.option("-b", "--bits", is_flag=True, help="Rotate bits instead of bytes")
@click.option("-f", "--format", "output_format", type=click.Choice(["hex", "bin", "dec", "base64", "utf8", "raw", "hexdump", "hd"]), default="raw")
def rotate(data, bits, output_format):
    """Rotate bytes/bits (1 position right)."""
    if data:
        bit_data = parse_input(data)
    else:
        stdin_data = sys.stdin.buffer.read()
        bit_data = BitArray(bytes=stdin_data)

    if not bit_data:
        return

    if bits:
        # Rotate bits (1 bit right)
        rotated = BitArray()
        for i in range(0, len(bit_data), 8):
            byte_bits = bit_data[i:i+8]
            if len(byte_bits) == 8:
                rotated_byte = byte_bits[-1:] + byte_bits[:-1]
                rotated.append(rotated_byte)
    else:
        # Rotate bytes (1 byte right)
        if len(bit_data) >= 8:
            rotated = bit_data[-8:] + bit_data[:-8]
        else:
            rotated = bit_data

    if output_format == "raw":
        sys.stdout.buffer.write(rotated.bytes)
    else:
        print(format_output(rotated, output_format))


@bin.command()
@click.argument("data", required=False)
@click.option("-f", "--format", "output_format", type=click.Choice(["bits", "bytes"]), default="bytes", help="Calculate entropy per bit or per byte")
def entropy(data, output_format):
    """Calculate Shannon entropy of data."""
    import math
    from collections import Counter

    if data:
        bit_data = parse_input(data)
        raw_data = bit_data.bytes
    else:
        raw_data = sys.stdin.buffer.read()

    if not raw_data:
        click.echo("0.0")
        return

    if output_format == "bytes":
        # Byte-level entropy (0-8 bits)
        byte_counts = Counter(raw_data)
        total = len(raw_data)
        entropy_value = 0.0

        for count in byte_counts.values():
            probability = count / total
            entropy_value -= probability * math.log2(probability)

        click.echo(f"{entropy_value:.6f}")
    else:
        # Bit-level entropy
        bit_counts = {0: 0, 1: 0}
        for byte in raw_data:
            for i in range(8):
                bit = (byte >> i) & 1
                bit_counts[bit] += 1

        total_bits = sum(bit_counts.values())
        entropy_value = 0.0
        
        for count in bit_counts.values():
            if count > 0:
                probability = count / total_bits
                entropy_value -= probability * math.log2(probability)

        click.echo(f"{entropy_value:.6f}")


@bin.command()
@click.argument("data", required=False)
@click.option("-k", "--key", required=True, help="XOR key (hex, bin, base64, or utf8)")
@click.option("-f", "--format", "output_format", type=click.Choice(["hex", "bin", "dec", "base64", "utf8", "raw", "hexdump", "hd"]), default="hex")
def xor(data, key, output_format):
    """XOR data with a key (repeating key if necessary)."""
    if data:
        bit_data = parse_input(data)
    else:
        # Read from stdin
        stdin_data = sys.stdin.buffer.read()
        bit_data = BitArray(bytes=stdin_data)

    key_bits = parse_input(key)
    key_bytes = key_bits.bytes
    data_bytes = bit_data.bytes

    if not key_bytes:
        raise click.UsageError("Key cannot be empty")

    xored = bytearray()
    for i in range(len(data_bytes)):
        xored.append(data_bytes[i] ^ key_bytes[i % len(key_bytes)])

    result_bits = BitArray(bytes=bytes(xored))

    if output_format == "raw":
        sys.stdout.buffer.write(result_bits.bytes)
    else:
        print(format_output(result_bits, output_format))


@bin.command()
@click.argument("data", required=False)
@click.option("-f", "--format", "output_format", type=click.Choice(["hex", "bin", "dec", "base64", "utf8", "raw", "hexdump", "hd"]), default="hex")
def cat(data, output_format):
    """Output data in specified format."""
    if data:
        bits = parse_input(data)
    else:
        # Read from stdin
        stdin_data = sys.stdin.buffer.read()
        bits = BitArray(bytes=stdin_data)
    
    if output_format == "raw":
        sys.stdout.buffer.write(bits.bytes)
    else:
        print(format_output(bits, output_format))
