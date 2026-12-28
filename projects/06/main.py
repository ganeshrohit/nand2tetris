from parser import *
from helper import *
import sys
from pathlib import Path


def main(args):
    if len(args) == 1:
        print("ERROR: no input file given")
        return

    input_asm_file = Path(args[1])
    parsed_file = Parser(input_asm_file)

    hack_code_file = input_asm_file.with_suffix(".hack")

    # first pass: record labels
    instruction_count = 0

    while parsed_file.hasMoreCommands():
        parsed_file.advance()
        command_type = parsed_file.commandType()

        if command_type == CommandType.L_COMMAND:
            # a label takes the number of the next instruction; this adds or updates it
            SymbolTable[parsed_file.symbol()] = instruction_count
        else:
            instruction_count += 1

    # second pass: translate, reading the file again from the start
    parsed_file = Parser(input_asm_file)
    binary_commands = []
    variable_address = 16

    while parsed_file.hasMoreCommands():
        parsed_file.advance()
        command_type = parsed_file.commandType()

        if command_type == CommandType.A_COMMAND:
            symbol = parsed_file.symbol()
            if symbol.isdigit():
                value = symbol
            else:
                if symbol not in SymbolTable:
                    SymbolTable[symbol] = variable_address
                    variable_address += 1
                value = SymbolTable[symbol]
            binary_commands.append('0' + decimalToBinary(value))
        elif command_type == CommandType.C_COMMAND:
            binary_commands.append(
                '111' + parsed_file.comp() + parsed_file.dest() + parsed_file.jump()
            )

    with open(hack_code_file, 'w') as fh:
        for line in binary_commands:
            fh.write(line + '\n')


if __name__ == "__main__":
    main(sys.argv)
