#!/usr/bin/python3
for i in range(97, 123):
    letter = format(chr(i))
    if letter is "q" or letter is "e":
        pass
    else:
        print(letter, end=" ")