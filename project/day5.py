# n=7
# #  
# for i in range(n):
#     for j in range(n):.
#     if i==o or j==0 or i==6 or j==6:
#             print("*",end=' ')
#     else:
#             print("",end=' ')
#     print()


# for i in range():
#        for j in in range():
#               if :
#                 print()
#               else:
#                  print()
# print()


# list=input("enter the list")

# target=input("enter the target number in list")
# for i in range(0,5):
#     for j in range(i):
        
# n = 7
# for i in range(n):
#     for j in range(n):
#         if (i == 0 or i == n-1) and (j > 1 and j < n-2):
#             print("*", end=" ")
#         elif (j == 0 or j == n-1) and (i > 1 and i < n-2):
#             print("*", end=" ")
#         elif (i == 1 or i == n-2) and (j == 1 or j == n-2):
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()



n = 5
num = 1
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="  ")
    for j in range(1, i + 1):
        print(num * num, end=" ")
        num += 1
    print()