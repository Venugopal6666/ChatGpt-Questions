#1. Print the sum of all numbers from 1 to N (input from user).
'''
n=int(input('enter a number'))
s=0
for i in range(0,n+1):
    s=s+i
print(s)
'''
#2. Check if a number is even or odd without using % operator.
'''
n=int(input('enter a number'))
if n&1==0:
    print('even')
else:
    print('odd')
'''
#3. Find the largest of 3 numbers.
'''
n1=int(input('enter n1 number'))
n2=int(input('enter n2 number'))
n3=int(input('enter n3 number'))
if n1>n2 and n1>n3:
    print('n1 is large',n1)
elif n2>n1 and n2>n3:
    print('n2 is large',n2)
elif n3>n1 and n3>n2:
    print('n3 is large',n3)
else:
    pass
'''
'''
#4. Count how many digits are in a number.
n=int(input('enter a number'))
d=0
while n>0:
    n=n//10
    d+=1
print(d)
'''
#5. Reverse a number (ex: 123 → 321).
'''
n=int(input('enter a number'))
r=0
bkp=n
while n>0:
    s=n%10
    r=r*10+s
    n=n//10
print(r)
'''
#6. Print all prime numbers between 1 and 100.
'''
for n in range(2,101):
    for i in range(2,n//2+1):
        if n%i==0:
            break
    else:
        print(n,end=' ')
    n=n+1
''' 
#7. Check if a number is perfect (sum of divisors = number).
'''
n=int(input('enter a number'))
d=0
for i in range(1,n//2+1):
    if n%i==0:
        d+=i
if d==n:
    print('perfect')
else:
    print('not perfect')
'''
#8. Convert temperature (Celsius → Fahrenheit).
'''
celsius=int(input('enter celsius'))
f=celsius*9/5+32
print(f)
'''
#9. Check if a year is a leap year.
'''
year=int(input('enter a year'))
if (year%400==0) or (year%4==0 and year%100!=0):
    print('leap year')
else:
    print('not leap year')
'''
#10. Print multiplication table of any number.
'''
n=int(input('enter math no!'))
for i in range(1,11):
    print(n,'*',i,'=',n*i)
'''
'''
18. Convert a string to title case without using built-in .title().
'''
#11. Reverse a string without using slicing.
'''
s='i am learning python'
r=''
for i in s:
    r=i+r
print(r)
'''
#12. Check if two strings are anagrams.
'''
s1='silent'
s2='listen'
if sorted(s1)==sorted(s2):
    print('anagram')
else:
    print('not anagram')
'''
#13. Count vowels & consonants in a string.
'''
s='i am learning python'
v_count=0
c_count=0
for i in s:
    if i not in 'AEIOUaeiou ':
        c_count+=1
    elif i in 'AEIOUaeiuo':
        v_count+=1
    else:
        pass
print(v_count,c_count)
'''
#14. Remove all special characters from a string.
'''
s='venugopalvelpula@#!%123'
sp='!@#$%^&{}[])(*'
l=[]
for i in s:
    if i not in sp:
        l.append(i)
print(''.join(l))
'''
#15. Check if a string is palindrome.
'''
s='racecar'
if s==s[::-1]:
    print('palindrome')
else:
    print('not palindrome')
'''
'''
s='racecar'
r=''
for i in s:
    r=i+r
if r==s:
    print("palindrome")
else:
    print('not palindrome')
'''
#16. Find the most frequent character in a string.
'''
s='i am eating banana'
out={}
m=''
for i in s:
    out[i]=s.count(i)
for i in out:
    if len(i)>len(m):
        m=i
print(m)
'''
'''
s='i am eating banana'
freq = {}

for i in s.replace(" ",""):
    freq[i] = freq.get(i,0) + 1

print(max(freq, key=freq.get))
'''

