"""
Filename:           averageManoj.py
Coded By:           Neha Manoj
Date Submitted:     11/30/26
Description:        Calculate the average of tests scores

"""

count = int(input("Please enter the amount of tests you are entering: ")) #Prompts the user for the amount of tests that will be entered

sum = 0     #initializes the sum as 0
i = 0       #initializes the i (for count) as 0

while i < count:                                    #Creates a while loop to increment i to match the count
    sum += int(input("Please enter your grade: "))  #Prompts the user to input a grade while the cuont is less
    i += 1

average = round(sum/count)                          #calculates the average and rounds to the nearest integer
print("The average is " + str(average))             #The result is printed in a readable way
