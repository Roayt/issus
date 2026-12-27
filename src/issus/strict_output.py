import xxhash

from issus.byte_reader import read_little_endian
from issus.elf_program_header import parse_program_elf_value
from issus.strict_program_header import strict_program_header_validation


def return_output(elf_bytes):

    _p_type, _p_flags, _p_offset, p_vaddr, _p_paddr, p_filesz, _p_memsz, _p_align = (
        strict_program_header_validation(elf_bytes)
    )

    (
        _p_type,
        rodata_flags,
        p_offset,
        _p_vaddr,
        _p_paddr,
        rodata_size,
        _p_memsz,
        _p_align,
    ) = parse_program_elf_value(elf_bytes, 64)

    e_entry = read_little_endian(elf_bytes, 24, 8)
    text_cnt = p_filesz // 8
    entry_pc = (e_entry - p_vaddr) // 8

    if rodata_flags == 4:
        rodata = elf_bytes[p_offset : p_offset + rodata_size]
        rodata_hash = xxhash.xxh64(rodata).intdigest()

    else:
        rodata_hash = xxhash.xxh64(b"").intdigest()

    return 0, rodata_hash, text_cnt, 0, entry_pc, 17241709254077376921
