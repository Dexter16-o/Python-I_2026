# Converted from Lec_9_10_2.ipynb


# # PB-548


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


# # PB-544


# Write a class called WordPlay. It should have a constructor that holds a list of words. The user of the class should pass the 
# list of words through constructor, which user wants to use for the class. The class should have following methods:
#  words_with_length(length) — returns a list of all the words of length length
#  starts_with(char1) — returns a list of all the words that start with char1
#  ends_with(char2) — returns a list of all the words that end with char2
#  palindromes() — returns a list of all the palindromes in the list
#  only(str1) — returns a list of the words that contain only those le ers in str1
#  avoids(str2) — returns a list of the words that contain none of the le ers in str2
# Make Required object for WordPlay class and test all the methods.
# For Example:
# If input list entered by user is: ['apple', 'banana', 'find', 'dictionary', 'set', 'tuple', 'list', 'malayalam', 'nayan', 'grind', 'apricot']
# words_with_length (5) should return ['apple', 'tuple', 'nayan', 'grind']
# starts_with ('a') should return ['apple', 'apricot']
# ends_with ('d') should return ['find', 'grind']
# palindromes () should return ['malayalam', 'nayan']
# only ('bna') should return ['banana']
# avoids ('amkd') should return ['set', 'tuple', 'list']

class Playword:
    def __init__(self,l1):
        self.l1=l1
    def words_with_length(self,lh):
        l2=[]
        for i in self.l1:
            if len(i)==lh:
                l2.append(i)
        print(l2)
    def starts_with(self,char1):
        l2=[]
        for i in self.l1:
            if i.startswith(char1):
                l2.append(i)
        print(l2)
    def ends_with(self,char2):
        l2=[]
        for i in self.l1:
            if i.endswith(char2):
                l2.append(i)
        print(l2) 
    def palindromes(self):
        l=[]
        for i in self.l1:
            j=i[::-1]
            if i==j:
                l.append(i)        
        print(l)
    def only(self,str1):
        l2=[]
        for i in self.l1:
            for j in i:
                if j in str1:
                    pass
                else:
                    break
            else:
                l2.append(i)
        print(l2)
    def avoid(self,str2):
        l2=[]
        for i in self.l1:
            for j in i:
                if j not in str2:
                    pass
                else:
                    break
            else:
                l2.append(i)
        print(l2)
obj=Playword(['apple', 'banana', 'find', 'dictionary', 'set', 'tuple', 'list', 'malayalam', 'nayan', 'grind', 'apricot'])
obj.words_with_length(5)
obj.starts_with('a')
obj.ends_with('d')
obj.palindromes()
obj.only('bna')
obj.avoid('amkd')


# # PB-545


# Write a python program that has class store which keeps record of code and price of each product. Display a menu of all 
# products to the user and prompt him to enter the quantity of each item required. generate a bill and display total amount.
# Sample Output:
# enter no of items: 3
# enter code of item: milk
# enter cost of item: 30
# enter code of item: apple
# enter cost of item: 35
# enter code of item: gems
# enter cost of item: 40
#  Item Code  Price
#   milk   30
#   apple   35
#   gems   40
# Enter quantity of each item: 
# Enter quantity of milk : 2
# Enter quantity of apple : 3
# Enter quantity of gems : 4
# ************************Bill**********************
#   ITEM  PRICE  QUANTITY        SUBTOTAL
#     milk   30          2  60
#     apple   35          3  105
#     gems   40          4  160
# **************************************
# Total=  325

class store:
    def __init__(self):
        self.l_code=l_code=[]
        self.l_cost=l_cost=[]
        self.l_qnt=l_qnt=[]
        self.l_total=l_total=[]
        self.noi=int(input("Enter No. of items:"))
        for i in range(self.noi):
            code=input("Enter Code of item:")
            self.l_code.append(code)
            cost=int(input("Enter Cost of item:"))
            self.l_cost.append(cost)
            qnt=int(input(f"Enter Quantity of {code} :"))
            self.l_qnt.append(qnt)
            st=cost*qnt
            self.l_total.append(st)
    def display(self):
        print("************** Bill **************")          
        print("ITEM    PRICE    QUANTITY    SUBTOTAL")
        for i in range(self.noi):
            print(self.l_code[i],"     ",self.l_cost[i],"     ",self.l_qnt[i],"     ",self.l_total[i])
        print("**********************************")
        total=0
        for i in self.l_total:
            total+=i
        print("Toatl:",total)
obj=store()
obj.display()
