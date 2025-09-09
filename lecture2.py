# List (Ordered, Changeable, Allow Duplicates)
# List Python ka ek built-in data type hai jo multiple values ko ek hi variable mein store karta hai. Ye ek ordered collection hoti hai jo changeable hoti hai aur duplicate values ko allow karti hai.

# fruits = ["apple", "banana", "mango"]
# print(fruits)



# my_list = ["Ali", 25, True, 5.5]
# print(my_list)



fruits = ["apple", "banana", "cherry", "mango"]

# print(fruits[3])     
# print(fruits[-2])    
# print(fruits[0:3])   

# fruits[1] = "orange"
# print(fruits)   



# print(len(fruits))

# # append
# fruits.append("orange")
# print(fruits)


#  insert(index, value) – Kisi specific index pe item add kare
# fruits.insert(1, "grapes")
# print(fruits)

#  extend() – Ek list ke andar doosri list add kare
veggies = ["carrot", "potato","tamato"]
fruits.extend(veggies)
print(fruits)

# remove(value) – Value ke through delete
fruits.remove("banana")
print(fruits)


# pop() – Last item delete kare
fruits.pop()
print(fruits)

#  pop(index) – Kisi specific index wala item delete kare
fruits.pop(2)
print(fruits)

#  clear() – List ko empty kar de
fruits.clear()
print(fruits)

# Index ke through value update karna:
# fruits = ["apple", "banana", "mango"]
# fruits[1] = "orange"
# print(fruits)






my_data = [["app","development"], ["python", "web"], ["graphic","desinging"]]
print(my_data[1][0])   
