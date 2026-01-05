import pytest
import asyncio
from wand.core.FlowComponent import FlowComponent
from wand.components import COMPONENT_REGISTRY

class MockContext:
    def __init__(self):
        self.logger = type('MockLogger', (), {'info': print, 'error': print, 'debug': print})()
    def get_component_config(self, component_id: str):
        return {}

@pytest.mark.asyncio
async def test_component_metadata():
    """
    Verify that all registered components have the required CyberChef metadata.
    """
    for op_id, comp_class in COMPONENT_REGISTRY.items():
        assert hasattr(comp_class, 'op_id'), f"{comp_class.__name__} missing op_id"
        assert hasattr(comp_class, 'display_name'), f"{comp_class.__name__} missing display_name"
        assert hasattr(comp_class, 'description'), f"{comp_class.__name__} missing description"
        assert hasattr(comp_class, 'args'), f"{comp_class.__name__} missing args"
        assert isinstance(comp_class.args, list), f"{comp_class.__name__}.args must be a list"

@pytest.mark.asyncio
async def test_component_instantiation():
    """
    Verify that all registered components can be instantiated and have ports.
    """
    context = MockContext()
    for op_id, comp_class in COMPONENT_REGISTRY.items():
        comp = comp_class(f"test_{op_id}", context)
        assert isinstance(comp, FlowComponent)
        # Every component must have at least one port
        assert len(comp.ports) >= 1, f"{op_id} has no ports"

@pytest.mark.asyncio
async def test_text_ops():
    """
    Functional test for newly added Text Ops.
    """
    context = MockContext()
    
    # A1Z26
    encode = COMPONENT_REGISTRY["a1z26_encode"]("e", context)
    decode = COMPONENT_REGISTRY["a1z26_decode"]("d", context)
    
    results = []
    encode.out_port.send = lambda x: results.append(x)
    encode.handle_data("HELLO")
    assert results[0] == "8-5-12-12-15"
    
    results = []
    decode.out_port.send = lambda x: results.append(x)
    decode.handle_data("8-5-12-12-15")
    assert results[0] == "HELLO"
    
    # ROT13
    rot13 = COMPONENT_REGISTRY["rot13"]("r", context)
    results = []
    rot13.out_port.send = lambda x: results.append(x)
    rot13.handle_data("URYYB")
    assert results[0] == "HELLO"
    
    # Reverse
    rev = COMPONENT_REGISTRY["reverse"]("rev", context)
    results = []
    rev.out_port.send = lambda x: results.append(x)
    rev.handle_data("HELLO")
    assert results[0] == "OLLEH"
    rev.handle_data(b"\x01\x02\x03")
    assert results[1] == b"\x03\x02\x01"

@pytest.mark.asyncio
async def test_modern_hashing():
    """
    Functional test for Argon2 and Scrypt.
    """
    context = MockContext()
    
    # Argon2
    argon = COMPONENT_REGISTRY["argon2"]("a", context)
    results = []
    argon.out_port.send = lambda x: results.append(x)
    argon.handle_data("password")
    assert len(results[0]) == 64 # hex of 32 bytes
    
    # Scrypt
    scr = COMPONENT_REGISTRY["scrypt"]("s", context)
    results = []
    scr.out_port.send = lambda x: results.append(x)
    scr.handle_data("password")
    assert len(results[0]) == 64 # hex of 32 bytes

@pytest.mark.asyncio
async def test_batch1_operations():
    """
    Functional test for Batch 1: Bitwise & Arithmetic.
    """
    context = MockContext()
    
    # ADD
    add = COMPONENT_REGISTRY["add"]("add", context)
    add.key = b"\x01"
    results = []
    add.out_port.send = lambda x: results.append(x)
    add.handle_data(b"\x00\xff")
    assert results[0] == b"\x01\x00"
    
    # SUB
    sub = COMPONENT_REGISTRY["sub"]("sub", context)
    sub.key = b"\x01"
    results = []
    sub.out_port.send = lambda x: results.append(x)
    sub.handle_data(b"\x01\x00")
    assert results[0] == b"\x00\xff"
    
    # Multiply
    mul = COMPONENT_REGISTRY["multiply"]("mul", context)
    mul.key = b"\x02"
    results = []
    mul.out_port.send = lambda x: results.append(x)
    mul.handle_data(b"\x01\x80")
    assert results[0] == b"\x02\x00"
    
    # Divide
    div = COMPONENT_REGISTRY["divide"]("div", context)
    div.key = b"\x02"
    results = []
    div.out_port.send = lambda x: results.append(x)
    div.handle_data(b"\x02\x04")
    assert results[0] == b"\x01\x02"

    # AND
    and_op = COMPONENT_REGISTRY["and"]("and", context)
    and_op.key = b"\x0f"
    results = []
    and_op.out_port.send = lambda x: results.append(x)
    and_op.handle_data(b"\xff\x00")
    assert results[0] == b"\x0f\x00"

    # OR
    or_op = COMPONENT_REGISTRY["or"]("or", context)
    or_op.key = b"\x0f"
    results = []
    or_op.out_port.send = lambda x: results.append(x)
    or_op.handle_data(b"\xf0\x00")
    assert results[0] == b"\xff\x0f"

    # NOT
    not_op = COMPONENT_REGISTRY["not"]("not", context)
    results = []
    not_op.out_port.send = lambda x: results.append(x)
    not_op.handle_data(b"\xff\x00")
    assert results[0] == b"\x00\xff"

    # Bit Shift Left
    bsl = COMPONENT_REGISTRY["bit_shift_left"]("bsl", context)
    bsl.amount = 1
    results = []
    bsl.out_port.send = lambda x: results.append(x)
    bsl.handle_data(b"\x01\x80")
    assert results[0] == b"\x02\x00"

    # Bit Shift Right
    bsr = COMPONENT_REGISTRY["bit_shift_right"]("bsr", context)
    bsr.amount = 1
    bsr.shift_type = "Logical shift"
    results = []
    bsr.out_port.send = lambda x: results.append(x)
    bsr.handle_data(b"\x02\x80")
    assert results[0] == b"\x01\x40"

    # Rotate Left
    rotl = COMPONENT_REGISTRY["rotate_left"]("rotl", context)
    rotl.amount = 1
    rotl.carry = False
    results = []
    rotl.out_port.send = lambda x: results.append(x)
    rotl.handle_data(b"\x80\x01")
    assert results[0] == b"\x01\x02"

    # Rotate Right
    rotr = COMPONENT_REGISTRY["rotate_right"]("rotr", context)
    rotr.amount = 1
    rotr.carry = False
    results = []
    rotr.out_port.send = lambda x: results.append(x)
    rotr.handle_data(b"\x01\x80")
    assert results[0] == b"\x80\x40"

    # Hamming Distance
    hamming = COMPONENT_REGISTRY["hamming_distance"]("hd", context)
    hamming.delimiter = "\n\n"
    hamming.unit = "Bit"
    results = []
    hamming.out_port.send = lambda x: results.append(x)
    hamming.handle_data("A\n\nB") # A=65(01000001), B=66(01000010) -> XOR=00000011 -> dist=2
    assert results[0] == b"2"

