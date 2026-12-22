#!/usr/bin/env python3
my_list=[2,2,5,6,6,9,8,9,48,8,22,-12,2]
new=[x+2 for x in my_list if x>5]
my_set= set(new)
print(my_set)
