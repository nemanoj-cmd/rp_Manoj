"""
Filename:           Manoj_intersect.py
Coded By:           Neha Manoj
Date Submitted:     12/13/26
Description:        compares the two dictionaries shown below and prints a 
                    third dictionary to the screen that contains only the key/value 
                    pairs found in both of the original two dictionaries.
"""

dict1 = {"red":3, "blue":5, "green": 3, "yellow": 1, "purple": 2, "orange": 1} #create dictionaries
dict2 = {"yellow":1, "blue":2, "orange": 1, "red": 1, "green": 3, "purple": 4}

inter = {}
for x, y in (dict1.items()):            #x = key, y = value
    if x in dict2 and dict2[x] == y:    #if key and values are the same then x is added to inter
        inter[x] = y

inter.sort()                            #sort and print
for i in inter:         
    print(i, inter[i])