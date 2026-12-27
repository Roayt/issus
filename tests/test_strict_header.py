import pytest

from issus.elf_parser_error import InvalidFileHeader
from issus.strict_header import strict_header_validation


def test_120_bytes_returns_20_values():
    data = bytes.fromhex(
        "7f 45 4c 46 02 01 01 00 00 00 00 00 00 00 00 00 00 00 f7 00 01 00 00 00 00 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 03 00 00 00 40 00 38 00 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00"
    )
    result = strict_header_validation(data)

    assert result == (
        b"\x7fELF",
        2,
        1,
        1,
        0,
        0,
        b"\x00\x00\x00\x00\x00\x00\x00",
        0,
        247,
        1,
        0,
        64,
        0,
        3,
        64,
        56,
        1,
        0,
        0,
        0,
    )


def test_wrong_magic_raises_invalid_file_header():
    data = bytes.fromhex(
        "7f 45 4c 56 02 01 01 00 00 00 00 00 00 00 00 00 00 00 f7 00 01 00 00 00 00 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 03 00 00 00 40 00 38 00 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00"
    )
    with pytest.raises(InvalidFileHeader):
        strict_header_validation(data)


def test_zero_e_phnum_raises_invalid_file_header():
    data = bytes.fromhex(
        "7f 45 4c 46 02 01 01 00 00 00 00 00 00 00 00 00 00 00 f7 00 01 00 00 00 00 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 03 00 00 00 40 00 38 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00"
    )
    with pytest.raises(InvalidFileHeader):
        strict_header_validation(data)


def test_119_bytes_raises_invalid_file_header():
    data = bytes.fromhex(
        "7f 45 4c 46 02 01 01 00 00 00 00 00 00 00 00 00 00 00 f7 00 01 00 00 00 00 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 03 00 00 00 40 00 38 00 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 "
    )
    with pytest.raises(InvalidFileHeader):
        strict_header_validation(data)


def test_wrong_machine_raises_invalid_file_header():
    data = bytes.fromhex(
        "7f 45 4c 46 02 01 01 00 00 00 00 00 00 00 00 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00 00 00 40 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 03 00 00 00 40 00 38 00 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00"
    )
    with pytest.raises(InvalidFileHeader):
        strict_header_validation(data)
