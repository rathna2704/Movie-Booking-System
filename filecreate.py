
# 1. Student.csv 
# RollNo,Name,Age,Department,Marks
# 101,Arun,20,CSE,85
# 102,Ram,21,ECE,92
# 103,Priya,20,IT,78
# 104,Kishore,22,CSE,88
# 105,Anu,21,ECE,95


# import csv
# file=open ("student.csv","w")
# writer=csv.writer(file)
# writer.writerows([ ["RollNo","Name","Age","Department","Marks"],
#  ["101","Arun","20","CSE","85"],
#  ["102","Ram","21","ECE","92"],
#  ["103","Priya","20","IT","78"],
#  ["104","Kishore","22","CSE","88"],
#  ["105","Anu","21","ECE","95"]])


# Read all records.
# with open("student.csv","r",newline="")as file:
#     reader=csv.reader(file)
#     for row in reader:
#         print(row)


# Print first record.
# with open("student.csv","r",newline="")as file:
#  reader=list(csv.reader(file))
#  next(reader)
# # #  print(reader[2])


# Print last record.
# with open("student.csv","r",newline="")as file:
#  reader=list(csv.reader(file))
#  next(reader)
# # #  print(reader[10])


# Count students.
# import csv
# count=0
# with open("student.csv","r",newline="")as file:
#     reader=(csv.reader(file))
#     next(reader)
#     for row in reader:
#         if not row:
#             continue
#         count+=1
# print("total rows:",count)        
      
# Find highest marks.
# import csv
# highest = -1
# with open("student.csv", "r", newline="") as file:
#     reader = csv.reader(file)
#     next(reader)
#     for row in reader:
#         if not row:
#             continue

#         if int(row[4]) > highest:
#             highest = int(row[4])
#             student = row

# print(*student)

# Find lowest marks.
# import csv

# lowest = 100

# with open("student.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     next(reader)

#     for row in reader:
#         if not row:
#             continue

#         if int(row[4]) < lowest:
#             lowest = int(row[4])
#             student = row

# print(*student)

# Search student by RollNo.
# import csv

# roll = input("Enter Roll Number: ")

# with open("student.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     next(reader)

#     for row in reader:
#         if not row:
#             continue

#         if row[0] == roll:
#             print(*row)

# Search student by Name.
# import csv

# name = input("name: ")

# with open("student.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     next(reader)

#     for row in reader:
#         if not row:
# #             continue

# #         if row[1] == name:
# #             print(*row)

# # Display only CSE students.
# import csv

# with open("student.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     next(reader)

#     for row in reader:
#         if not row:
#             continue

#         if row[3] == "CSE":
#             print(*row)
# Calculate average marks
# import csv

# total = 0
# count = 0

# with open("student.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     next(reader)

#     for row in reader:
#         if not row:
#             continue

#         total += int(row[4])
#         count += 1

# print("Average Marks =", total / count) 


# 2. Employee.csv
# ID,Name,Department,Salary,Experience
# 1,Amit,HR,35000,2
# 2,Sara,IT,60000,5
# 3,Ravi,Finance,55000,4
# 4,Pooja,IT,72000,6
# 5,Kiran,Sales,40000,3

# import csv

# with open("Employee.csv", "w", newline="") as file:
#     writer = csv.writer(file)

#     writer.writerow(["ID", "Name", "Department", "Salary", "Experience"])

#     writer.writerow([1, "Amit", "HR", 35000, 2])
#     writer.writerow([2, "Sara", "IT", 60000, 5])
#     writer.writerow([3, "Ravi", "Finance", 55000, 4])
#     writer.writerow([4, "Pooja", "IT", 72000, 6])
#     writer.writerow([5, "Kiran", "Sales", 40000, 3])

# print("Employee.csv file created successfully.")

# Tasks
# Print employee names.
# import csv
# with open("Employee.csv","r",newline="")as file:
#     reader=csv.reader(file)

#     next(reader)
#     for row in reader:
#         if not row:
#             continue

#         print(row[1])

# Find highest salary.
# import csv
# highest=0
# with open("Employee.csv","r",newline="")as file:
#     reader=csv.reader(file)

#     next(reader)
#     for row in reader:
#         if not row:
#             continue
#         if  int(row[3])>highest:
#             emp= int(row[3])
#     print(emp)
# # # Find average salary.
# import csv

