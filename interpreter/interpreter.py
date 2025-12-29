INSTR_LEFT = "l"
INSTR_RIGHT = "r"
INSTR_XOR = "x"
INSTR_AND = "a"
INSTR_INCR = "i"
INSTR_READ = "p"
INSTR_WRITE = "w"
INSTR_CDEC = "d"
INSTR_CINC = "c"
INSTR_STATE_READ = "s"

import sys

DEBUG = sys.argv[1] == "debug"



JUNK_PREFIX_BYTES = 1
IDX_SIZE = 64
FRAME_LEN = JUNK_PREFIX_BYTES + IDX_SIZE

tape_len = FRAME_LEN * 128
tape = [0] * tape_len
reg = 0
pos = 0
state = 0

def format():
    xs = [] 
    for idx in range(0, tape_len // FRAME_LEN):
        a = []
        for j in range(IDX_SIZE):
            a.append(tape[idx * FRAME_LEN + j + 1])
        xs.append(int.from_bytes(bytes(a), "little"))
    return xs

with open (sys.argv[2], "r") as f:
    program = f.read()
    for c in program:
        if c == INSTR_LEFT:
            old = pos
            pos = (pos - 1 + tape_len) % tape_len
            if DEBUG:
                print(f"left (pos = {old} -> {pos})")
        elif c == INSTR_RIGHT:
            old = pos
            pos = (pos + 1) % tape_len
            if DEBUG:
                print(f"right (pos = {old} -> {pos})")
        elif c == INSTR_XOR:
            if DEBUG:
                print(f"xor (tape[{pos}] = {reg} XOR {tape[pos]}")
            reg = tape[pos] ^ reg
        elif c == INSTR_AND:
            if DEBUG:
                print(f"and (tape[{pos}] = {reg} AND {tape[pos]}")
            reg = tape[pos] & reg
        elif c == INSTR_INCR:
            if DEBUG:
                print("++", reg, "to", reg + 1)
            reg = reg + 1
        elif c == INSTR_READ:
            if DEBUG:
                print(f"read tape[{pos}] -> reg =", tape[pos])
            reg = tape[pos]
        elif c == INSTR_WRITE:
            if DEBUG:
                print(f"write (tape[{pos}] = {reg})")
            tape[pos] = reg
        elif c == INSTR_STATE_READ:
            if DEBUG:
                print(f"readstate tape[{pos}] -> state =", tape[pos])
            state = tape[pos]
        elif c == INSTR_CDEC:
            old = pos
            if state == 0:
                pos = pos - 1
            if DEBUG:
                print(f"cdec (state = {state}) (pos = {old} -> {pos})")
        elif c == INSTR_CINC:
            old = pos
            if state == 0:
                pos = pos + 1
            if DEBUG:
                print(f"cinc (state = {state}) (pos = {old} -> {pos})")
        else:
            print("invalid", c)
            break
    else:
        print("done")
        print(tape)
        print(format())
        print(reg)
        

