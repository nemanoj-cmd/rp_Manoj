"""
Filename:           Manoj_covid.py
Coded By:           Neha Manoj
Date Submitted:     12/2/2026
Description:        Opens, reads and analyzes COVID-19 data into a readable format 
"""

f = open("covid19_txt.txt", 'r')         #opens and reads the covid19 data file

states = []                              #creates a list of the states to print later 
cases = []                               #creates a list of the cases to print later 

sumCase = 0                              #variable to store the total number of cases 

for line in f:
    line = line.split(",")               #split at comma to separate state and case number 
    states.append(line[0].strip())       #adds the state to the states list
    cases.append(line[1].strip())        #adds the case number to the cases list

for i in range(len(cases)):
    if i == 0:
        pass
    else:
        sumCase += int(cases[i])         #add each case value to the total sumCase

avgCases = sumCase/(len(cases) - 1)      #calculate the average with the total and number of states   

for i in range(len(states)):             
    print(f"{states[i]:<6} {cases[i]:<6}")      #format the state and case value to be printed

print(f"\nAverage amount of cases per state: {avgCases:,.0f}")      #print average using f-string