
# 1.Create a Product class and store the details of one product.
# Input
# iPhone
# 80000
# Output
# Product = iPhone
# Price = 80000

# class Product:
#     def __init__(self,pro,pri):
#      self.product=pro
#      self.price=pri
# p=Product("iphone",80000) 
# print(p.product,p.price)    

# 2.Create 3 separate product objects for:
# iPhone
# Laptop
# Watch
# Print all product details.
# Output
# Product1 Details
# Product2 Details
# Product3 Details
# class Product:
#     def __init__(self,pro):
#         self.product=pro
# p1=Product("laptop")
# p2=Product("watch")
# p3=Product("iphone")        
# print(p1.product)
# print(p2.product)
# print(p3.product)        

# 3.Create a method called display() inside the Product class.
# The method should print:
# Product Name
# Price
# Input
# Laptop
# 65000
# Output
# Product Name = Laptop
# Price = 65000
# class Product:
#     def __init__(self,pro,pri):
#         self.product=pro
#         self.price=pri
#     def display(self):
#       print(self.product)
#       print(self.price)
# p=Product("laptop","65000")
# p.display()      

# 4.Create a method to calculate discounted price.
# Formula
# Discounted Price = Original Price - Discount Amount
# Input
# Price = 50000
# Discount = 10%
# Output
# Discounted Price = 45000
# class Product:
#     def __init__(self,pri):
#         self.price=pri
#     def discount(self,dis):
#         discounted=self.price -(self.price*dis//100) 
#         print(discounted) 
# p=Product(50000)
# print(p.price)
# p.discount(10)     

# 5.If stock is greater than 0:
# Print:
# In Stock
# Otherwise print:
# Out of Stock
# Input
# Stock = 5
# Output
# In Stock
# class Product:
#     def __init__(self,coun):
#         self.count=coun
#     def stock(self,coun):
#         if coun>0:
#             print("in stock")
#         else:
#             print("out of stock")
# p=Product(5)
# p.stock(-1)           

#    6.Create a Restaurant class and store one restaurant's details.
# Input
# Pizza Hut
# 4.5
# Output
# Restaurant = Pizza Hut
# Rating = 4.5  
# class Restaurant:
#     def __init__(self,rname,rate):
#         self.name=rname
#         self.rating=rate
# r=Restaurant("pizzahut",4.5)
# print(r.name,r.rating)        

# 7.Create a method to calculate total bill amount.
# Input
# Burger = 120
# Pizza = 300
# Output
# Total Bill = 420

# class Bill:
#     def __init__(self,pro,pri):
#         self.product=pro
#         self.price=pri
# p1=Bill("burger",120)
# p2=Bill("pizza",300)        
# amount=p1.price+p2.price

# print("Total_bill",amount)


# 8.Create a method to check delivery eligibility.
# Input
# Order Amount = 650
# Output
# Free Delivery Available
# class Order:
#     def __init__(self,amount):
#         self.price=amount
#         if self.price>500:
#             print("free delivery")
#         else:
#             print("pay delivery")
# o=Order(410)            

# 9.Create a BankAccount class and store Rahul's account details.
# Input
# Rahul
# 5000
# Output
# Account Holder = Rahul
# Balance = 5000
# class BankAccount:
#     def __init__(self,n,b):
#         self.name=n
#         self.balance=b
# b0=BankAccount("rahul",5000)        
# print("account holder:",b0.name) 
# print("balance:",b0.balance)     

#   10.The method should add deposited amount to current balance.
# Input
# Current Balance = 5000
# Deposit Amount = 2000
# Output
# Updated Balance = 7000         
# class Balance:
#     def __init__(self,c,d):
#         self.current=c
#         self.deposit=d
# b=Balance(5000,2000)
# updated=b.current+b.deposit
# print(updated)        

