INSTR_LEFT = "l"
INSTR_RIGHT = "r"
INSTR_XOR = "x"
INSTR_AND = "a"
INSTR_INCR = "i"
INSTR_READ = "p"
INSTR_WRITE = "w"

import sys

tape_len = 2048
tape = [0] * tape_len
reg = 0
pos = 0
with open (sys.argv[1], "r") as f:
    program = f.read()
    for c in program:
        if c == INSTR_LEFT:
            pos = (pos - 1 + tape_len) % tape_len
        elif c == INSTR_RIGHT:
            pos = (pos + 1) % tape_len
        elif c == INSTR_XOR:
            reg = tape[pos] ^ reg
        elif c == INSTR_AND:
            reg = tape[pos] & reg
        elif c == INSTR_INCR:
            reg = reg + 1
        elif c == INSTR_READ:
            reg = tape[pos]
        elif c == INSTR_WRITE:
            tape[pos] = reg
        else:
            print("invalid", c)
            break
    else:
        print("done")
        print(tape)
        

