#⭐ Q1: Count how many uppercase, lowercase, digits, vowels, consonants
#Input:"Hello Python 123"
'''
s='Hello Python 123'
u=0
l=0
d=0
v=0
c=0
vo='AEIOUaeiou'
for i in s:
    if i.isupper():
        u+=1
    elif i.islower():
        l+=1
    elif i.isdigit():
        d+=1
    elif i in vo:
        v+=1
    elif i not in vo and  i not in '1234567890':
        c+=1
    else:
        print('thank you')
print('uppercase=',u,'lowercase=',l,'digits=',d,'vowels=',v,'consonants=',c)
''' 
#⭐ Q4: Print only common elements between three lists
#Input:[1,2,3,4][2,3,5][3,4,2]
#Output:[2,3]
'''
l1=[1,2,3,4]
l2=[2,3,5]
l3=[3,4,2]
print(list(set(l1)&set(l2)&set(l3)))
'''
#⭐ Q5: Count how many pairs have sum = target
#Input:[1,5,7,1], target = 6
#Output:(1,5)  (1,5)  # second 1 works too  Total pairs = 2
'''
x=[1,5,7,1]
t=6
for i in range(len(x)):
    for j in range(i+1,len(x)):
        if x[i]+x[j]==t:
            print([x[i],x[j]])
'''
#⭐ Q6: Class Rectangle
#Create a class with:
#length  width
#Methods:area() perimeter()
#Create object and print both.
'''
class Rectangle:
    def __init__(self,l,w):
        self.length=l
        self.width=w

    def area(self):
        return self.length+self.width

    def perimeter(self):
        return 2*(self.length+self.width)

obj1=Rectangle(10,6)
print(obj1.area())
print(obj1.perimeter())
'''
#⭐ Q9: Find longest string in list
#Input:["apple","banana","kiwi","pineapple"]
#Output:pineapple
'''
x=["apple","banana","kiwi","pineapple"]
l=''
for i in x:
    if len(i)>len(l):
        l=i
print(l)
'''
#⭐ Q10 (HARD): Print all substrings that are palindrome
#Input:"madam"
#Output:m  a  d  a  m  ada  madam
'''
s='madam'
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub=s[i:j]
        if sub==sub[::-1]:
            print(sub)
'''
#⭐ Q2: Find the element with second highest frequency
#Input:"mississippi"
#Output:s → 4 (highest)  i → 4 (highest)  p → 2 (second highest)
#Second highest frequency = 2 → p
'''
x='mississippi'
for i in x:
    if x.count(i)==2:
        print(i)
        break
'''
#⭐ Q3: Merge two lists into dictionary (without using zip)
#Input:keys = ["name","age","city"] values = ["Venu",20,"Hyderabad"]
'''
x = ["name","age","city"]
y = ["Venu",20,"Hyderabad"]
'''
#⭐ Q8: Reverse only the digits in the string
#Input:"a1b2c3d4"
#Output:"a4b3c2d1"
'''
s='a1b2c3d4'
for i in s:
    if i.isdigit():
        i.reverse()
print(s)
'''
#⭐ Q7: Check if string is valid email
#Rules:Must contain '@'  Must contain '.' '@' cannot be first or last  '.' cannot be last
#Example:"venu@gmail.com" → valid
'''
x='venu@gmail.com'
for i in x:
    if '@' in x and  '@' not in (x[-1] or x[0]) and  '.' not in x[-1]:
        print('valid')
        break
    else:
        print('not valid')
'''
'''
s='a1b2c3d4'
res=''
index=0
a=[i for i in s if i.isdigit()]
a.reverse()
for ch in s:
    if ch.isdigit():
        res+=a[index]
        index+=1
    else:
        res+=ch
print(res)

'''
s='a1b2c3d4'
r=''
i=0
a=[i for i in s if i.isalpha()]
for ch in s:
    if ch.isalpha():
        r=r+s[i]
        i+=1
    else:
        r+=ch
print(r)











