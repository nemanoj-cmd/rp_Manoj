"""
Filename:           triangleManoj.py
Coded By:           Neha Manoj
Date Submitted:     11/30/26
Description:        Calculate the area of a right triangle

"""

base = float(input("Enter the base: "))
height = float(input("Enter the height: "))
area = round((0.5*base*height), 3)

print("The area of the triangle is " + str(area) + " units squared")