#!/usr/bin/env python3
word = input()
for letter in word:
    if letter.isupper():
        print(letter.lower(), end="")
    elif letter.islower():
        print(letter.upper(), end="")
    else:
        print(letter, end="")
print()
