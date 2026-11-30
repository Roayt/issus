from issus.byte_reader import read_little_endian


def parse_program_elf_value(elf_bytes, start):

    first_p_type = start + 0
    second_p_flags = start + 4
    third_p_offset = start + 8
    fourth_p_vaddr = start + 16
    fifth_p_paddr = start + 24
    sixth_p_filesz = start + 32
    seventh_p_memsz = start + 40
    eighth_p_align = start + 48

    p_type = read_little_endian(elf_bytes, first_p_type, 4)
    p_flags = read_little_endian(elf_bytes, second_p_flags, 4)
    p_offset = read_little_endian(elf_bytes, third_p_offset, 8)
    p_vaddr = read_little_endian(elf_bytes, fourth_p_vaddr, 8)
    p_paddr = read_little_endian(elf_bytes, fifth_p_paddr, 8)
    p_filesz = read_little_endian(elf_bytes, sixth_p_filesz, 8)
    p_memsz = read_little_endian(elf_bytes, seventh_p_memsz, 8)
    p_align = read_little_endian(elf_bytes, eighth_p_align, 8)

    return (p_type, p_flags, p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_align)
