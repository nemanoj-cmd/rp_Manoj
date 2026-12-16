"""
Filename:           Manoj_matingPairs.py
Coded By:           Neha Manoj
Date Submitted:     12/13/26
Description:        If the set of gerbils contains five cuddly little animals, 
                    calling gerbils.pop() five times (via a loop) will return those 
                    animals one by one, leaving the set empty at the end. 
"""

males = {"Dusty", "Murphy", "Olaf", "Dante", "Gizmo"}
females = {"Ginger", "Lily", "Piper", "Daisy", "Elsa"}
pairs = set()
while females and males:                    #while both sets are not empty:
    pairs.add((males.pop(), females.pop())) #takes one male and female puts them in the pairs set
print(pairs)                                #prints set