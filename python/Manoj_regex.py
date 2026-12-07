"""
Filename:           Manoj_regex.py
Coded By:           Neha Manoj
Date Submitted:     12/7/26
Description:        Write a program to look for lines of the form: 
                    “New Revision:  *****” ,where a“*” represents a single digit [0-9].
"""
import re

f = open('L10_mbox-short.txt', 'r')

for line in f:
    line = line.rstrip()
    x = re.findall('^New Revision: ([0-9]+)', line)

total = 0
for i in x:
    total += int(i)

print(total/len(x))