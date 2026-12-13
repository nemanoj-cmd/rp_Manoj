"""
Filename:           Manoj_regex.py
Coded By:           Neha Manoj
Date Submitted:     12/7/26
Description:        Write a program to look for lines of the form:
                    “New Revision:  *****” ,where a“*” represents a single digit [0-9].
"""
import re #import re to use functions like findall

numbers = []
f = open("L10_mbox-short.txt", "r") #Opens and reads file

for line in f:
    line = line.rstrip()    #reomves unnecessary whitespace
    numbers.extend(int(num) for num in re.findall(r"^New Revision:\s+([0-9]+)", line))
    #finds lines that fit the format and extracts the numbers from them to put into an array

f.close() 

if numbers: #ensures that array is not empty to avoid /0
    average = sum(numbers) / len(numbers) #finds the average
    print(round(average, 3)) #round to 3 decimals