# Python mein try-except error handling ke liye use hota hai. Jab program mein koi aisa code ho jo error generate kar sakta hai, to hum usay try block mein likhte hain. Agar error aata hai to program crash nahi hota, balki except block execute hota hai.

try:
    num = int(input("Enter a number: "))
    print("Your number:", num)
except:
    print("Invalid input! Please enter a number.")



# Python Lambda Function
# Lambda function Python mein ek anonymous (naam ke bina) function hota hai jo chhoti aur ek-line wali functions banane ke liye use hota hai.

# lambda arguments: expression


# add = lambda a, b: a + b
# print(add(10, 20))  


# Polymorphism

# Polymorphism ka matlab hai "one thing, many forms."




# print(len("Hello")) 
# print(len([1, 2, 3])) 
# print(len((10, 20)))  


class Bird:
    def sound(self):
        print("Bird makes some sound")

class Parrot(Bird):
    def sound(self):
        print("Parrot says: Hello!")

class Crow(Bird):
    def sound(self):
        print("Crow says: Caw Caw!")


for bird in [Parrot(), Crow()]:
    bird.sound()



