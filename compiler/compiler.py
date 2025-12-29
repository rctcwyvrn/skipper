import sys

L = "l"
R = "r"
X = "x"
A = "a"
I = "i"
P = "p"
W = "w"
C = "c"

INSTRS = [L, R, X, A, I, P, W, C]

def load_prog():
    instrs = []
    with open(sys.argv[1], "r") as f:
        program = f.read()
        instrs = program.split("\n")
        return instrs

def unnest(xs):
    res = []
    for part in xs:
        if isinstance(part, list) or isinstance(part, tuple):
            res.extend(unnest(part))
        else:
            res.append(part)
    return res

prelude = [ ]
cur_pos = 0
cur_frame = 0
xs = []

# INVARIANT: Each frame is [0, <64 byte number, LE>]
# INVARIANT: cur_pos always ends at the zero of cur_frame
frame_len = 1 + 64

def relocate(pos):
    raw_pos = pos * frame_len
    return raw_pos

def to(relocated):
    global cur_pos

    if cur_pos > relocated:
        p = [ L ] * (cur_pos - relocated)
        cur_pos = relocated
        return p
    elif cur_pos == relocated: 
        return []
    else:
        p = [ R ]  * (relocated - cur_pos)
        cur_pos = relocated
        return p


def set_tape(x64):
    return [ 
        [ P ] + [ I ] * x  + [ R ] * (i + 1) + [ W ] + [ L ] * (i + 1)  
        for i,x in enumerate([x for x in x64.to_bytes(64, byteorder="little")])
    ]

def if_zero_else_pull(if_zero_dest, else_dest):
    ret = cur_pos

    if if_zero_dest == else_dest:
        raise SyntaxError("wtf man you set the same dests in an if-zero-else-pull")

    if if_zero_dest < else_dest:
        return []
    
    # if_zero_dest > else_dest
    return []

def compile(instrs):
    global cur_pos
    global xs

    for i in instrs:
        if i.strip() == "":
            continue 
        s = [s.strip() for s in i.split(" ")]
        if s[0] == "set":
            xs += set_tape(int(s[1]))
        elif s[0] == "to":
            xs += to(relocate(int(s[1])))
        elif s[0] == "if-zero-pull-else":
            xs += if_zero_else_pull(relocate(int(s[1]), relocate(int(s[2]))))
        else:
            print("invalid!", s)
            return "bweh"
    return unnest(prelude + xs)

if __name__ == "__main__":
    with open(sys.argv[2], "w") as f:
        f.write("".join(compile(load_prog())))