# 11.The method should subtract withdrawal amount from balance.
# Input
# Balance = 7000
# Withdraw Amount = 3000
# Output
# Remaining Balance = 4000
# class Balance:
#     def __init__(self,c,w):
#         self.current=c
#         self.withdraw=w
# b=Balance(7000,3000)
# remaining=b.current-b.withdraw
# print(remaining)      

# 12. Check Insufficient Balance
# If withdrawal amount is greater than balance,
# print:
# Insufficient Balance
# Input
# Balance = 2000
# Withdraw Amount = 5000
# Output
# Insufficient Balance
# class Balance:
#     def __init__(self,b,w):
#         self.balance=b
#         self.withdraw=w
# b1=Balance(7000,5000)
# if b1.withdraw>b1.balance:
#     print("insufficient balance")
# else:
#     print("sufficient")    

# 13.Create a Student class and store one student's details.
# Input
# Arun
# 85
# Output
# Name = Arun
# Mark = 85
# class student:
#     def __init__(self,name,mark):
#         self.names=name
#         self.marks=mark
# s=student("arun",85)
# print("name:",s.names)
# print("marks:",s.marks)    


# 14.Create a method to calculate grade based on marks.
# Conditions
# 90 and above → Grade A
# 75 to 89 → Grade B
# Below 75 → Grade C
# Input
# 92
# Output
# Grade A
# class Marks:
#     def __init__(self,mar):
#         self.marks=mar
# m=Marks(70)
# if m.marks>90:
#     print("grade A")
# elif m.marks>=89:
#     print("grade B") 
# else:
#     print("grade C")

# 15.If mark is below 40:
# Print:
# Fail
# Otherwise print:
# Pass
# Input
# 35
# Output
# Fail
# class Marks:
#     def __init__(self,mar):
#         self.marks=mar
# m=Marks(35) 
# if m.marks>40:
#     print("pass")
# else:
#     print("fail")    

#  16.Create a Movie class and store movie details.
# Input
# Leo
# 250
# Output
# Movie = Leo
# Ticket Price = 250   
# class Movie:
#     def __init__(self,mname,pri):
#         self.movie=mname
#         self.price=pri
# m=Movie("leo",250)
# print("movie:",m.movie)
# print("price:",m.price)  

# 17.Create a method to calculate total booking amount.
# Formula
# Total Amount = Ticket Price × Number of Seats
# Input
# Ticket Price = 250
# Seats = 3
# Output
# Total = 750    
# class Booking:
#     def __init__(self,pri,seat):
#         self.price=pri
#         self.seats=seat
# b=Booking(250,3)
# Total=b.price*b.seats
# print(Total)  

#   18.If available seats are 0:
# Print:
# House Full
# Otherwise print:
# Seats Available
# Input
# Available Seats = 0
# Output
# House Full  
# class Avail:
#     def __init__(self,seat):
#          self.seats=seat
# a=Avail(0)
# if a.seats>0:
#      print("available")
# else:
#      print("housefull")     

#  19.Create an Employee class and store employee details.
# Input
# Kumar
# 35000
# Output
# Employee = Kumar
# Salary = 35000  
# class Employee:
#     def __init__(self,name,sal):
#         self.names=name
#         self.salary=sal
# m=Employee("kumar",35000)
# print("name:",m.names)
# print("salary:",m.salary)  

# 20.Create a method to calculate employee bonus.
# Formula
# Bonus = Salary × Bonus Percentage / 100
# Input
# Salary = 40000
# Bonus Percentage = 10
# Output
# Bonus = 4000
# class Employee:
#     def __init__(self,sal,bonp):
#         self.salary=sal
#         self.bonuspercent=bonp
# e=Employee(40000,10)
# Percent=e.salary*e.bonuspercent//100
# print(Percent)        

# 21.Create a method to calculate annual salary.
# Formula
# Annual Salary = Monthly Salary × 12
# Input
# Monthly Salary = 50000
# Output
# Annual Salary = 600000
# class Salary:
#     def __init__(self,sal):
#         self.salary=sal
# s=Salary(50000)
# AnnualSalary=s.salary*12
# print(AnnualSalary)        