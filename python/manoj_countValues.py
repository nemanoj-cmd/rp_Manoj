"""
Filename:           manoj_countValues.py
Coded By:           Neha Manoj
Date Submitted:     12/13/26
Description:        takes a user entered dictionary and returns the number 
                    of unique values it contains, where all values are of 
                    the integer data type and all of the keys are strings.
"""

entries = {}

num = int(input("Enter the number of entries: "))   #amount of entries to add to dictionary

for i in range(num):
    x = input("Enter a key: ")                      #add key
    y = int(input("Enter the value: "))             #add valye for correpsponding key
    entries[x] = y
val = len(entries.values())                    #number of unique values in the dictionary

print(f"There are {val} unique values in the dictionary")   #print number of unique values

for x, y in entries.items():
    print(x, y)         #print keys and values in the dictionary