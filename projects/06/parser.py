from enum import Enum

from helper import COMP_CODES, JUMP_CODES


class CommandType(Enum):
    A_COMMAND = 1
    C_COMMAND = 2
    L_COMMAND = 3


class Parser:
    def __init__(self, input_file):
        self.input_file = input_file

        with open(self.input_file, 'r') as fh:
            self.content = fh.readlines()
            
        self.iterator = iter(self.content)

        self.currentCommand = None
        self.nextCommand = None

    def isCommentOrEmpty(self, line):
        line = line.strip()
        return line == '' or line.startswith('//')

    def hasMoreCommands(self):
        # a command already found but not yet consumed by advance()
        if self.nextCommand is not None:
            return True

        while True:
            try:
                line = next(self.iterator)
            except StopIteration:  # end of file
                return False
            if not self.isCommentOrEmpty(line):
                self.nextCommand = line.split('//')[0].strip()
                return True

    def advance(self):
        self.currentCommand = self.nextCommand
        self.nextCommand = None

    def commandType(self):
        if self.currentCommand.startswith('@'):
            return CommandType.A_COMMAND
        if self.currentCommand.startswith('(') and self.currentCommand.endswith(')'):
            return CommandType.L_COMMAND
        return CommandType.C_COMMAND

    def symbol(self):
        commandType = self.commandType()
        if commandType == CommandType.A_COMMAND:
            return self.currentCommand[1:]
        if commandType == CommandType.L_COMMAND:
            return self.currentCommand[1:-1]

    def dest(self):
        if '=' not in self.currentCommand:
            return '000'

        destination = self.currentCommand.split('=')[0]
        bits = list('000')
        if 'A' in destination:
            bits[0] = '1'
        if 'D' in destination:
            bits[1] = '1'
        if 'M' in destination:
            bits[2] = '1'
        return ''.join(bits)

    def comp(self):
        # the part after any '=' and before any ';'
        computation = self.currentCommand.split('=')[-1].split(';')[0].strip()
        return COMP_CODES[computation]

    def jump(self):
        if ';' not in self.currentCommand:
            return '000'

        jumpPart = self.currentCommand.split(';')[1].strip()
        if jumpPart == '':
            return '000'
        return JUMP_CODES[jumpPart]
