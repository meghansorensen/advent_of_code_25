# Day 1 Historian Hysteria
# Find the total distance between the left and right list and submit the total

# Test Example
# L68
# L30
# R48-
# L5
# R60
# L55-
# L1
# L99-
# R14
# L82
# Would come back with 3

# Test Example 2 test_input_2
# R21 - 71
# L37 - 34
# L12 - 22
# R13 - 35
# L5 - 30
# L32 - 98
# L25 - 73
# L42 - 31
# L23 - 8
# L32 - 76
# R30 - 6
# L19 - 87
# L32 - 55
# L45 - 10
# L2 - 8
# R3 - 11
# L13 - 98
# L45 - 53
# L35 - 18
# L21 - 97
# R27 - 24
# L27 - 97
# L29 - 68
# R34 - 2
# R11 - 13
# R204 - 17
# L17 - 1
# Would come back with 0

# Open file and pull data
with open('./input.txt', 'r') as file: 
    total_hits = 0
    point = 50

    for line in file:
        # Find out if first letter is L or R
        direction = line[0][0]

        # If L, subtract 
        if direction == "L":
            point = point - int(line[1:])
        # If R, add
        else:
            point = point + int(line[1:])
            
        # If negative or > 100, get the remainder when dividing by 100
        if point < 0 or point > 100:
            point = point % 100

        # If point = 0, add one to the total_hits
        if point in (0, 100):
            total_hits += 1

print("total Hits: ", total_hits)   

