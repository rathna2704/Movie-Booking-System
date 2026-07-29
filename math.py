
# 1. Calculate Total Marks
# A school wants to calculate the total marks of a student.
# Input
# Python = 85
# Java = 90
# SQL = 80
# Output
# Total Marks = 255
# import math
# python = 85
# Java = 90
# SQL = 80
# total=math.fsum([python,Java,SQL])
# print("total:",total)

# 2. Calculate Average Marks
# Find the average marks of all subjects.
# Output
# Average Marks = 85
# import statistics
# python = 85
# Java = 90
# SQL = 80
# avg=statistics.mean([python,Java,SQL])
# print("avg:",avg)
# 3. Find Highest Scoring Subject
# Display the highest mark obtained.
# Output
# Highest Mark = 90
# marks=[85,90,80]
# high=max(marks)
# print(high)

# 4. Find Lowest Scoring Subject
# Display the lowest mark obtained.
# Output
# Lowest Mark = 80
# marks=[85,90,80]
# low=min(marks)
# print(low)

# 5. Calculate Student Grade
# Conditions
# Average ≥ 90 → Grade A
# Average ≥ 75 → Grade B
# Otherwise → Grade C
# Output
# Grade B
# import statistics as s
# tam=int(input("enter:"))
# eng=int(input("enter:"))
# math=int(input("enter:"))
# sci=int(input("enter:"))
# soc=int(input("enter:"))
# avg=s.mean([tam,eng,math,sci,soc])
# print(avg)
# if avg>=90:
#     print("grade a")
# elif avg>=75:
#     print("grade b")
# else:
#     print("grade c") 

# 6. Display Complete Student Report
# Output
# Student Performance Report Generated

# import statistics as s
# tam=int(input("enter tam:"))
# eng=int(input("enter eng:"))
# math=int(input("enter math:"))
# sci=int(input("enter sci:"))
# soc=int(input("enter soc:"))
# avg=s.mean([tam,eng,math,sci,soc])
# print(avg)         

# 1. Calculate Total Sales
# A shop owner wants to know the total sales for a week.
# Input
# 10000
# 12000
# 9000
# 15000
# 11000
# Output
# Total Sales = 57000
# import math as m
# inp=[10000,12000,9000,15000,11000]
# total=m.fsum(inp)
# print("total",total)

# 2. Find Best Sales Day
# Output
# Highest Sales = 15000
# inp=[10000,12000,9000,15000,11000]
# high=max(inp)
# print("best sales",high)

# 3. Find Lowest Sales Day
# Output
# Lowest Sales = 9000
# inp=[10000,12000,9000,15000,11000]
# low=min(inp)
# print("low sales",low)

# 4. Calculate Average Daily Sales
# Output
# Average Sales = 11400
# import statistics as s
# inp=[10000,12000,9000,15000,11000]
# avg=s.mean(inp)
# print("avg",avg)

# 5. Check Bonus Eligibility
# Condition
# Average Sales > 10000
# Output
# Bonus Eligible
# import statistics as s
# inp=[10000,12000,9000,15000,11000]
# avg=s.mean(inp)
# print("avg",avg)
# if avg>10000:
#     print("bonus eligible")

# 6. Generate Weekly Sales Report
# Output
# Weekly Sales Analysis Completed
# week1=int(input("week1"))
# week2=int(input("week2"))
# if week1>week2:
#     print("week1 has more sales")
# else:
#     print("week2 better sales")
# print("weekly sales analysis completed")       
# 
#  1. Calculate Average Patient Age
# Input
# 18
# 25
# 40
# 35
# 52
# Output
# Average Age = 34
# import statistics as s
# inp=[18,25,40,35,52]
# avg=s.mean(inp)
# print(avg)

# 2. Find Youngest Patient
# Output
# Youngest Age = 18
# inp=[18,25,40,35,52]
# for i in inp:
#     if i<=18:
#         print("youngest:",i)

