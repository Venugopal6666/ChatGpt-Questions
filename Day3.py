#⭐ Q1: Reverse words in a sentence (words only, order same)
#Input:"I love python"
#Output:"I evol nohtyp"
'''
s='I love python'
re=[]
y=s.split()
for i in y:
    re.append(i[::-1])
print(' '.join(re))
'''
#⭐ Q3: Given a list, rotate it by k positions
#Input:x = [1,2,3,4,5]  k = 2
#Output:[4,5,1,2,3]
'''
x=[1,2,3,4,5] 
k=3
print(x[k:]+x[:k])
'''
#⭐ Q4: Remove all characters except alphabets
#Input:"py@13#th!on"
#Output:"python"
'''
s='py@13#th!on'
l=list(s)
d='1234567890'
sp='!@#$%^&*{}[]'
a=[]
for i in l:
    if i.isalpha():
        a.append(i)
print(''.join(a))
'''
#⭐ Q8: Print ONLY pairs whose product = target
#Input:[2,4,3,6,1]  target = 12
#Output:(2,6)(3,4)
'''
x=[2,4,3,6,1]
t=12
for i in range(len(x)):
    for j in range(i+1,len(x)):
        if x[i]*x[j]==t:
            print([x[i],x[j]])
'''
#⭐ Q2: Count frequency of each character WITHOUT using count()
#Input:"mississippi"
#Output:m → 1  i → 4  s → 4  p → 2
'''
s='mississippi'
si={}
for i in s:
    si[i]=si.get(i,0)+1
print(si)
'''
#⭐ Q5: Find the second smallest number in a list
#Input:[10, 4, 2, 8, 6]
#Output:4
'''
x=[10,4,2,8,6]
f=float('inf')
s=float('inf')
for i in x:
    if i<f:
        s=f
        f=i
    elif i<s and i>f:
        s=i
print(s)
'''
#⭐ Q6: Count uppercase, lowercase, digits, spaces
#Input:"Hello 123 PY"
#Output:Upper = 3  Lower = 2  Digits = 3  Spaces = 1
''''
s='Hello 123 PY'
u=0
l=0
d=0
sp=0
for i in s:
    if i.isupper():
        u+=1
    elif i.islower():
        l+=1
    elif i.isdigit():
        d+=1
    else:
        sp+=1
print('upper=',u,'lower=',l,'digit=',d,'space=',sp)
'''
#⭐ Q7: Remove duplicates from a string but keep order
#Input:"programming"
#Output:"progamin"
'''
s='programming'
l=list(s)
li=[]
for i in l:
    if i not in li:
        li.append(i)
print(''.join(li))
'''
#⭐ Q9: Convert this list into a dictionary
#Input:["name","age","city"]  ["Venu", 21, "Hyderabad"]
#Output:{'name':'Venu', 'age':21, 'city':'Hyderabad'}
'''
s=["name","age","city"]
s1= ["Venu", 21, "Hyderabad"]
print(dict(zip(s,s1)))
'''
#⭐ Q10 (Hard): Find longest palindrome substring
#Input:"babad"
#Output:"bab"  OR  "aba"
'''
s = "babad"
longest = ""

for i in range(len(s)):
    for j in range(i+1, len(s)+1):
        substring = s[i:j]
        if substring == substring[::-1]:   # palindrome check
            if len(substring) > len(longest):
                longest = substring

print(longest)

s='babad'
l=''
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub=s[i:j]
        if sub==sub[::-1]:
            if len(sub)>len(l):
                l=sub
print(l)
'''

#⭐ Q4: Count how many vowels, consonants, digits, spaces
#Input:"Python 3 is awesome"
#Output example:Vowels = 6  Consonants = 9  Digits = 1  Spaces = 2
'''
s='Python 3 is awesome'
v=0
c=0
d=0
si=0
for i in s:
    if i in 'AEIOUaeiou':
        v+=1
    elif i.isdigit():
        d+=1
    elif i not in 'AEIOUaeiou' and i not in '!@#$%^&*(){}[] 1234567890':
        c+=1
    else:
        si+=1
print('Vowels=',v,'Consonants=',c,'Digits=',d,'Spaces=',si)
'''
#⭐ Q5: Find all numbers divisible by 3 OR 5 but NOT both
#Input:1 to 30
#Output:3, 5, 6, 9, 10, 12, …(exclude 15, 30…)
'''
for i in range(1,31):
    if i%3==0 or i%5==0:
        print(i,end=' ')
        
'''
#⭐ Q6: Reverse each word, but keep sentence order
#Input:"I love machine learning"
#Output:"I evol enihcam gninrael"
'''
s='I love machine learning'
l=[]
y=s.split()
for i in y:
    l.append(i[::-1])
print(' '.join(l))
'''
#⭐ Q7: Find second largest number WITHOUT sorting
#Input:[10, 45, 22, 89, 76]
#Output:76
'''
x=[10,45,22,89,76]
f=float('-inf')
s=float('-inf')
for i in x:
    if i>f:
        s=f
        f=i
    elif i>s and i<f:
        s=i
print(s)
'''
#⭐ Q8: Write a class Calculator
#Methods:add(a,b)subtract(a,b)multiply(a,b)divide(a,b)
#Ask user for inputs and perform all operations.
'''
class Calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def add(self):
        return self.a+self.b

    def sub(self):
        return self.a-self.b

    def mul(self):
        return self.a*self.b

    def div(self):
        return self.a/self.b

obj=Calculator(10,20)
print(obj.add())
print(obj.sub())
print(obj.mul())
print(obj.div())
'''
#⭐ Q3: Employee inheritance
#Create classes:Parent: Employee
#Attributes → name, salary Method → display()
#Child: Manager Attributes → department Extra method → show_details()
#Create object and print employee + manager details.
'''
class Employee:
    def __init__(self,n,s):
        self.name=n
        self.salary=s

    def display(self):
        return self.name,self.salary

class Manager(Employee):
    def __init__(self,n,a,d):
        super().__init__(n,a)
        self.department=d

    def show_details(self):
        return self.name,self.salary,self.department

obj=Manager('venugopal',2365327,'development')
print(obj.show_details())
print(obj.display())
'''
#⭐ Q2: Create a class Student
#Attributes: name marks (list)
#Methods:get_average() → return average
#get_grade() avg >= 90 → A avg >= 75 → B avg >= 60 → C else → D
'''
class Student:
    def __init__(self,n,m1,m2):
        self.name=n
        self.m1=m1
        self.m2=m2

    def avgs(self):
        avg=self.m1+self.m2/2
        return avg

    def Grade(self):
        if self.avgs>=90 and self.avgs<=100:
            return 'Grade A'
        elif self.avgs>=75 and self.avgs<=90:
            return 'Grade B'

        elif self.avgs>=60 and self.avgs<=75:
            return 'Grade C'
        else:
            return 'Grade D'
obj=Student('venugopal',97,90)
print(obj.avgs())
print(obj.Grade())
'''
'''
class BankAccount:
    def balance(self,b):
        self.balance=b
    def deposit(self,a):
        self.amount=a
        return self.amount+self.balance

    def withdraw(self,b):
        self.balances=b
        return self.amount-self.balances

    def check_balance(self):
        return self.amount

obj=BankAccount()
print(obj.balance(100))
print(obj.deposit(1000))
print(obj.withdraw(300))
print(obj.check_balance())
'''




















