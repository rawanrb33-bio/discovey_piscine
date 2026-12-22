#!/usr/bin/env python3
i=0
while i in range(11):
    print(f"Table of {i}:", end=" ")
    j=0
    while j in range(11):
       print(i*j, end="\n" if j==10 else " ")
       j+=1
    i+=1
