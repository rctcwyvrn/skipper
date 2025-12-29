# Skipper

A trivially constant-time assembly and compiler

Hacked together at 39c3

Based on [woodpecker](https://github.com/radical-semiconductor/woodpecker)

# Instructions
- Move left (l)
- Move right (r)
- Logic between the held register byte and the tape byte, writes to the reg (x, a)
- Increment by 1 (i)
- Read to register (p for pull)
- Read to state (s for state)
- write to tape (w)

And the only conditionals
- Conditional decrement, move left if state = 0x00 (d)
- Conditional increment, move right if state = 0x00 (c)

# Source language #1 (.skip)
An assembly like language with some basic control flow using cdecs and some invariants. Int64 values and int64 operations

