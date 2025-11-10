  

#squre hollow
n = 5   

for i in range(n):
    for j in range(n):
        if True:   
            print("*", end=" ")
    print()







#right angled triangle of stars
# n = 5   
# for i in range(1, n + 1):      
#     for j in range(1, n + 1):  
#         if j <= i:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()




#invered right angled triangle of star
# n = 5   
# for i in range(n, 0, -1):
#     for j in range(1, n + 1):
#         if j <= i:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()





# #left angled trigle
# n = 5
# for i in range(1, n + 1):
#     print('* ' * i)





# #inverse left angled trigle
# n = 5
# for i in range(n, 0, -1):
#     print('* ' * i)








# #invereted pyramid
# n = 5
# for i in range(n, 0, -1):
#     for j in range(1, i+1):
#         print("*", end=" ")
#     print()





#diamound star 
n = 5
for i in range(1, n+1):
    for j in range(1, i+1):
        print("*", end=" ")
    print()
for i in range(n-1, 0, -1):
    for j in range(1, i+1):
        print("*", end=" ")
    print()







#hollow square
n = 5   
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()



 




#hollow right angled triangle
n = 5   
for i in range(1, n + 1):
    for j in range(1, i + 1):
        if j == 1 or j == i or i == n:   
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()











#pyramid 
    n = 5
for i in range(n):
    # Print leading spaces
    for j in range(n - i - 1):
        print(" ", end=" ")
    # Print stars
    for k in range(2 * i + 1):
        print("*", end=" ")
    print()









#hollow inverted right angled triangle
n = 5
for i in range(n, 0, -1):          
    for j in range(1, i + 1):      
        if i == n or j == 1 or j == i:
            print("*", end="")    
        else:
            print(" ", end="")     
    print()










#hollow pyramid
n = 5  
for i in range(1, n + 1): 
    for j in range(1, 2 * n):  
        if j == n - i + 1 or j == n + i - 1 or i == n:
            print("*", end="")
        elif j > n - i + 1 and j < n + i - 1:
            print(" ", end="")
        else:
            print(" ", end="")
    print()






#half diomund 
n = 5
for i in range(1, n + 1):
    print("* " * i)
for i in range(n - 1, 0, -1):
    print("* " * i)





#right angle trigle
n = 5

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()






#floyd trigle
n = 5
num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()






#right anlged triangle with same number 
n = 5   
for i in range(1, n + 1):
    for j in range(1, i + 1):
        if True:   
            print(i, end=" ")
        else:
            print(" ", end="")
    print()






#alphabat c pattern
rows = 6
cols = 6
for i in range(rows):
    for j in range(cols):
        if (i == 0 and j > 0) or (i == rows - 1 and j > 0) or (j == 0 and i > 0 and i < rows - 1):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()








# floyd triangle reverse aligned
n = 5
num = n * (n + 1) // 2
for i in range(n, 0, -1):
    for j in range(i):
        print(num, end=" ")
        num -= 1
    print()







#Butterfly pattern
n = 5
for i in range(1, n):
    for j in range(1, i + 1):
        print("*", end="")
    for j in range(2 * (n - i)):
        print(" ", end="")
    for j in range(1, i + 1):
        print("*", end="")
    print()
for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print("*", end="")
    for j in range(2 * (n - i)):
        print(" ", end="")
    for j in range(1, i + 1):
        print("*", end="")
    print()






#zin-zag star pattern

# n = 9
# for i in range(1, 4):  
#     for j in range(1, n + 1):
#         if   :
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()






#cross diogonal rectangle pattern

n = 7
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == 1 or i == n or j == 1 or j == n or i == j or j == n - i + 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()






