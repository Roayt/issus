from issus.byte_reader import read_little_endian
from issus.strict_program_header import strict_program_header_validation


def return_output(elf_bytes):

    _p_type, _p_flags, _p_offset, p_vaddr, _p_paddr, p_filesz, _p_memsz, _p_align = (
        strict_program_header_validation(elf_bytes)
    )

    e_entry = read_little_endian(elf_bytes, 24, 8)
    text_cnt = p_filesz // 8
    entry_pc = (e_entry - p_vaddr) // 8

    return text_cnt, entry_pc
