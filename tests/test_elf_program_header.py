import pytest

from issus.elf_parser_error import OutOfBounds
from issus.elf_program_header import parse_program_elf_value


def test_entry_at_start_8_returns_8_values():

    data = bytes.fromhex(
        "ff ff ff ff ff ff ff ff 51 e5 74 64 01 02 03 04 03 00 00 00 00 00 00 00 04 00 00 00 00 00 00 00 05 00 00 00 00 00 00 00 06 00 00 00 00 00 00 00 07 00 00 00 00 00 00 00 08 00 00 00 00 00 00 00"
    )
    result = parse_program_elf_value(data, 8)

    assert result == (0x6474E551, 0x04030201, 3, 4, 5, 6, 7, 8)


def test_55_bytes_raises_out_of_bounds():
    data = bytes.fromhex(
        "51 e5 74 64 01 02 03 04 03 00 00 00 00 00 00 00 04 00 00 00 00 00 00 00 05 00 00 00 00 00 00 00 06 00 00 00 00 00 00 00 07 00 00 00 00 00 00 00 08 00 00 00 00 00 00"
    )
    with pytest.raises(OutOfBounds):
        parse_program_elf_value(data, 0)
