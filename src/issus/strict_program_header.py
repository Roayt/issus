from issus.elf_header import parse_elf_value
from issus.elf_parser_error import InvalidProgramHeader
from issus.elf_program_header import parse_program_elf_value


def strict_program_header_validation(elf_bytes):
    (  p_type, p_flags, p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_align
                          
    ) = parse_program_elf_value(elf_bytes,64)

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


    if p_type !=1:
        raise InvalidProgramHeader

    if p_flags !=1:
        raise InvalidProgramHeader

    if p_flags==1:
    
    
            expected_offset=64+(e_phentsize*e_phnum)
    
            if expected_offset != p_offset:
                raise InvalidProgramHeader

            if p_offset > len(elf_bytes):
                raise InvalidProgramHeader

            if p_offset % 8 !=0:
                raise InvalidProgramHeader
    
            if p_vaddr != 4294967296:
                raise InvalidProgramHeader
    
            if p_paddr != 4294967296:
                raise InvalidProgramHeader
    
            if p_filesz >= len(elf_bytes)-p_offset:
                raise InvalidProgramHeader
    
            if p_filesz !=p_memsz:
                raise InvalidProgramHeader

            if p_filesz % 8 !=0:
                    raise InvalidProgramHeader
    
            if p_memsz >= 4294967296:
                raise InvalidProgramHeader
    
            return (
                    p_type, p_flags, p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_align
            )
           