# def factorial(n):
#     if n < 0:
#         return "Factorial is not defined for negative numbers."
#     elif n == 0 or n == 1:
#         return 1
#     else:
#         result = 1
#         for i in range(2, n + 1):
#             result *= i
#         return result


# age = int(input("plese enter your age: "))
# if age>18:
#     print("your are older")
# else:
#         print("you are younger")

# User se age input lena
# age = int(input("Please enter your age: "))

# # Age check karna
# if age > 18:
#     print("Adult")
# else:
#     print("Minor")
 
 # 1 se 10 tak numbers print karna
# for number in range(1, 11):
#     print(number)

# for number  in range(2, 20):
#     print(number)

# 

# def mergelist(list1,list2):
#     merged = list1 + list2
#     return(set(merged))
# list1 =[1,2,3]
# list2 =[2,3,4] 
# print(mergelist(list1,list2))  

# def factorial(n):
#     if n ==0 or n==1:
#         return 1
#     else:
#         return n * factorial(n-1)
# print(factorial(5))
    
# def reverse_string(s):
#     reverse_str =""
#     for char in s :
#       reverse_str = char + reverse_str
#       return reverse_str
# print(reverse_string("hello"))
            
def is_prime(n):
    if n <=1 :
        return False
    for i in range(2, int(n** 0.5) +1)
    if n 