# total = 0
# count = 0

# with open("Employee.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     next(reader)

#     for row in reader:
#         if not row:
#             continue

#         total += int(row[3])
#         count += 1

# print("Average Salary =", total / count)

# Count IT employees.
# import csv
# count = 0

# with open("Employee.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     next(reader)

#     for row in reader:
#         if not row:
#             continue

#         if row[2]=="IT":
#             count+=1
#     print("IT employees:",count)        
    

# Search by department.
# import csv

# dept = input("Enter Department: ")

# with open("Employee.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     next(reader)

#     for row in reader:
#         if not row:
#             continue

#         if row[2] == dept:
#             print(*row)

# # Add a new employee.
# import csv

# id = input("Enter ID: ")
# name = input("Enter Name: ")
# dept = input("Enter Department: ")
# salary = input("Enter Salary: ")
# exp = input("Enter Experience: ")

# with open("Employee.csv", "a", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow([id, name, dept, salary, exp])

# print("Employee Added Successfully")


# # # Update salary.
# import csv

# records = []

# id = input("Enter Employee ID: ")
# new_salary = input("Enter New Salary: ")

# with open("Employee.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     for row in reader:
#         if row and row[0] == id:
#             row[3] = new_salary
#         records.append(row)

# with open("Employee.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerows(records)

# print("Salary Updated Successfully")

# # Delete an employee.
# import csv

# records = []

# id = input("Enter Employee ID: ")

# with open("Employee.csv", "r", newline="") as file:
#     reader = csv.reader(file)

#     for row in reader:
#         if row and row[0] != id:
#             records.append(row)

# with open("Employee.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerows(records)

# print("Employee Deleted Successfully")

# 3. Products.csv
# ID,Product,Category,Price,Stock
# 1,Laptop,Electronics,65000,20
# 2,Mouse,Accessories,500,150
# 3,Keyboard,Accessories,1200,80
# 4,Phone,Electronics,30000,45
# 5,Speaker,Audio,2500,35
# import csv
# with open("Products.csv","w",newline="")as file:
#     writer=csv.writer(file)
#     writer.writerows( [ ["ID","Product","Category","Price","Stock"],
# ["1","Laptop","Electronics","65000","20"],
# ["2","Mouse","Accessories","500","150"],
# ["3","Keyboard","Accessories","1200","80"],
# ["4","Phone","Electronics","30000","45"],
# ["5","Speaker","Audio","2500","35"]])



# Tasks
# Most expensive product.
# import csv
# expensive=0
# with open("Products.csv","r",newline="")as file:
#     reader=csv.reader(file)
#     next(reader)
#     for row in reader:
#         if int(row[3])>expensive:
#             expensive=int(row[3])
#             product=row
#     print(*product)        
# Cheapest product.
# import csv
# cheap=500
# with open("Products.csv","r",newline="")as file:
#     reader=csv.reader(file)
#     next(reader)
#     for row in reader:
#         if int(row[3])<=cheap:
#             cheap=int(row[3])
#             product=row
#     print(*product) 
# Out of stock products.
# import csv
# stock=20
# with open("Products.csv","r",newline="")as file:
#     reader=csv.reader(file)
#     next(reader)
#     for row in reader:
#         if int(row[4])<=20:
#             stock=int(row[4])
#             product=row
#     print(*product,"out of stock") 
# Products above ₹5000.
# import csv
# with open("Products.csv","r",newline="")as file:
#     reader=csv.reader(file)
#     next(reader)
#     for row in reader:
#         if int(row[3])>5000:
#            print(row)
# Total stock.
# import csv
# total=0
# with open("Products.csv","r",newline="")as file:
#     reader=csv.reader(file)
#     next(reader)
#     for row in reader:
#         if int(row[4])>total:
#             total+=1
#     print(total) 
# Add a product.
# import csv
# id=input("enter id:")
# product=input("enter pro:")
# category=input("enter cat:")
# price=input("enter pri:")
# stock=input("enter stk:")
# with open("Products.csv","a",newline="")as file:
#     writer=csv.writer(file)
#     writer.writerow([id,product,category,price,stock])
    
        
# Update stock.

# Delete a product.
