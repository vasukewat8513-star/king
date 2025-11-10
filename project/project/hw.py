#function for check non reapeting charter and largesct number
data='abcckfjkff'
new=[]
a=''
a=a+data[0]
for i in range(len(data)):
        if ord(data[i])-1==ord(data[i-1]):
            a+=data[i]
        else:
             new.append(a)
             a=data[i]
new.append(a)
print(new)



#sum
def sum_num(n):
      if n==0:
       return 0
      if n>99:
          global a
          n//100
      elif n>9:
        n//10
       