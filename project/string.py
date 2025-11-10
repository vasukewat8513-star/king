# data="welcome to jit"
# print(data.capitalize())
# print(data.find('e'))
# print(data.index('w'))   
# print(data.replace('jit','iti'))  #replace the word 
# print(data.join(" iti bandu"))  #join the word in abc
# print(data.1just(10,'&'))  
# print(data.strip(' ')) #remove the space


# data1='my collage name is jit jit'
# # print(data.__reduce__())
# words='  '
# for i in data1.split():
#     if i not in data1:
#         print()
    
# s='welocome to iuyt'
# data='' 
# count=0
# itr=len(s.split())
# for i in s.split():
#     for j in s.split():
#       if i==j and i not in data:
#         count+=1
#         break 
#         if count==1:
#          print(data)





# s='welcome to to my my iti iti'
# data='   '
# count=0
# for i in s.split():
#       count=0
#       if i==j and i not in data:

         



# data ='alpha beta gama alpha beta alpha gama '
# new=data.split()
# duplicate={}
# for i in new:
#    c=new.count(i)
#    if c>=2:
#         duplicate[i]=c
# print(duplicate)
         

 
# data=[1,3]
# data[3]=90
# print(data)
    


# def myappend(data,mydlist):
#     print(mydlist+data)

# value=[123]
# a=[90]
# myappend(a,value) 



# def remove_element(lst, target):
#     new_list = []
#     for item in lst:
#         if item != target:
#             new_list.append(item)
#     return new_list

# # Example usage
# original = [1, 2, 3, 4, 5]
# updated = remove_element(original, 3)
# print(updated)  # Output: [1, 2, 4, 5]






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




# 16-09-25
# data=[i for i in  range(1,5)]
# print(data)

# data=[a+x+a for x in range(1,5)]
# print(data)
# a='*'+'*'
# print(data)



# data=['abc','def','xyz']
# list=[]
# for i in range():
#     for j in range():
#         print("data")
# print()




# data=['abc','def','xyz']
# for i in reversed(data):
#     print(i[::-1],end=' ')


# data=[[1, 2], [3, 4], [5, 6]]
# print(len(list_of_lists))  

n=[]
data=[1,2],[3,5]
newlist=[]
for i in range(len(data)):
    for j in range(len(data)):
        if i==0:
            n.append(data[j])
            print(n)
            n.clear()
        elif i==1 and j==0:
            n.append(data[i-1])
            n.append(data[i])
            print(n)
            n.clear()