# class c3:
#     data=90
#     def m1(self,a):
#         self.a=a
#         print("i am m1")
# obj1=c3()
# del obj1


# #destractor

# class c4:
#     data=900
#     def m1(self):
#         print(c4.data)
# obj=c4()
# obj.m1()




# #how to count fact.in the program  
# def count(func):
#     global count1
#     count1=0
#     def wrapper(n):
#         global count1
#         count1+=1
#         return func(n)
#     return wrapper

# @count
# def fact(n):
#     if n<=0:
#         return 1
#     return n*fact(n-1)
# print(fact(5))
# print(fact(2))
# print(fact(6))


# class c1:
#     data=90
#     def m1(self):
#         print("i am m1 method") 
# obj1=c1()
# obj1.m1()   


# import random
# class bank:
#     def __init__(self,customer_name,balance):
#         self.customer_name=customer_name
#         self.balance=balance
#         self.balance=5000
#     def withdraw(self,amount):
#         if amount>self.balance:
#             print("insufficient balance")
#         else:
#             self.balance-=amount
#             print("withdrawn amount:",amount)
#             print("remaining balance:",self.balance)
#     account_number=random.randint(1000000000,9999999999)
    


"create a inventory managment system using oops concepts"
# class shop:
#     def __init__(self):
#         self.product_name = []
#         self.quantity= []
#         self.price=[]
#         self.total=[]
#     def buy(self,p_name,qty,price):
#         self.product_name.append(p_name)
#         self.quantity.append(qty)
#         self.price.append(price)
#         self.total.append(qty*price)
#         self.data=dict(zip(self.product_name ,self.quantity))
#         self.data1=dict(zip(self.data,self.total))
#     def display_record(self):
#         print(self.data1)
# mahindra_serivce=shop() 
# while True:
#         product=input("enter the product name:")
#         quantity=int(input("enter the quantity:"))
#         price=int(input("enter the price:"))
#         mahindra_serivce.buy(product,quantity,price) 
#         # mahindra_serivce.sell(product,quantity-1,price) 
#         # mahindra_serivce.price(product,quantity,price)
#         choice=input("press Y to enter more products or press N to stop:")

#         if choice=='N' or choice=='n':
#             break
# mahindra_serivce.buy(product,quantity,price)
# mahindra_serivce.display_record()




"""multilevel  inhertance"""
# class c1:
#      data=90
# class c2:
     
#      print("i am c2 class")


# """multiple inhertance"""
# class c1():
#      def m1(self):
#       print("i am c1 ")
# class c2():
#      def m2(self):
#       print("i am c2 ")
# class c3():
#      def m3(self):
#       print("i am c3 ")

# obj=c3()
# obj.m2()



# """up inhertance"""
# class c1():
#      def m1(self):
#       data=90
#       print("i am c1 ",data) 
# class c2():
#      def m2(self):
#       print("i am c2 ") 
# class c3(c1,c2):
#      def __init__(self):
#        print("i am c3 ")
#        super().m1()
#        c2.m2(self)
# obj=c3()


# """  """
"""method overloading"""
# class c1
# :
     
"""method overriding=impossible to possibe"""
class c1:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def ____(self,other):
        n1=self.a  other b                                                  other.a
        n2=self.b other.b
        return  n1 , n2
obj= c1(2,3)
obj1= c1(7,9)
print(obj + obj1)