# sandglass star pattern
n = 5
for i in range(n, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print("*", end="")
    print()
for i in range(2, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print("*", end="")
    print()





# half diamond pattern
    n = 5
for i in range(1, n + 1):
    for j in range(i):
        print("*", end="")
    print()
for i in range(n - 1, 0, -1):
    for j in range(i):
        print("*", end="")
    print()






# hollow diamond star pattern
n = 5
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for k in range(1, 2 * i):
        if k == 1 or k == 2 * i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
for i in range(n - 1, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    for k in range(1, 2 * i):
        if k == 1 or k == 2 * i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()






#floyd trigle
n = 5
num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()






#print 0-1 triangle
n = 5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        if (i + j) % 2 == 0:
            print("1", end=" ")
        else:
            print("0", end=" ")
    print()







#diamond with number increasing
    n = 5
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for k in range(1, i + 1):
        print(i, end=" ")
    print()






#pascal triangle
n = 5
for i in range(n):
    for j in range(n - i + 1):
        print(" ", end="")
    num = 1
    for j in range(i + 1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)
    print()






#continuous number trigle
    n = 5
num = 1
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(num, end=" ")
        num += 1
    print()






# hollow square with diagonal
    n = 7
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == 1 or i == n or j == 1 or j == n or i == j or i + j == n + 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()






#floyd triangle
n = 5
num = 1
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(num, end=" ")
        num += 1
    print()







#hollow inversed right angled triangle
n = 5
for i in range(n, 0, -1):
    for j in range(1, i + 1):
        if j == 1 or j == i or i == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()






#plus pattern
n = 7
mid = n // 2 + 1
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == mid or j == mid:
            print("*", end="")
        else:
            print(" ", end="")
    print()






# x pattern
n = 7
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if j == i or j == n - i + 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()







# hollow inverse pyramid
n = 5
for i in range(n, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(1, 2 * i):
        if j == 1 or j == 2 * i - 1 or i == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()






#hollow pyramid
n = 5
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(1, 2 * i):
        if j == 1 or j == 2 * i - 1 or i == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()







#hollow star
n = 5
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(1, 2 * i):
        if j == 1 or j == 2 * i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
for i in range(n - 1, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(1, 2 * i):
        if j == 1 or j == 2 * i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()








#diamond star pattern
    n = 5
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        print("*", end="")
    print()
for i in range(n - 1, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        print("*", end="")
    print()







#half diamond
    n = 5
for i in range(1, n + 1):
    for j in range(i):
        print("*", end="")
    print()
for i in range(n - 1, 0, -1):
    for j in range(i):
        print("*", end="")
    print()




#circle 
n = 7
for i in range(n):
    for j in range(n):
        if (i == 0 or i == n-1) and (j > 1 and j < n-2):
            print("*", end=" ")
        elif (j == 0 or j == n-1) and (i > 1 and i < n-2):
            print("*", end=" ")
        elif (i == 1 or i == n-2) and (j == 1 or j == n-2):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()




   
#right aligned triangle with square
n = 5
num = 1
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="  ")
    for j in range(1, i + 1):
        print(num * num, end=" ")
        num += 1
    print()


       


#arrow pointing upwards

n = 5
for i in range(n):
    for j in range(n - i - 1):
        print(" ", end="")
    for j in range(2 * i + 1):
        print("*", end="")
    print()
for i in range(n):
    for j in range(n - 1):
        print(" ", end="")
    print("*")







#binary pyramid of row number
n = 5
for i in range(1, n + 1):
    binary = bin(i)[2:]   # convert to binary string
    print(binary)








n = 5
for i in range(n, 0, -1):
    for j in range(1, i + 1):
        if i+j == 4  or j == i or i == n or i==j :
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()






#checkborad 1/0
n = 6
for i in range(n):
    for j in range(n):
        if (i + j) % 2 == 0:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()




n = 5
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1 or i == j:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()





n = 5
num = 1
for i in range(1, n+1):
    print("  ",end=' ')
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()





#concentric
n = 5
for i in range(n):
    for j in range(n):
        num = min(i, j, n-1-i, n-1-j) + 1
        print(num, end=' ')
    print()





#rhombus with number
n = 5
for i in range(n):
    print(' ' * (i+1), end='')
    for j in range(n):
        print(i+1,end=' ')
    print()
 




#numeric diamond repeating number
n = 5
for i in range(1, n+1):
    print(' ' * (n-i), end='')
    print((str(i) + ' ') * (2*i-1))
for i in range(n-1, 0, -1):
    print(' ' * (n-i), end='')
    print((str(i) + ' ') * (2*i-1))









#wave pattern
n = 6
for i in range(3):
    for j in range(n * 2 - 1):
        if (i + j) % 4 == 0 or (j - i) % 4 == 0:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()








#snake number
    n = 5
count = 1
for i in range(n):
    if i % 2 == 0:
        for j in range(n):
            print(count, end=" ")
            count += 1
    else:
        temp_count = count + n - 1
        for j in range(n):
            print(temp_count, end=" ")
            temp_count -= 1
        count += n
    print()







#right aligned trigle with square
    n = 5
for i in range(1, n + 1):
    for j in range(n - i):
        print("  ", end="") # Two spaces for alignment
    for k in range(1, i + 1):
        print(k * k, end=" ")
    print()





#pyramid 
    n = 5
for i in range(n):
    # Print leading spaces
    for j in range(n - i - 1):
        print(" ", end=" ")
    # Print stars
    for k in range(2 * i + 1):
        print("*", end=" ")
    print()