#17. Count how many words are in a sentence.
'''
s='i am learning python '
y=s.split()
print(len(y))
'''
'''
s='i am learning python'
s1=1
for i in s:
    if i in " ":
        s1+=1
print(s1)
'''
#19. Replace all spaces with hyphens -.
'''
s='i am learning python'
for i in s:
    print(s.replace(" ", "-"))
    break
'''
#20. Remove duplicate characters from a string.
'''
s='venugopalvelpula'
print(''.join(set(s)))
'''
'''
s='venugopalvelpula'
o=[]
for i in s:
    if i not in o:
        o.append(i)
print(''.join(o))
'''
#21. Remove duplicates from a list.
'''
l=[1,2,3,4,5,6,7,1,2,3,4,5,6]
l2=[]
x=[l2.append(i)for i in l if i not in l2]
print(l2)
'''
#22. Find 2nd largest number from a list without sorting.
'''
l=[1,2,3,4,5,6,7]
f=float('-inf')
s=float('-inf')
for i in l:
    if i>f:
        s=f
        f=i
    elif s>i and i<f:
        s=i
print(s)
'''
#23. Find common elements in two lists.
'''
l=[1,2,3,4,5]
l1=[3,4,5,6,7,1]
l2=[]
for i in l:
    if i in l1:
        l2.append(i)
print(l2)
'''
#24. Write a program to rotate list elements by k positions.
'''
x=[1,2,3,4,5]
k=2
s=x[k:]+x[:k]
print(s)
'''
#25. Count frequency of each element using dictionary.
'''
l=[1,2,3,4,5,6,1,2,3,4,5,7,2,31,1,2,3]
out={}
for i in l:
    out[i]=l.count(i)
print(out)
'''
#26. Print only even numbers from a list.
'''
l=[1,2,3,4,5,6,7,8,9,10]
x=[i for i in l if i%2==0]
print(x)

'''
#27. Find product of all elements in a list.
'''
l=[1,2,3,4,5]
s=1
for i in l:
    s=s*i
print(s)
'''
#28. Separate even & odd numbers into two lists.
'''
l=[1,2,3,4,5,6,7,8,9]
l1=[]
l2=[]
for i in l:
    if i%2==0:
        l1.append(i)
    elif i%2!=0:
        l2.append(i)
print(l1,l2)
'''
#29. Merge two sorted lists into one sorted list.
'''
l=[1,2,3,4,5]
l1=[6,7,8,9,10]
l.extend(l1)
print(l)
'''
#30. Remove all occurrences of a number from list.
'''
l=[1,2,3,4,5,1,2,3,4,5]
for i in l:
    if l.count(i)>1:
        l.remove(i)
print(l)
'''
'''
32. Invert a dictionary ({'a':1} → {1:'a'}).
*40. Create a function that takes variable arguments args and returns max value.
'''
#31. Count character frequency using dictionary.
'''
s='venugopal velpula'
out={}
for i in s:
    if i not in ' ':
        out[i]=out.get(i,0)+1
print(out)
'''
#34. Remove duplicates from list using set.
'''
l=[1,2,3,4,5,1,2,3,4,6]
print(list(set(l)))
'''
#35. Find union, intersection of two sets.
'''
s={1,2,3,4,5}
s1={3,4,5,6,7}
print(s&s1)
print(s|s1)
'''
#33. Find keys with maximum value in dictionary.
'''
x={'a':10,'b':20,'c':30,'d':40,'e':50}
for i in x:
    y=x.values()
print(max(list(y)))
'''
#36. Write a function to return factorial of a number.
'''
def fact(n):
    f=1
    for i in range(1,n+1):
        f=f*i
    return f
res=fact(5)
print(res)
'''
#37. Write a function that returns Fibonacci series up to N.
'''
def fib(n):
    a,b=0,1
    for i in range(1,n+1):
        a,b=b,a+b
        print(a,end=' ')
fib(10)
'''
#38. Write a function that checks if a number is Armstrong.
'''
s=0
def arm(n):
    d=len(str(n))
    bkp=n
    while n!=0:
        r=n%10
        s=s+d**r
        n=n//10
if s==bkp:
    print('arms')
else:
    print('not arm')
arm(153)
'''
#39. Implement calculator using functions (add/sub/mul/div).

#48. Move all zeros to end of the list (ex: [1,0,3,0] → [1,3,0,0]).
'''
l=[1,0,3,0]
l1=[]
l2=[]
for i in l:
    if i<=0:
        l1.append(i)
    else:
        l2.append(i)
print(l2+l1)
'''
'''
#49. Find missing number in a list 1-N.
l=[1,2,3,5]
n=5
image=n*(n+1)//2
at=sum(l)
real=image-at
print(real)
'''
#46. Check if two strings are rotation of each other (ex: ABCD → CDAB).
'''
s1='ABCD'
s2='CDAB'
'''
#42. Create a Student class with marks and calculate grade.
'''
class Student:
    def __init__(self,m1,m2):
        self.m1=m1
        self.m2=m2

    def grade(self):
        avg=(self.m1+self.m2)/2
        if avg>=80 and avg<=100:
            print('Grade A')
        elif avg>=60 and avg<=80:
            print('Grade B')
        elif avg>=35 and avg<=60:
            print('Grade C')
        else:
            print('Fail')
obj=Student(80,90)
obj.grade()
'''
'''
x=[1,2,0,3,0,4,5]
z=[i for i in x if i!=0]
y=[0]*(len(x)-len(z))
print(z+y)
'''
'''
class Cal:
    def __init__(self,a,b):
        self.a=a
        self.b=b

    def addition(self):
        return self.a+self.b

    def sub(self):
        return self.b-self.a

    def mul(self):
        return self.a*self.b

    def div(self):
        return self.a/self.b

obj=Cal(10,20)
print(obj.addition())
print(obj.sub())
print(obj.mul())
print(obj.div())
'''
'''
l = [1,2,3,4,5,6,7]
f=max(l)
s=float('-inf')
for i in l:
    if i!=f and i>s:
        s=i
print(s)
'''
'''
x='aeixyzoua'
l=[]
for i in x:
    if i not in 'AEIOUaeiou':
        l.append(i)
print(''.join(l))
'''
import copy
x=[[1,2],[3,4],5]
y=copy.deepcopy(x)
y[0].append(100)
print(x)
print(y)










