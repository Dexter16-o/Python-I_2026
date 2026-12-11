# Converted from Lec_7_8.ipynb


# # Ch-8 Object-Oriented Programming


class human:
    species="Homo sapiens" # class variable
    def __init__(self,name,age,gender): #Compulsory give method name __init__ for constructor
        self.name=name  #name,age,g are instance variable
        self.age=age 
        self.g=gender
    def speak(self): #instance method
        print(self.name,"can speak")
    def eat(self,fav_dish):
        print(f" I Love to eat {fav_dish} ")
    def set_age(self,a):
        self.age=a
    def get_age(self):
        print("now age=",self.age)
            
obj1=human("Dhruv",24,"M")
print(obj1.name,obj1.age,obj1.g)
obj2=human("Aditya",18,"M")
print(obj2.name,obj1.age,obj2.g)
# print(obj1.name,obj1)
print(obj1.species)
print(human.species)
print(obj2.species)
obj1.speak()
obj1.eat("Sweets")
obj2.eat("Pizza")
obj1.get_age()
obj1.set_age(15)
obj1.get_age()


class human:
    species="Homo sapiens" # class variable
    def __init__(self,name,age,gender): #Compulsory give method name __init__ for constructor
        self.name=name  #name,age,g are instance variable
        self.age=age 
        self.g=gender
    def __del__(self):
        print("Object Deleted")
obj1=human("Dhruv",30,"M")
obj2=human("Denish",19,"M")
del obj1
print(obj1.name)


# # PB-537


# Write a Python class named Rectangle constructed by a length and width and a method 
# which will compute the area of a rectangle.
class rectangle:
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area(self):
        print("Area of Rectangle=",self.l*self.b)
r1=rectangle(10,20)
r1.area()


# WPP to create class called stduent,get student name,roll no, mark of 3 diff subjects from user, 
# Display all information and sum of marks
class student:
    def __init__(self):
        self.name=input("Enter Name:")
        self.roll_no=int(input("Enter Roll no:"))
        self.l=[]
        for i in range(3):
            self.l.append(int(input(f"Enter Marks of Subject-{i+1} :")))
    def sum(self):
        return sum(self.l)
    def display(self):
        print("Name=",self.name,"\nRoll no=",self.roll_no,"\nmarks=",self.l,"\nSum of marks=",self.sum())
s1=student()
s1.display()


# # PB-550


# Bank Account class:
# Create a Python class called BankAccount which represents a bank account,
# having as attributes: accountNumber (numeric type), name 
# (name of the account owner as string type), balance.
# Create a constructor with parameters: accountNumber, name, balance.
# Create a Deposit() method which manages the deposit actions.
# Create a Withdrawal() method  which manages withdrawals actions.
# Create a display() method to display account details.
# Give the complete code for the  BankAccount class.
# Create the object and call all methods of the  BankAccount  class.
class BankAccount:
    def __init__(self):
        self.ac_no=int(input("Enter Account No.:"))
        self.name=input("Enter Name:")
        self.balance=float(input("Enter Balance:"))
    def Deposit(self,d_value):
        self.balance+=d_value
        print(f"Balance after deposite {d_value}: {self.balance}")
    def Withdrawal(self,w_value):
        self.balance-=d_value
        print(f"Balance after Withdraw {w_value}: {self.balance}")
    def display(self):
        print("Name=",self.name,"\nAccount No.=",self.ac_no,"\nBalance=",self.balance)
B1=BankAccount()
B1.display()
B1.Deposit(5000)


# # PB-449


# pb 549
class Atm:
    def __init__(self):
        self.pin=""
        self.balance=0
        self.menu()
    def menu(self):
        user_input=input("""
        hi, how can i help you??
        1. press 1 to create pin
        2. press 2 to change pin
        3. press 3 to check balance
        4. press 4 to withdraw
        5. press 5 to deposit
        6. anything else to exit
        """)
        if user_input=="1":
            self.create_pin()
        elif user_input=="2":
            self.change_pin()
        elif user_input=="3":
            self.check_balance()
        elif user_input=="4":
            self.withdraw()
        elif user_input=="5":
            self.deposit()
        else:
            exit()
    def create_pin(self):
        user_pin=input("enter pin:")
        self.pin=user_pin
        user_balance=int(input("enter balance:"))
        self.balance=user_balance
        print("pin created successfully")
        self.menu()
    def change_pin(self):
        old_pin=input("enter your pin:")
        if old_pin==self.pin:
            new_pin=input("enter your new pin:")
            self.pin=new_pin
            print("pin changed")
        else:
            print("enter correct pin")
        self.menu()
    def check_balance(self):
        user_pin=input("enter your pin:")
        if user_pin==self.pin:
            print("your balance=",self.balance)
        else:
            print("enter correct pin")
        self.menu()
    def withdraw(self):
        user_pin=input("enter your pin:")
        if user_pin==self.pin:
            a=int(input("enter withrawal amount:"))
            if a<=self.balance:
                self.balance-=a
                print("withdrawal suceessfully,your balance=",self.balance)
            else:
                print(" insufficient balance")
        else:
            print("enter correct pin")
        self.menu()

    def deposit(self):
        user_pin=input("Enter pin: ")
        if user_pin==self.pin:
            a=int(input("enter deposit amount:"))
            self.balance+=a
            print("Deposited suceessfully,your balance=",self.balance)
user1=Atm()
