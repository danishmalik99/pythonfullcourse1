# loops in python 
# Loops ka use code ko baar baar chalane ke liye hota hai jab tak koi condition true ho. Python mein 2 tarah ke basic loops hain:


# for Loop
# Jab hume sequence (list, tuple, string, range) ke har element par action lena ho.
# fruits = ["apple", "banana", "mango"]
# for aaqib in fruits:
#     print(aaqib)


# fruits = ("apple", "banana", "cherry", "mango")


# for fruit in fruits:
#     print(fruit)

# name = "junaidullah"
# for aaqib in name:
#     print(aaqib)



# for number in range(1, 101):
#     print(number)


#  while Loop
# Jab hume tab tak code chalana ho jab tak condition true ho.


# count = 1
# while count <= 50:
#     print(count)
#     count += 1


#  break – loop ko todta hai

# for i in range(1, 10):
#     if i == 7:
#         break
#     print(i)


# continue – current iteration skip karta hai

# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)

password = ""
attempts = 0

while password != "admin" and attempts < 3:
    password = input("Password daalein: ")
    attempts += 1

if password == "admin":
    print("Access granted!")
else:
    print("Access denied!")
