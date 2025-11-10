# Q1. Solid square of stars (n=5)
n = 5
for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()

# Q2. Right-angled triangle of stars (n=5)
n = 5
for i in range(1, n+1):
    for j in range(i):
        print("*", end=" ")
    print()

# Q3. Inverted right-angled triangle (n=5)
n = 5
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

# ... and so on until Q60
