
# 1.Multiply Corresponding Numbers
# numbers1 = [10, 20, 30]
# numbers2 = [2, 3, 4]
# output: 20 60 120
# numbers1 = [10, 20, 30]
# numbers2 = [2, 3, 4]

# for i, j in zip(numbers1, numbers2):
#     print(i * j)

# 2.Compare Corresponding Values
# numbers1 = [10, 50, 30]
# numbers2 = [20, 40, 30]
# output:
# 20 is larger
# 50 is larger
# Both are equal

# numbers1 = [10, 50, 30]
# numbers2 = [20, 40, 30]

# for i, j in zip(numbers1, numbers2):
#     if i > j:
#         print(i, "is larger")
#     elif j > i:
#         print(j, "is larger")
#     else:
#         print("Both are equal")

# 3.Count Pairs Whose Sum Is Even
# numbers1 = [10, 15, 20, 25]
# # numbers2 = [2, 3, 5, 7]
# numbers1 = [10, 15, 20, 25]
# numbers2 = [2, 3, 5, 7]

# count = 0

# for i, j in zip(numbers1, numbers2):
#     if (i + j) % 2 == 0:
#         count += 1

# print(count)

# 4.Create a List of Pair Products
# numbers1 = [10, 20, 30]
# numbers2 = [2, 3, 4]

# numbers1 = [10, 20, 30]
# numbers2 = [2, 3, 4]

# result = []

# for i, j in zip(numbers1, numbers2):
#     result.append(i * j)

# print(result)


# 4.Pair IDs Generated with Names
# names = ["Ram", "Sam", "Arun", "Ravi"]
# Output
# [
#     (101, 'Ram'),
#     (102, 'Sam'),
#     (103, 'Ajay'),
#     (104, 'Ravi')
# ]
# names = ["Ram", "Sam", "Ajay", "Ravi"]

# ids = range(101, 105)

# result = list(zip(ids, names))

# print(result)


# 5.Calculate Total Price from Product, Price, and Quantity
# products = ["Laptop", "Mouse", "Keyboard"]
# prices = [50000, 500, 1500]
# quantities = [2, 3, 4]

# products = ["Laptop", "Mouse", "Keyboard"]
# prices = [50000, 500, 1500]
# quantities = [2, 3, 4]

# for p, price, qty in zip(products, prices, quantities):
#     total = price * qty
#     print(p, total)


# 6.Print Available Products Using Stock
# products = ["Laptop", "Mouse", "Keyboard"]
# prices = [50000, 500, 1500]
# stocks = [10, 0, 5]

# products = ["Laptop", "Mouse", "Keyboard"]
# prices = [50000, 500, 1500]
# quantities = [2, 3, 4]

# for p, price, qty in zip(products, prices, quantities):
#     total = price * qty
#     print(p, total)


# 7.Create Dictionaries from Three Related Lists as Nested Values
# names = ["Ram", "Sam", "Arun"]
# marks = [80, 70, 95]
# grades = ["A", "B", "A+"]

# products = ["Laptop", "Mouse", "Keyboard"]
# prices = [50000, 500, 1500]
# stocks = [10, 0, 5]

# for p, price, stock in zip(products, prices, stocks):
#     if stock > 0:
#         print(p, price)

# 8.Separate Products and Prices
# data = [
#     ("Laptop", 50000),
#     ("Mouse", 500),
#     ("Keyboard", 1500)
# ]
# Output:
# ('Laptop', 'Mouse', 'Keyboard')
# (50000, 500, 1500)

# names = ["Ram", "Sam", "Arun"]
# marks = [80, 70, 95]
# grades = ["A", "B", "A+"]

# result = {}

# for n, m, g in zip(names, marks, grades):
#     result[n] = {"Marks": m, "Grade": g}

# print(result)

# 9.Convert Unzipped Tuples Back to Lists
# data = [
#     ("Ram", 80),
#     ("Sam", 70),
#     ("Arun", 95)
# ]/


# data = [
#     ("Laptop", 50000),
#     ("Mouse", 500),
#     ("Keyboard", 1500)
# ]

# products, prices = zip(*data)

# print(products)
# print(prices)


# 10.Transport — Match Bus Numbers with Routes
# bus_numbers = ["21G", "27D", "70"]
# routes = [
#     "Tambaram - Broadway",
#     "Anna Nagar - T Nagar",
#     "Guindy - Avadi"
# ]
# data = [
#     ("Ram", 80),
#     ("Sam", 70),
#     ("Arun", 95)
# ]

# names, marks = zip(*data)

# names = list(names)
# marks = list(marks)

# print(names)
# print(marks)



# 1.Booking System — Check Whether Any Booking Is Cancelled
# statuses = [
#     "Confirmed",
#     "Completed",
#     "Cancelled",
#     "Confirmed"
# ]
# statuses = [
#     "Confirmed",
#     "Completed",
#     "Cancelled",
#     "Confirmed"
# ]

# if any(status == "Cancelled" for status in statuses):
#     print("Booking Cancelled")
# else:
#     print("No Cancelled Booking")



