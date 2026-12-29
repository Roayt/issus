from issus.byte_reader import read_little_endian
from issus.elf_error import ElfError
from issus.elf_parser_error import ElfParserError, to_elf_error
from issus.lenient_header import lenient_header_validation
from issus.strict_header import strict_header_validation
from issus.strict_output import return_output
from issus.strict_program_header import strict_program_header_validation


def load(elf_bytes, feature_numbers, deploy_check):

    try:
        e_flags = read_little_endian(elf_bytes, 48, 4)

    except ElfParserError as error:
        code = to_elf_error(error)
        return code, 0, 0, 0, 0, 0

    try:
        if e_flags == 3:
            strict_header_validation(elf_bytes)
            strict_program_header_validation(elf_bytes)
            result = return_output(elf_bytes)
            return result

        if e_flags < 3:
            lenient_header_validation(elf_bytes)
            raise NotImplementedError

        else:
            return ElfError.UnsupportedSBPFVersion, 0, 0, 0, 0, 0

    except ElfParserError as error:
        code = to_elf_error(error)
        return code, 0, 0, 0, 0, 0
