# Skipper

A trivially constant-time assembly and compiler

Hacked together at 39c3

Based on [woodpecker](https://github.com/radical-semiconductor/woodpecker)

# Instructions
- Move left (l)
- Move right (r)
- Logic between the held register byte and the tape byte, writes to the reg byte (x, a)
- Increment by 1 (i)
- Read to register (p for pull)
- write to tape (w)