@pytest.mark.asyncio
async def test_batch2_operations():
    """
    Functional test for Batch 2: Date/Time & Timestamps.
    """
    context = MockContext()
    
    # From UNIX Timestamp
    f_unix = COMPONENT_REGISTRY["from_unix_timestamp"]("f_unix", context)
    f_unix.units = "Seconds (s)"
    results = []
    f_unix.out_port.send = lambda x: results.append(x)
    f_unix.handle_data(b"978346800")
    assert results[0] == b"Mon 1 January 2001 11:00:00 UTC"

    # To UNIX Timestamp
    t_unix = COMPONENT_REGISTRY["to_unix_timestamp"]("t_unix", context)
    t_unix.units = "Seconds (s)"
    t_unix.show_dt = False
    results = []
    t_unix.out_port.send = lambda x: results.append(x)
    t_unix.handle_data(b"Mon 1 January 2001 11:00:00 UTC")
    assert results[0] == b"978346800"

    # UNIX Timestamp to Windows Filetime
    u_win = COMPONENT_REGISTRY["unix_timestamp_to_windows_filetime"]("u_win", context)
    u_win.units = "Seconds (s)"
    u_win.format = "Decimal"
    results = []
    u_win.out_port.send = lambda x: results.append(x)
    u_win.handle_data(b"978346800")
    assert results[0] == b"126228204000000000"

    # Windows Filetime to UNIX Timestamp
    win_u = COMPONENT_REGISTRY["windows_filetime_to_unix_timestamp"]("win_u", context)
    win_u.units = "Seconds (s)"
    win_u.format = "Decimal"
    results = []
    win_u.out_port.send = lambda x: results.append(x)
    win_u.handle_data(b"126228204000000000")
    assert results[0] == b"978346800"

    # Parse DateTime
    p_dt = COMPONENT_REGISTRY["parse_date_time"]("p_dt", context)
    p_dt.fmt = "DD/MM/YYYY HH:mm:ss"
    results = []
    p_dt.out_port.send = lambda x: results.append(x)
    p_dt.handle_data(b"01/01/2001 11:00:00")
    assert b"Monday 01 January 2001" in results[0]

    # Translate DateTime Format
    tr_dt = COMPONENT_REGISTRY["translate_date_time_format"]("tr_dt", context)
    tr_dt.in_fmt = "DD/MM/YYYY HH:mm:ss"
    tr_dt.out_fmt = "YYYY-MM-DD HH:mm:ss"
    results = []
    tr_dt.out_port.send = lambda x: results.append(x)
    tr_dt.handle_data(b"01/01/2001 11:00:00")
    assert results[0] == b"2001-01-01 11:00:00"

    # DateTime Delta
    dt_d = COMPONENT_REGISTRY["date_time_delta"]("dt_d", context)
    dt_d.delim = "\n\n"
    dt_d.units = "Seconds (s)"
    results = []
    dt_d.out_port.send = lambda x: results.append(x)
    dt_d.handle_data(b"2001-01-01 11:00:00\n\n2001-01-01 11:00:01")
    assert results[0] == b"1.0"

    # Extract Dates
    ex_d = COMPONENT_REGISTRY["extract_dates"]("ex_d", context)
    results = []
    ex_d.out_port.send = lambda x: results.append(x)
    ex_d.handle_data(b"The date is 2023-10-27 and also 28/10/2023")
    assert b"2023-10-27" in results[0]
    assert b"28/10/2023" in results[0]

    # Get Time
    g_t = COMPONENT_REGISTRY["get_time"]("g_t", context)
    g_t.fmt = "YYYY"
    results = []
    g_t.out_port.send = lambda x: results.append(x)
    g_t.handle_data(b"trigger")
    import datetime
    assert results[0] == str(datetime.datetime.now().year).encode()

if __name__ == "__main__":
    asyncio.run(test_component_metadata())
    asyncio.run(test_component_instantiation())
    asyncio.run(test_text_ops())
    asyncio.run(test_modern_hashing())
    asyncio.run(test_batch1_operations())
    asyncio.run(test_batch2_operations())
    print("All component tests PASSED!")
