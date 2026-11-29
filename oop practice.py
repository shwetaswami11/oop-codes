class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    def display_details(self):
        print(f"name:{self.name},roll no:{self.roll_no},marks:{self.marks}")
s1=Student("shweta",10,25)
s2=Student("annu",12,30)
s3=Student("akshu",15,35)
# s1.display_details()
# s2.display_details()
# s3.display_details()

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance 
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ₹{amount}. New balance: ₹{self.__balance}")
        else:
            print("Deposit.")
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal.")
        elif amount > self.__balance:
            print(f"Insufficient funds ₹{amount}.")
        else:
            self.__balance -= amount
            print(f"Withdrew ₹{amount}. Remaining balance: ₹{self.__balance}")
    def display_balance(self):
        print(f"Account Holder: {self.account_holder} | Current Balance: ₹{self.__balance}")
account = BankAccount("Shweta swami", 5000)
# account.display_balance()
# account.deposit(1500)
# account.withdraw(2000)
# account.withdraw(10000) 

class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
    def display_employee(self):
        print(f"ID: {self.employee_id} | Name: {self.name} | Salary: ₹{self.salary}")
class Manager(Employee):
    def __init__(self, name, employee_id, salary, department):
        super().__init__(name, employee_id, salary)
        self.department = department
    def display_manager(self):
        self.display_employee()
        print(f"Department: {self.department}")
mgr = Manager("shweta swami", "101", 95000, "Software Engineering")
# mgr.display_manager()


class CreditCard:
    def payment(self,amount):
        print("The amount has credited:",amount)
class UPI:
    def payment(self,amount):
        print("payment done",amount)
class NetBanking:
    def payment(self,amount):
        print("payment has been transctioned",amount)

def methods(money):
    money.payment(200)
# methods(CreditCard())
# methods(UPI())
# methods(NetBanking())

#5 Vehicle management
class Vehicle:
    def start(self):
        print("The vehicle is starting.")
class Car(Vehicle):
    def start(self):
        print("Car: press the button to start the engine.")
class Bike(Vehicle):
    def start(self):
        print("Bike: Use self-start button.")
class Bus(Vehicle):
    def start(self):
        print("Bus:turn on the engine.")
# my_car = Car()
# my_bike = Bike()
# my_bus = Bus()
# my_car.start()
# my_bike.start()
# my_bus.start()

# 6 shape claculator
from abc import ABC, abstractmethod
import math
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def calculate_area(self):
        return self.length * self.width
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def calculate_area(self):
        return math.pi * (self.radius ** 2)
rect = Rectangle(10, 5)
circle = Circle(7)
print(f"Rectangle Area: {rect.calculate_area()}")
print(f"Circle Area: {circle.calculate_area():.2f}")

# 7 library management
class Book:
    def __init__(self, book_name, author, price):
        self.book_name = book_name
        self.author = author
        self.price = price
    def display_book(self):
        print(f"Book: '{self.book_name}' | Author: {self.author} | Price: ₹{self.price:.2f}")
    def apply_discount(self, discount_percent):
        discount_amount = self.price * (discount_percent / 100)
        self.price -= discount_amount
        print(f"Applied {discount_percent}% discount on '{self.book_name}'.")
book1 = Book("Python Crash Course", "Eric Matthes", 1500)
book2 = Book("Clean Code", "Robert C. Martin", 2200)
book3 = Book("Atomic Habits", "James Clear", 550)
book1.display_book()
book1.apply_discount(10)
book1.display_book()
print("-" * 40)
book2.display_book()
book2.apply_discount(15)
book2.display_book()
print("-" * 40)
book3.display_book()
book3.apply_discount(20)
book3.display_book()

# 8 Hospital management
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_person(self):
        print(f"Name: {self.name}, Age: {self.age}")
class Doctor(Person):
    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization
    def display_doctor(self):
        self.display_person()
        print(f"Specialization: {self.specialization}")
class Surgeon(Doctor):
    def __init__(self, name, age, specialization, experience_years):
        super().__init__(name, age, specialization)
        self.experience_years = experience_years
    def display_surgeon(self):
        self.display_doctor()
        print(f"Operation Experience: {self.experience_years} years")
surgeon = Surgeon("Dr. Mehta", 45, "Cardiothoracic Surgery", 18)
surgeon.display_surgeon()

# 9Employee access
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary  # Private variable
    def get_salary(self):
        return self.__salary
    def set_salary(self, new_salary):
        if new_salary > 0:
            self.__salary = new_salary
            print("Salary updated successfully.")
        else:
            print("Error: Salary must be a positive number.")
class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language
    def display_info(self):
        print(f"Developer: {self.name}")
        print(f"Language: {self.language}")
        print(f"Salary: ₹{self.get_salary()}")
dev = Developer("Aarav", 85000, "Python")
dev.display_info()
print("\nAttempting invalid salary update:")
dev.set_salary(-5000)
print("\nUpdating salary validly:")
dev.set_salary(95000)
dev.display_info()

# 10 food ordering
from abc import ABC, abstractmethod
class FoodOrder(ABC):
    def __init__(self, quantity, price):
        self.__quantity = quantity  # Encapsulated private variable
        self.price = price
    def get_quantity(self):
        return self.__quantity
    def set_quantity(self, quantity):
        if quantity > 0:
            self.__quantity = quantity
        else:
            print("Quantity must be at least 1.")
    @abstractmethod
    def calculate_bill(self):
        pass
class PizzaOrder(FoodOrder):
    def calculate_bill(self):
        # Includes a flat ₹50 packaging/cheese burst fee
        base_total = self.get_quantity() * self.price
        return base_total + 50
class BurgerOrder(FoodOrder):
    def calculate_bill(self):
        # Includes 5% GST tax
        base_total = self.get_quantity() * self.price
        tax = base_total * 0.05
        return base_total + tax
pizza = PizzaOrder(quantity=2, price=350)
burger = BurgerOrder(quantity=3, price=150)
print(f"Pizza Order ({pizza.get_quantity()} items) Final Bill: ₹{pizza.calculate_bill():.2f}")
print(f"Burger Order ({burger.get_quantity()} items) Final Bill: ₹{burger.calculate_bill():.2f}")


