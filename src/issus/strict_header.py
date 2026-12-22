from issus.elf_header import parse_elf_value
from issus.elf_parser_error import InvalidFileHeader


def strict_header_validation(elf_bytes):
    (
        ei_mag,
        ei_class,
        ei_data,
        ei_version,
        ei_osabi,
        ei_abiversion,
        ei_pad,
        e_type,
        e_machine,
        e_version,
        e_entry,
        e_phoff,
        e_shoff,
        e_flags,
        e_ehsize,
        e_phentsize,
        e_phnum,
        e_shentsize,
        e_shnum,
        e_shstrndx,
    ) = parse_elf_value(elf_bytes)

    

    if ei_mag != bytes.fromhex("7f 45 4c 46"):
        raise InvalidFileHeader

    if ei_class != 2:
        raise InvalidFileHeader

    if ei_data != 1:
        raise InvalidFileHeader

    if ei_version != 1:
        raise InvalidFileHeader

    if ei_osabi != 0:
        raise InvalidFileHeader

    if ei_abiversion != 0:
        raise InvalidFileHeader

    if ei_pad != bytes.fromhex("00 00 00 00 00 00 00"):
        raise InvalidFileHeader

    if e_entry % 8 !=0:
        raise InvalidFileHeader

    if e_machine != 247:
        raise InvalidFileHeader

    if e_version != 1:
        raise InvalidFileHeader

    if e_phoff != 64:
        raise InvalidFileHeader

    if e_ehsize != 64:
        raise InvalidFileHeader

    if e_phentsize != 56:
        raise InvalidFileHeader

    if e_phnum == 0:
        raise InvalidFileHeader

    end = 64 + 56 * e_phnum

    if end > len(elf_bytes):
        raise InvalidFileHeader

    return (
        ei_mag,
        ei_class,
        ei_data,
        ei_version,
        ei_osabi,
        ei_abiversion,
        ei_pad,
        e_type,
        e_machine,
        e_version,
        e_entry,
        e_phoff,
        e_shoff,
        e_flags,
        e_ehsize,
        e_phentsize,
        e_phnum,
        e_shentsize,
        e_shnum,
        e_shstrndx,
    )
