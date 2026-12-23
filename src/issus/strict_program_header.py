from issus.elf_header import parse_elf_value
from issus.elf_parser_error import InvalidFileHeader, InvalidProgramHeader
from issus.elf_program_header import parse_program_elf_value


def strict_program_header_validation(elf_bytes):

    (p_type, p_flags, p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_align) = (
        parse_program_elf_value(elf_bytes, 64)
    )

    (
        _ei_mag,
        _ei_class,
        _ei_data,
        _ei_version,
        _ei_osabi,
        _ei_abiversion,
        _ei_pad,
        _e_type,
        _e_machine,
        _e_version,
        e_entry,
        e_phoff,
        _e_shoff,
        _e_flags,
        _e_ehsize,
        e_phentsize,
        e_phnum,
        _e_shentsize,
        _e_shnum,
        _e_shstrndx,
    ) = parse_elf_value(elf_bytes)

    initial_offset = 64 + (e_phentsize * e_phnum)

    if p_flags == 4:
        expected_entries = 2
    else:
        expected_entries = 1

    if expected_entries == 2 and e_phnum < 2:
        raise InvalidFileHeader

    for i in range(expected_entries):
        value = e_phoff + i * e_phentsize

        if i != 0:
            (
                p_type,
                p_flags,
                p_offset,
                p_vaddr,
                p_paddr,
                p_filesz,
                p_memsz,
                p_align,
            ) = parse_program_elf_value(elf_bytes, value)

        if expected_entries == 2 and i == 0 and p_flags != 4:
            raise InvalidProgramHeader

        if expected_entries == 2 and i == 1 and p_flags != 1:
            raise InvalidProgramHeader

        if expected_entries == 1 and i == 0 and p_flags != 1:
            raise InvalidProgramHeader

        if p_type != 1:
            raise InvalidProgramHeader

        if initial_offset != p_offset:
            raise InvalidProgramHeader

        if p_offset >= len(elf_bytes):
            raise InvalidProgramHeader

        if p_offset % 8 != 0:
            raise InvalidProgramHeader

        if expected_entries == 2 and i == 0:
            if p_vaddr != 0 or p_paddr != 0:
                raise InvalidProgramHeader
        else:
            if p_vaddr != 4294967296:
                raise InvalidProgramHeader

            if p_paddr != 4294967296:
                raise InvalidProgramHeader

        if p_filesz > len(elf_bytes) - p_offset:
            raise InvalidProgramHeader

        initial_offset = initial_offset + p_filesz

        if p_filesz != p_memsz:
            raise InvalidProgramHeader

        if p_filesz % 8 != 0:
            raise InvalidProgramHeader

        if p_memsz >= 4294967296:
            raise InvalidProgramHeader

    if e_entry + 7 >= p_vaddr + p_memsz:
        raise InvalidFileHeader

    if e_entry % 8 != 0:
        raise InvalidFileHeader

    if p_vaddr > e_entry + 7:
        raise InvalidFileHeader

    return (p_type, p_flags, p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_align)
