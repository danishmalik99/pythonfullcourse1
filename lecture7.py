# Dictionary
# Python mein dictionary ek aisa data structure hai jo key-value pairs mein data store karta hai. Yeh bilkul jaise ek real-life dictionary hoti hai – jismein ek lafz (key) hota hai aur uska matlab (value)


my_dict = {
    "name": "Ali",
    "age": 25,
    "city": "Lahore"
}
print(my_dict["name"])

# print(my_dict.get("name"))     
# print(my_dict.get("gender"))


my_dict["gender"] = "Male"
print(my_dict)


my_dict["age"] = 26
print(my_dict)

del my_dict["city"]
print(my_dict)

my_dict.pop("age")
print(my_dict)


print(my_dict.keys())     
print(my_dict.values())    
print(my_dict.items())    

students = {
    "student1": {"name": "Ali", "age": 20},
    "student2": {"name": "Sara", "age": 22}
}
print(students["student1"]["name"])  


product = {
    "title": "Laptop",
    "price": 75000,
    "brand": "HP",
    "features": ["8GB RAM", "256GB SSD"]
}
print(product["features"][1]) 
(product["features"][1])="wajih"

print(product)

