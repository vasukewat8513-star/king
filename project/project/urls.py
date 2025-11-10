# A simple program to print a hollow rectangle using only loops and conditional statements

rows = 5
cols = 10

for i in range(rows):
    for j in range(cols):
        if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
            print("*", end="")
        else:
           
            print(" ", end="")
    
    print()