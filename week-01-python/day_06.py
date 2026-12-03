class Student:

    # Constructor
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    # Method
    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)
        print("Student Course:", self.course)


# Creating objects
s1 = Student("Sai Teja", 25, "Python")
s2 = Student("Rahul", 23, "Java")

# Calling methods
s1.display()

print("----------------")

s2.display()


#----------------------------------------------------------------------
#Inheritance
class Parent:
    def house(self):
        print("Parent owns a house")

class Child(Parent):
    def bike(self):
        print("Child owns a bike")

obj = Child()

obj.house()
obj.bike()


#------------------------------------------------------------------
#Polymorphism
class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

d = Dog()
c = Cat()

d.sound()
c.sound()

# #-------------------------------------------------------------------------------
# #Encapsulation

class Bank:
    def __init__(self):
        self.__balance = 10000

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount

b = Bank()

print("Balance:", b.get_balance())

b.deposit(5000)

print("Updated Balance:", b.get_balance())

#-------------------------------------------------------------------------
#Abstraction
from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):

    def start(self):
        print("Car starts with a key")

class Bike(Vehicle):

    def start(self):
        print("Bike starts with a button")

c = Car()
b = Bike()

c.start()
b.start()