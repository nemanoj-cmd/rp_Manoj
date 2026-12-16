"""
Filename:           Manoj_particles.py
Coded By:           Neha Manoj
Date Submitted:     12/13/26
Description:        using the dictionary. return the particles that 
                    are most likely and least likely to be observed
"""

particles = {"neutron": 0.55, "proton": 0.21, 
            "meson": 0.03, "muon": 0.07, 
            "neutrino": 0.14}               #create dictionary

max = max(particles.values()) #assign max and min values to values in the dictionary
min = min(particles.values())

for x, y in particles.items(): #interesting for loop! x represents key and y represents value in the dictionary
    if y == max:
        print("The most likely particle to be observed is: ", x) #x key is printed if y value matches max
    elif y == min:
        print("The least likely particle to be observed is: ", x) #x key is printed if y value matches min