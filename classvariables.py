
# PROJECT 1 — BANKING SECURITY SYSTEM

# 1. Make Balance Variable Private
# Create:
# private double balance;
# Access balance only using getter.
# Input
# Balance = 5000
# Output
# Balance Accessed Using Getter
# class Bank:
#     def __init__(self,bal):
#         self.__balance=bal
#     def get__balance(self): 
#      return  self.__balance
# b=Bank(5000)
# print("balance accessed using getter:",b.get__balance())     

# 2. Update Balance Using Setter
# Create:
# setBalance()
# Input
# 10000
# Output
# Balance Updated Successfully
# class Bank:
#     def __init__(self,bal):
#         self.__balance=bal
#     def get__balance(self): 
#      return self.__balance
#     def set__balance(self,bal):
#        self.__balance=bal
       
# b=Bank(5000)
# b.set__balance(10000)
# print("balance updated successfully:")
# print("balance:",b.get__balance())

# 3. Prevent Negative Balance
# If balance is below 0:
# Invalid Balance
# Input
# -5000
# Output
# Invalid Balance
# class Bank:
#     def __init__(self,bal):
#         self.balance=bal
# b=Bank(-5000)
# if b.balance<0:
#     print("invalid balance")
# else:
#     print("success") 
# 
# 4. Secure Withdrawal System
# If withdraw amount exceeds balance:
# Insufficient Balance
# Input
# Balance = 4000
# Withdraw = 6000
# Output
# Insufficient Balance  

# class Bank:
#     def __init(self,bal):
#         self.__balance=bal
#     def withdraw(self,amount):
#         if amount>self.__balance:
#             print("insufficient balance",b.__balance)
#         else:
#             print("successfull transaction")  
# b=Bank(4000)
# b.withdraw(6000)              

