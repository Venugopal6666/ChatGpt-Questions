#⭐ Q2: Count frequency of words in a sentence
#Input:"python is easy and python is powerful"
#Output: python → 2   is → 2   easy → 1   and → 1  powerful → 1
'''
s='python is easy and python is powerful'
output={}
y=s.split()
for i in y:
    output[i]=output.get(i,0)+1
print(output)
'''
#⭐ Q3: Check if two strings are anagrams WITHOUT using sorted()
#Input:"listen" "silent"
#Output:Anagram
'''
s1='listen'
s2='silent'
if len(set(s1)^set(s2))==0:
    print('anagram')
else:
    print('not anagram')
'''
'''
s=0
for i in range(1,101):
    s=s+i
    if s%3==0 or s%5==0:
        continue
    print(s)
'''
#⭐ Q5: Move all special characters to the end
#Input:"a!b@c#d$e%"
#Output:abcde!@#$%
'''
s='a!b@c#d$e%'
o=[]
p=[]
for i in s:
    if i.isalpha():
        o.append(i)
    else:
        p.append(i)
print(''.join(o+p))
'''
'''
class Person:
    def __init__(self,n,a):
        self.name=n
        self.age=a

    def can_vote(self):
        if self.age>=18:
            print('Yes')
        else:
            print('No')
obj1=Person('venugopal',22)
obj1.can_vote()
'''
#⭐ Q8: Find intersection of 3 lists WITHOUT using set
#Input:[1,2,3,4] [2,3,5] [3,2,7]
#Output:[2,3]
'''
s1=[1,2,3,4]
s2=[2,3,5]
s3=[3,2,7]
o=[]
for i in s1:
    if i in s1 and i in s2 and i in s3:
        o.append(i)
print(o)
'''
#⭐ Q1: Remove duplicate letters but keep last occurrence
#Input:"programming"
#Output:"poraming"
'''
s='programming'
r=[]
for i in s:
    if i not in r:
        r.append(i)
print(''.join(r))
'''
#⭐ Q4: Print numbers from 1 to n without using loops(Hint: recursion)
#Input:n = 5
#Output:1 2 3 4 5
'''
def fun(n):
    if n==0:
        return 1
    else:
        fun(n-1)
    print(n)
res=fun(5)
'''
#⭐ Q10 (HARD): Longest word that appears more than once
#Input:"I love python because python is powerful"
#Output:python
'''
s='I love python because python is powerful'
y=s.split()
for i in y:
    if y.count(i)>=2:
        print(i)
        break
'''
'''
class Employee:
    def __init__(self,n,s):
        self.name=n
        self.salary=s

    def applyBonus(self):
        bonus=self.salary/10
        new_salary=self.salary+bonus
        return new_salary
obj1=Employee('venugopal',20000)
print(obj1.applyBonus())
'''
'''
n=int(input('enter a number'))
for i in range(1,n+1):
    if i==5:
        continue
    print(i)
'''
s={1}
s1={10,20}
s.update(s1)
print(s)









