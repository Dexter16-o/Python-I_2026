# Converted from Lec_11_12.ipynb


# # PB-489


# You are given a text file named newlogfile.txt.
# Each line contains:
# a user's full name (first name + last name), followed by two time values representing the log-in and log-out times in 24 Hr 
# format. Note that all logins/logouts occur on the same day.
# 1. Extract and print the following for each user: Their initials, formed from the first letter of their first and last names (e.g., 
# Guido Rossum → GR, Bjarne Stroustrup → BS) Their cleaned login and logout mes (HH:MM).
# Required output – 
# GR 14:22 14:37
# BS 08:22 09:10
# DR 11:23 13:05
# NA 12:57 14:15
# LW 10:03 10:28
# NW 13:47 16:33
# MB 09:28 10:18
# YM 08:05 10:23
# BE 11:23 12:05
# JG 12:14 13:47
# 2. Print all users who were online for at least one hour. Duration must be calculated from the extracted HH:MM times. 
# Output should show initials, times, and duration in Hh Mm format.
# Required output - 
# Users online ≥ 1 hour:
# DR 11:23 13:05 (1h 42m)
# NA 12:57 14:15 (1h 18m)
# NW 13:47 16:33 (2h 46m)

f=open("newlogfile.txt")
for i in f:
    a=i.split()
    initial=a[0][0]+a[1][0]
    start=a[2].strip(":")
    end=a[3].strip(":")
    print(initial,start,end)
f.close()

f=open("newlogfile.txt")
for i in f:
    a=i.split()
    initial=a[0][0]+a[1][0]
    start=a[2].strip(":")
    end=a[3].strip(":")
    print(initial,start,end)
    start_time= int(start[:2])*60 + int(start[3:])
    end_time= int(end[:2])*60 + int(end[3:])
    diff= end_time-start_time
    hh= diff//60
    mm=diff%60
    if diff>=60:
        print(initial,start,end,"(",hh,"h ",mm,"m)")
f.close()


# Write a Python program to read the contents of a text file named sample_text.txt
# and perform the following operations
# 1. Read and display the complete contents of the text file.
# 2. Display the text in which each word is reversed, but the order of words 
# remains the same.
# 3. Create a dictionary with each word as a key and its length as the value.
# 4. Generate and display a list of words containing at least 3 vowels.
# 5. Create a dictionary of character categories vowels, consonants, digits, and 
# special characters (including spaces), counting the occurrences of each 
# category.
# 6. Display the character category having the highest count.
# 7. Display the list of words having the highest number of unique letters 
# (case-insensitive).
# 8. Count and display the total number of words, characters, and lines in the 
# text file.
# 9. Find and display all palindrome words present in the text file.
# 10. Count and display the frequency of each word in the text file 
# (case-insensitive).

f=open("sample_text.txt")
a=f.read()
f.seek(0)
a1=f.readlines()
print("Output-1: \n",a)

print("\noutput-2:")
l=[]
for i in a1:
    for j in i.split():
        l.append(j[::-1])
    l.append("\n")
print(" ".join(l))

print("\noutput-3:")   
d={}
for i in a.split():
    d[i]=len(i)
print(d)

print("\noutput-4:")
l_v=[]
for i in a.split():
  
    c=0
    for j in i:
        if j in "AEIOUaeiou":
            c+=1
    
    if c>=3:
            l_v.append(i)
print(l_v)

print("\noutput-5:")
categories={"vowels":0,"consonants":0,"digits":0,"special":0}
for i in a:
    if i.isalpha():
        if i in "AEIOUaeiou":
            categories["vowels"]+=1
        else:
            categories["consonants"]+=1
    elif i.isdigit():
        categories["digits"]+=1
    else:
        categories["special"]+=1
print(categories)

print("\noutput-6:")
m=max(categories.values())
for i,j in categories.items():
    if j==m:
        print(i,"-",j)
        
print("\noutput-7:")
l=[]
d1={}
for i in a.split():
    d1[i]=len(set(i))
print(d1)
m1=max(d1.values())
print(m1)
for i,j in d1.items():
    if j==m1 and m1==len(i):
        l.append(i)
print(l) 

print("\noutput-8:")
print("no of words=",len(a.split()),"no of lines=",len(a1),"no of char=",len(a))

print("\noutput-9:")
l=[]
for i in a.split():
    if i==i[::-1]:
        l.append(i)
print(l)

print("\noutput-10:")
d={}
for i in a.split():
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
print(d)

print("\noutput-11:") # arrange in alphabetical order
l=[]
for i in a.split():
    l.append(i.lower())
l=sorted(l)
print(l)


A=25
B=40
try:
    L=[]
    for i in range(2):
        L.append(A)
    print(L[3])
    L.append(C)
    if len(L)<5:
        print(L)
    C=34
except IndexError:
    print("Not in range")
except NameError:
    print("Not defined")
except SyntaxError:
    print("Write properly")
