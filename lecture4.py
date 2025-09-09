# tuples

# Tuple bhi ek data structure hai jaise list, lekin immutable hota hai – iska matlab tuple banne ke baad usme kuch bhi change, add ya delete nahi kiya ja sakta.

# fruits = ("apple", "banana", "mango")
# print(type(fruits))

# print(fruits[0])     
# print(fruits[-3])  
# # # # 
# print(fruits[0:2])  

# fruits[1] = "orange"   
# print(fruits)

# my_tuple = ("apple", [1, 2, 3])

# print(my_tuple[1][0:2])



fruits = ("apple", "banana", "mango")
temp = list(fruits)
temp[1] = "orange"
fruits = tuple(temp)
print(fruits)

# Tuple Unpacking
person = ("ali", 25, "Lahore")
name, age, city = person
print(name)    
print(age)     