# 2.Food Delivery — Check Whether Any Order Is Delayed
# orders = [
#     {"id": 101, "status": "Delivered"},
#     {"id": 102, "status": "Delayed"},
#     {"id": 103, "status": "Preparing"}
# ]
# orders = [
#     {"id": 101, "status": "Delivered"},
#     {"id": 102, "status": "Delayed"},
#     {"id": 103, "status": "Preparing"}
# ]

# if any(order["status"] == "Delayed" for order in orders):
#     print("Delayed Order Found")
# else:
#     print("No Delayed Orders")


# 3.Check Whether Any Matrix Row Contains Zero
# matrix = [
#     [1, 2, 3],
#     [4, 0, 6],
#     [7, 8, 9]
# ]
# matrix = [
#     [1, 2, 3],
#     [4, 0, 6],
#     [7, 8, 9]
# ]

# if any(0 in row for row in matrix):
#     print("Zero Found")
# else:
#     print("No Zero")



# 4.Booking System — Check Whether All Selected Slots Are Available
# slots = [
#     "Available",
#     "Available",
#     "Available"
# ]
# slots = [
#     "Available",
#     "Available",
#     "Available"
# ]

# if all(slot == "Available" for slot in slots):
#     print("All Slots Available")
# else:
#     print("Some Slots Not Available")



# 5.Data Validation — Check Whether All Ages Are Valid
# Suppose valid age is: 0 to 120
# ages = [20, 35, 60, 18]
# ages = [20, 35, 60, 18]

# if all(0 <= age <= 120 for age in ages):
#     print("All Ages Valid")
# else:
#     print("Invalid Age Found")


# 6.Security System — Check Whether All Security Checks Passed
# security_checks = [
#     True,
#     True,
#     True,
#     True
# ]
# security_checks = [
#     True,
#     True,
#     True,
#     True
# ]

# if all(security_checks):
#     print("All Security Checks Passed")
# else:
#     print("Security Check Failed")

# 1.Find Pairs Whose Sum Equals a Target
# numbers1 = [10, 20, 30, 40]
# numbers2 = [5, 10, 20, 15]
# target = 50
# Output:
# 30 20
# numbers1 = [10, 20, 30, 40]
# numbers2 = [5, 10, 20, 15]
# target = 50

# for i, j in zip(numbers1, numbers2):
#     if i + j == target:
#         print(i, j)

# 2.Build an Adjacency Mapping from Source and Destination Arrays
# sources = ["A", "A", "B", "C"]
# destinations = ["B", "C", "D", "D"]
# Output:
# {
#     'A': ['B', 'C'],
#     'B': ['D'],
#     'C': ['D']
# }
# sources = ["A", "A", "B", "C"]
# destinations = ["B", "C", "D", "D"]

# graph = {}

# for s, d in zip(sources, destinations):
#     if s not in graph:
#         graph[s] = []
#     graph[s].append(d)

# print(graph)

# 3.Find a Pair with a Target Sum and Return Indexes
# numbers = [2, 7, 11, 15]
# target = 9
# numbers = [2, 7, 11, 15]
# target = 9

# seen = {}

# for i in range(len(numbers)):
#     need = target - numbers[i]

#     if need in seen:
#         print(seen[need], i)
#         break

#     seen[numbers[i]] = i


# 4.Find the Distance Between Repeated Occurrences
# numbers = [10, 20, 30, 20, 40]
# Output
# Value: 20
# Distance: 2

# numbers = [10, 20, 30, 20, 40]

# seen = {}

# for i in range(len(numbers)):
#     if numbers[i] in seen:
#         print("Value:", numbers[i])
#         print("Distance:", i - seen[numbers[i]])
#         break
#     seen[numbers[i]] = i



# 5.Find the Longest Run's Starting Position
# A run means consecutive equal values.
# Example: 10, 20, 20, 20, 30, 30
# The longest run is: 20, 20, 20
# Starting index: 1
# Output:
# Start Index: 1
# Length: 3
# numbers = [10, 20, 20, 20, 30, 30]

# max_len = 1
# count = 1
# start = 0
# max_start = 0

# for i in range(1, len(numbers)):
#     if numbers[i] == numbers[i-1]:
#         count += 1
#     else:
#         count = 1
#         start = i

#     if count > max_len:
#         max_len = count
#         max_start = start

# print("Start Index:", max_start)
# print("Length:", max_len)


# 6.Check Whether All Adjacent Values Are Different
# numbers = [10, 20, 30, 20, 40]

# 


# 7.Check Whether Every Matrix Row Contains a Target
# matrix = [
#     [1, 2, 3],
#     [4, 2, 6],
#     [7, 2, 9]
# ]
# target = 2

# matrix = [
#     [1, 2, 3],
#     [4, 2, 6],
#     [7, 2, 9]
# ]

# target = 2

# print(all(target in row for row in matrix))
# 8.Check Whether Every Dictionary Frequency Is Below k
# frequency = {
#     "a": 2,
#     "b": 1,
#     "c": 3
# }
# k = 4

# frequency = {
#     "a": 2,
#     "b": 1,
#     "c": 3
# }

# k = 4

# print(all(value < k for value in frequency.values()))
