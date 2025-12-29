#!/bin/bash

python3 compiler/compiler.py $1 $1.comp
python3 interpreter/interpreter.py debug $1.comp > debug.log