# 3. Find Oldest Patient
# Output
# Oldest Age = 52
# inp = [18, 25, 40, 35, 52]

# old = inp[0]      

# for i in inp:
#     if i > old:
#         old = i

# print(old)


# 4. Calculate Total Patients Treated
# Output
# Total Patients = 5
# inp = [18, 25, 40, 35, 52]
# count=0
# for i in inp:
#     count+=1
# print(count)    

# 5. Generate Hospital Report
# Output
# Patient Analysis Completed
# age=int(input("enter age"))
# if age>30:
#     print("checkup required")
# print("analysis completed")    

# 1. Calculate Total Salary Expense
# Input
# 25000
# 30000
# 45000
# 50000
# Output
# Total Salary = 150000
# import math as m
# inp=[25000,30000,45000,50000]
# tot=m.fsum(inp)
# print(tot)

# 2. Find Highest Salary
# Output
# Highest Salary = 50000
# inp=[25000,30000,45000,50000]
# print(max(inp))

# 3. Find Lowest Salary
# Output
# Lowest Salary = 25000
# inp=[25000,30000,45000,50000]
# print(min(inp))

# 4. Calculate Average Salary
# Output
# Average Salary = 37500
# import statistics as s
# inp=[25000,30000,45000,50000]
# avg=s.mean(inp)
# print(avg)

# 5. Find Salary Difference
# Display the difference between the highest and lowest salaries.
# Output
# Salary Difference = 25000

# inp=[25000,30000,45000,50000]
# range_value = max(inp) - min(inp)
# print(range_value)

# 6. Generate Payroll Analysis
# Output
# Payroll Report Generated
# employee = "Rahul"
# salary = 50000
# bonus = 5000

# print("Employee:", employee)
# print("Salary:", salary)
# print("Bonus:", bonus)
# print("Total Salary:", salary + bonus)
# print("Payroll Report Generated")

# 1. Find Most Expensive Product
# Input
# 1200
# 5500
# 3000
# 999
# Output
# Most Expensive Product = 5500
# inp=[1200,5500,3000,999]
# exp=max(inp)
# print(exp)

# 2. Find Cheapest Product
# Output
# Cheapest Product = 999
# inp=[1200,5500,3000,999]
# cheap=min(inp)
# print(cheap)

# 3. Calculate Average Product Price
# Output
# Average Price Displayed
# import statistics as s
# inp=[1200,5500,3000,999]
# print(s.mean(inp))

# 4. Calculate Total Inventory Value
# Formula
# Price × Quantity
# Output
# Inventory Value Calculated
# price=int(input("enter price:"))
# quantity=int(input("enter quantity:"))
# total=price*quantity
# print(total)
# 5. Generate Product Analysis Report
# Output
# Product Analysis Completed
# pro=input("enter pro:")
# price=int(input("enter price:"))
# quantity=int(input("enter quantity:"))
# total=price*quantity
# print(total,"pro analysis completed")

# 1. Find Highest Temperature
# Input
# 32
# 35
# 30
# 38
# 36
# Output
# Highest Temperature = 38°C
# inp=[32,35,30,38,36]
# print(max(inp))

# 2. Find Lowest Temperature
# Output
# Lowest Temperature = 30°C
# inp=[32,35,30,38,36]
# print(min(inp))

# 3. Calculate Average Temperature
# Output
# Average Temperature Displayed
# import statistics as s
# inp=[32,35,30,38,36]
# avg=s.mean(inp)
# print(avg)

# 4. Find Temperature Difference
# Output
# Temperature Difference = 8°C
# import math as m
# ta=int(input("enter a:"))
# tb=int(input("enter b:"))
# diff=ta-tb
# print(diff)

# 5. Generate Weather Report
# Output
# # Weekly Weather Analysis Completed
# ta=int(input("enter a:"))
# tb=int(input("enter b:"))
# diff=ta-tb
# print(diff,"weather analysis completed")