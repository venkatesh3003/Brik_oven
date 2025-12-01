# #1. The Basics: Class and Object
# #Task: Create a class named Dog. It should have two attributes: name and breed.
# #Then, create an object (instance) of this class and print the dog's name and breed.
# class Dog():
#     name ="rolex"
#     brand ="husky"
#     def __init__(self):
#         print(f"Dog Name: {self.name}\nDog Brand: {self.brand}")
# dog =Dog()
# ############################################################################################
# #2. Methods and The ConstructorTask: Create a class named Rectangle with length and width attributes.
# #Add a method inside the class called calculate_area that returns the area of the rectangle ($Area = length \times width$).
# class Rectangle():
#     length =12
#     width =7
#     def calculate_area(self):
#         area = self.length* self.width
#         return area
# rect =Rectangle()
# print(rect.calculate_area())
#
# ###########################################################################################
# #3. Inheritance (Parent and Child)
# #Task: Create a parent class Vehicle with a method honk() that prints "Beep beep!".
# #Then create a child class Car that inherits from Vehicle. Create a Car object and call the honk() method.
# class Vehicle():
#     def honk(self):
#         print("Beep beep!")
#
# class Car(Vehicle):
#     def __init__(self):
#         super().honk()
# car =Car()
# car.honk()
#
# ####################################################################################
# #4. Encapsulation (Private Variables)
# #Task: Create a class BankAccount with a private attribute __balance.
# #Create a method deposit to add money to the balance and a method get_balance to return the current balance.
# #You should not be able to access __balance directly from outside the class.
#
# class BankAccount:
#     def __init__(self,balance):
#         self.__balance =balance
#     def deposit(self,money):
#         self.money =money
#         self.__balance +=money
#     def get_balance(self):
#         return self.__balance
# balance =BankAccount(1000)
# balance.deposit(2000)
# print(balance.get_balance())
#
# #####################################################################################################
# #5. Polymorphism (Same Name, Different Behavior)
# #Task: Create two classes, Cat and Dog. Both should have a method called speak().
# #The Cat should print "Meow" and the Dog should print "Woof".
# #Create a loop that iterates through a list of these animals and calls speak() on each.
#
# class Cat():
#     def speak(self):
#         return "Meow"
#
# class Dog(Cat):
#     def speak(self):
#         return "Woof"
#
# cat =Cat()
# dog =Dog()
#
# lis =[cat,dog,dog,cat,cat]
#
# for i in lis:
#     print(i.speak())

############################################################################################################






