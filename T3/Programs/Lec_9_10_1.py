# Converted from Lec_9_10_1.ipynb


# # Exception Handling try,except,else,finally,raise


def div(a,b):
    return a/b
try:
    print(div(10,2))
except:
    print("Exeception Occured")
else:
    print("No exception")


def div(a,b):
    return a/b
try:
    print(div(10,0))
except:
    print("Exeception Occured")
else:
    print("No exception")
finally:
    print("always run")


# custom exception
def add(a,b):
    if type(a)==str:
        raise TypeError("a should be int")
    if type(b)==str:
        raise TypeError("b should be int")
try:
    print(add(20,20))
except Exception as e:
    print(e)


class AgeValidationError(Exception):
    pass
def valid_age(age):
    if age<18:
        raise AgeValidationError("Age must be 18 or more")
    else:
        print("Valid age")
user_age=int(input("Enter Age:"))
try:
    valid_age(user_age)
except Exception as e:
    print(e)


class SQ:
    def __init__(self,l1):
        self.l1=l1
    def shift(self):
        if len(self.l1)==0:
            raise Exception("List is Empty!")
        x=self.l1.pop(0)
        print(x)
    def unshift(self,n):
        self.l1.insert(0,n)
    def push(self,n):
        self.l1.append(n)
    def pop(self):
        x=self.l1.pop()
        print(x)
    def remove(self):
        m=max(self.l1)
        print(m)
        self.l1.remove(m)
    def display(self):
        print(self.l1)
obj=SQ([1,2,3,4,5])
obj.shift()
obj.unshift(100)
obj.push(111)
obj.pop()
obj.remove()
obj.display()
