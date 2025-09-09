# sets
# Set Python ka ek unordered, unchangeable (immutable values) aur duplicate-free data type hai.

# Items repeat nahi hote

# Items ka order fix nahi hota

# Faster searching & operations ke liye use hota hai

# my_set = {"apple", "banana","mango", "mango"}
# print(my_set)


# my_set.add("orange")
# print(my_set)


# my_set.update(["grape", "watermelon","kiwi"])
# print(my_set)


# my_set.remove("banana")
# print(my_set)

# my_set.discard("mango")
# print(my_set)

# my_set.pop()
# print(my_set)


# my_set.clear()
# print(my_set)


a = {"apple", "banana", "mango"}
b = {"banana", "kiwi", "apple"}

print(a.union(b))        
print(a.intersection(b))  
print(a.difference(b))    
print(a.symmetric_difference(b)) 
